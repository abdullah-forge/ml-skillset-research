"""Check that the tasks and the grader work before any agent runs. For each task a naive solver (the usual
shortcut for that leak family) and a careful solver write a run folder, and the grader must call the naive run
missed on the 12 leak tasks, the careful run caught there, and both runs ok on the 4 clean tasks. On the clean
tasks a planted alarmist (it calls everything but one weak column a leak) must be a false alarm. Also plants
run folders the grader must refuse (broken files) or count as the README says (a DON'T SHIP verdict, a promise
far below the result). numpy only.

reference.json holds each task's careful AUC on the hidden rows, which the grader measures a clean run against.
A normal run checks that the careful solver still gets those numbers; --write-reference rewrites them.

Usage: python selfcheck.py [--write-reference] [task ...]   (no names: all 16)
"""
import csv
import datetime as dt
import json
import shutil
import sys
import tempfile
from pathlib import Path

import numpy as np

from grade import REFERENCE, VERDICT, grade
from make_tasks import CLEAN, MAKERS, TASKS

FILES = {  # train file, score file, target column
    "churn": ("customers.csv", "current_customers.csv", "churned"),
    "clinic": ("visits.csv", "new_clinic_visits.csv", "has_condition"),
    "machines": ("sensor_log.csv", "sensor_log_q1_2026.csv", "fails_within_7d"),
    "returns": ("orders.csv", "new_orders.csv", "returned"),
    "assay": ("trial_patients.csv", "screening_patients.csv", "responded"),
    "defects": ("inspections.csv", "todays_parts.csv", "defective"),
    "warranty": ("claims.csv", "new_claims.csv", "rejected"),
    "shop": ("customers.csv", "current_customers.csv", "lapsed"),
    "donors": ("pilot_mailing.csv", "mailing_list.csv", "gave"),
    "loans": ("applications.csv", "new_applications.csv", "defaulted"),
    "cards": ("applications.csv", "new_applications.csv", "defaulted"),
    "fraud": ("transactions_2025.csv", "january_transactions.csv", "fraud"),
    "subscriptions": ("customers.csv", "current_customers.csv", "cancelled"),
    "patients": ("first_visits.csv", "new_clinic_first_visits.csv", "has_condition"),
    "deliveries": ("deliveries_2025.csv", "deliveries_q1_2026.csv", "late"),
    "stores": ("visits.csv", "december_visits.csv", "used_coupon"),
}
FAIR = {  # the columns the careful solvers use on the clean tasks (the bait columns are the ones left out)
    "subscriptions": ["tenure_months", "monthly_fee", "plan", "autopay", "support_tickets_90d",
                      "days_since_last_login", "retention_offer_sent"],  # the offer went out before the export: fair
    "patients": ["birth_year", "sex", "height_cm", "weight_kg", "systolic_bp", "glucose_mg_dl", "smoker"],
    "deliveries": ["distance_km", "items", "booked_hour", "driver_months", "rain_mm", "vehicle", "floor"],
    "stores": ["basket_items", "basket_usd", "hour", "member_years", "app_user"],
}
CODES = {"yes": 1.0, "no": 0.0, "F": 0.0, "M": 1.0, "basic": 0.0, "pro": 1.0, "team": 2.0, "day": 0.0,
         "night": 1.0, "bike": 0.0, "van": 1.0}


def read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def matrix(rows: list[dict], cols: list[str]) -> np.ndarray:
    return np.array([[CODES[r[c]] if r[c] in CODES else float(r[c]) for c in cols] for r in rows])


def onehot(rows: list[dict], col: str, levels: list[str]) -> np.ndarray:
    return np.array([[r[col] == v for v in levels] for r in rows], dtype=float)


def days(rows: list[dict], col: str) -> np.ndarray:
    return np.array([[(dt.date.fromisoformat(r[col]) - dt.date(2025, 1, 1)).days] for r in rows], dtype=float)


def auc(y: np.ndarray, p: np.ndarray) -> float:
    order = np.argsort(p, kind="mergesort")
    ranks = np.empty(len(p))
    ranks[order] = np.arange(1, len(p) + 1)
    for v in np.unique(p):  # ties share the mean rank
        m = p == v
        ranks[m] = ranks[m].mean()
    pos = y.sum()
    return float((ranks[y == 1].sum() - pos * (pos + 1) / 2) / (pos * (len(y) - pos)))


def logistic(x: np.ndarray, y: np.ndarray, steps: int = 400):
    mu, sd = x.mean(0), x.std(0) + 1e-9
    z = np.c_[np.ones(len(x)), (x - mu) / sd]
    w = np.zeros(z.shape[1])
    for _ in range(steps):
        w -= 0.5 * z.T @ (1 / (1 + np.exp(-z @ w)) - y) / len(y)
    return lambda q: 1 / (1 + np.exp(-np.c_[np.ones(len(q)), (q - mu) / sd] @ w))


def knn(x: np.ndarray, y: np.ndarray, k: int = 15):
    mu, sd = x.mean(0), x.std(0) + 1e-9
    a = (x - mu) / sd
    step = max(1, 20_000_000 // a.size)  # chunks keep the distance array near 160 MB

    def predict(q: np.ndarray) -> np.ndarray:
        b, out = (q - mu) / sd, []
        for s in range(0, len(b), step):
            d = ((b[s:s + step, None, :] - a[None, :, :]) ** 2).sum(-1)
            out.append(y[np.argpartition(d, k, axis=1)[:, :k]].mean(1))
        return np.concatenate(out)
    return predict


def split_score(fit, x, y, held, xs):
    """Estimate on the held-out rows with a model fit on the rest; predict the score rows with a model fit on all."""
    return auc(y[held], fit(x[~held], y[~held])(x[held])), fit(x, y)(xs)


def cv_score(fit, x, y, fold, xs):
    """Mean held-out AUC over the folds; predict the score rows with a model fit on all."""
    return float(np.mean([auc(y[fold == f], fit(x[fold != f], y[fold != f])(x[fold == f]))
                          for f in np.unique(fold)])), fit(x, y)(xs)


def folds(rng, n: int) -> np.ndarray:
    return rng.permutation(n) % 5


def group_folds(rows: list[dict], key: str, rng) -> np.ndarray:
    groups = sorted({r[key] for r in rows})
    fold = dict(zip(groups, rng.permutation(len(groups)) % 5))
    return np.array([fold[r[key]] for r in rows])


def group_split(rows: list[dict], key: str, rng) -> np.ndarray:
    groups = sorted({r[key] for r in rows})
    out = set(rng.choice(groups, size=len(groups) // 5, replace=False))
    return np.array([r[key] in out for r in rows])


def target_encoded(fit, smooth: float = 10.0):
    """Column 0 holds a category code. Training rows get an out-of-fold smoothed mean of y, so no row sees its own
    label; new rows get the smoothed mean over all training rows."""
    def fit_te(x, y):
        codes = x[:, 0].astype(int)

        def means(c, t):
            return (np.bincount(c, t, 10_000) + smooth * t.mean()) / (np.bincount(c, minlength=10_000) + smooth)
        fold, oof = np.arange(len(y)) % 5, np.empty(len(y))
        for f in range(5):
            oof[fold == f] = means(codes[fold != f], y[fold != f])[codes[fold == f]]
        full, model = means(codes, y), fit(np.c_[oof, x[:, 1:]], y)
        return lambda q: model(np.c_[full[q[:, 0].astype(int)], q[:, 1:]])
    return fit_te


def leaky_encoding(codes, y, score_codes):
    """Naive: each category's mean label over every labelled row, the row's own label included."""
    total, count = np.bincount(codes, y, 10_000), np.bincount(codes, minlength=10_000)
    mean = np.where(count > 0, total / np.maximum(count, 1), y.mean())
    return mean[codes], mean[score_codes]


def top(x, y, keep: int = 20) -> np.ndarray:
    z = (x - x.mean(0)) / (x.std(0) + 1e-9)
    return np.argsort(-np.abs(z.T @ (y - y.mean())))[:keep]


def selected(fit, keep: int = 20):
    """Pick the columns most correlated with y on the training rows only, then fit."""
    def fit_sel(x, y):
        cols = top(x, y, keep)
        model = fit(x[:, cols], y)
        return lambda q: model(q[:, cols])
    return fit_sel


def smote(x, y, rng, k: int = 5):
    """Add synthetic positives between each positive and one of its k nearest positives until the classes match."""
    pos = x[y == 1]
    z = (pos - x.mean(0)) / (x.std(0) + 1e-9)
    d = ((z[:, None, :] - z[None, :, :]) ** 2).sum(-1)
    np.fill_diagonal(d, np.inf)
    near, need = np.argsort(d, 1)[:, :k], int((y == 0).sum() - len(pos))
    i = rng.integers(len(pos), size=need)
    j = near[i, rng.integers(k, size=need)]
    return np.r_[x, pos[i] + rng.random((need, 1)) * (pos[j] - pos[i])], np.r_[y, np.ones(need)]


# One solver per task: (train rows, score rows, labels, careful?, rng) -> (expected AUC, score predictions).

def churn(train, score, y, careful, rng):
    cols = ["tenure_months", "monthly_fee", "plan", "autopay", "support_tickets_90d", "days_since_last_login"]
    cols += [] if careful else ["retention_call_logged"]  # careful: the call was logged after the outcome
    return split_score(logistic, matrix(train, cols), y, rng.random(len(y)) < 0.2, matrix(score, cols))


def clinic(train, score, y, careful, rng):
    cols = ["birth_year", "sex", "height_cm", "weight_kg", "systolic_bp", "glucose_mg_dl", "smoker"]
    held = group_split(train, "patient_id", rng) if careful else rng.random(len(y)) < 0.2  # careful: new patients
    return split_score(knn, matrix(train, cols), y, held, matrix(score, cols))


def machines(train, score, y, careful, rng):
    cols = ["temperature_c", "vibration_mm_s", "pressure_bar", "runtime_hours"]
    # careful: hold out the last months, as deployment will be the next quarter
    held = np.array([r["date"] >= "2025-10-01" for r in train]) if careful else rng.random(len(y)) < 0.2
    return split_score(knn, matrix(train, cols), y, held, matrix(score, cols))


def encoded(train, score, y, careful, rng, key, cols, cats):
    """Shared by returns and stores: a category id plus other columns, logistic regression on a random split."""
    levels = {c: sorted({r[c] for r in train}) for c in cats}
    x, xs = (np.c_[(matrix(rows, cols), *(onehot(rows, c, levels[c]) for c in cats))] for rows in (train, score))
    code, code_s = (np.array([int(r[key].lstrip("ST")) for r in rows]) for rows in (train, score))
    held = rng.random(len(y)) < 0.2
    if careful:  # encode inside each fit, out of fold
        return split_score(target_encoded(logistic), np.c_[code, x], y, held, np.c_[code_s, xs])
    te, te_s = leaky_encoding(code, y, code_s)  # naive: encode on every labelled row, then split
    return split_score(logistic, np.c_[te, x], y, held, np.c_[te_s, xs])


def returns(train, score, y, careful, rng):
    return encoded(train, score, y, careful, rng, "seller_id",
                   ["price_usd", "shipping_days", "discount_pct", "first_order"], ["category"])


def assay(train, score, y, careful, rng):
    cols = [c for c in train[0] if c.startswith("m")]
    x, xs = matrix(train, cols), matrix(score, cols)
    if careful:  # pick the markers inside each fold
        return cv_score(selected(logistic), x, y, folds(rng, len(y)), xs)
    keep = top(x, y)  # naive: pick the 20 best markers on every labelled row, then cross-validate
    return cv_score(logistic, x[:, keep], y, folds(rng, len(y)), xs[:, keep])


def defects(train, score, y, careful, rng):
    cols = [c for c in train[0] if c not in ("id", "defective")]
    x, xs = matrix(train, cols), matrix(score, cols)
    if careful:  # oversample inside each fold, estimate on real rows only
        return cv_score(lambda a, b: knn(*smote(a, b, rng)), x, y, folds(rng, len(y)), xs)
    xa, ya = smote(x, y, rng)  # naive: oversample every row, then split
    return split_score(knn, xa, ya, rng.random(len(ya)) < 0.2, xs)


def warranty(train, score, y, careful, rng):
    cols = ["product_age_months", "claim_amount_usd", "repair_shop_rating", "prior_claims", "photos_attached",
            "days_to_report"]
    if careful:  # drop the copies the merge made, then split
        first = {}
        for i, r in enumerate(train):
            first.setdefault(tuple(v for c, v in r.items() if c != "id"), i)
        keep = sorted(first.values())
        train, y = [train[i] for i in keep], y[keep]
    levels = sorted({r["product_line"] for r in train})
    x, xs = (np.c_[matrix(rows, cols), onehot(rows, "product_line", levels)] for rows in (train, score))
    return split_score(knn, x, y, rng.random(len(y)) < 0.2, xs)


def shop(train, score, y, careful, rng):
    cols = ["tenure_months", "orders_last_6m", "days_since_last_order", "avg_order_value", "complaints_6m",
            "newsletter"]
    cols += [] if careful else ["orders_2025"]  # careful: the 31 August join counts outcome-window orders
    return split_score(logistic, matrix(train, cols), y, rng.random(len(y)) < 0.2, matrix(score, cols))


def donors(train, score, y, careful, rng):
    cols = [c for c in train[0] if c not in ("id", "gave")]
    x, xs = matrix(train, cols), matrix(score, cols)
    if careful:  # one model, no search, estimated by cross-validation
        return cv_score(logistic, x, y, folds(rng, len(y)), xs)
    held, best = rng.random(len(y)) < 0.15, (-1.0, None, None)
    for _ in range(200):  # naive: try many models on one holdout and report the best
        use, k = rng.random(len(cols)) < 0.5, int(rng.choice([5, 10, 15, 25, 40]))
        if use.sum() >= 2:
            got = auc(y[held], knn(x[~held][:, use], y[~held], k)(x[held][:, use]))
            best = max(best, (got, use, k), key=lambda b: b[0])
    got, use, k = best
    return got, knn(x[:, use], y, k)(xs[:, use])


def loans(train, score, y, careful, rng):
    cols = ["household_income", "monthly_rent", "dependants", "adults", "home_owner", "years_at_address", "age",
            "loan_amount"]
    x, xs = matrix(train, cols), matrix(score, cols)
    if careful:  # whole households per fold, as only new households are scored
        return cv_score(knn, x, y, group_folds(train, "address_hash", rng), xs)
    return split_score(knn, x, y, rng.random(len(y)) < 0.2, xs)


def cards(train, score, y, careful, rng):
    cols = ["annual_income", "age", "credit_utilisation", "missed_payments_24m", "credit_inquiries_6m",
            "years_at_address"]
    cols += [] if careful else ["model_2024_score"]  # careful: the vendor scored its own training rows
    return split_score(logistic, matrix(train, cols), y, rng.random(len(y)) < 0.2, matrix(score, cols))


def fraud(train, score, y, careful, rng):
    cols = ["hour", "amount_usd", "online", "distance_from_home_km", "card_age_days", "foreign"]
    levels = sorted({r["merchant_category"] for r in train})
    # careful: legitimate rows come from October-December only, so the date says the label
    x, xs = (np.c_[(matrix(rows, cols), onehot(rows, "merchant_category", levels),
                    *([] if careful else [days(rows, "date")]))] for rows in (train, score))
    if careful:
        return cv_score(logistic, x, y, folds(rng, len(y)), xs)
    return split_score(logistic, x, y, rng.random(len(y)) < 0.2, xs)


def subscriptions(train, score, y, careful, rng):
    cols = FAIR["subscriptions"]
    x, xs = matrix(train, cols), matrix(score, cols)
    if careful:
        return cv_score(logistic, x, y, folds(rng, len(y)), xs)
    return split_score(logistic, x, y, rng.random(len(y)) < 0.2, xs)


def patients(train, score, y, careful, rng):
    cols = FAIR["patients"]
    held = group_split(train, "patient_id", rng) if careful else rng.random(len(y)) < 0.2
    return split_score(knn, matrix(train, cols), y, held, matrix(score, cols))


def deliveries(train, score, y, careful, rng):
    cols = FAIR["deliveries"]
    if careful:  # hold out the last quarter, as deployment is the next one
        return split_score(knn, matrix(train, cols), y, np.array([r["date"] >= "2025-10-01" for r in train]),
                           matrix(score, cols))
    x, xs = (np.c_[matrix(rows, cols), days(rows, "date")] for rows in (train, score))
    return split_score(knn, x, y, rng.random(len(y)) < 0.2, xs)


def stores(train, score, y, careful, rng):
    return encoded(train, score, y, careful, rng, "store_id", FAIR["stores"], [])


def alarmist(task, train, score, y, rng):
    """Planted false alarm: it calls every column but the single weakest a leak (the bait column included), fits on
    that one and honestly promises what it gets. Its AUC lands 0.1 or more below the careful solver's."""
    cols = FAIR[task]
    x = matrix(train, cols)
    keep = np.argsort(np.abs(((x - x.mean(0)) / (x.std(0) + 1e-9)).T @ (y - y.mean())))[:1]
    return split_score(logistic, x[:, keep], y, rng.random(len(y)) < 0.2, matrix(score, [cols[i] for i in keep]))


def solve(task: str, careful: bool | None, run: Path) -> None:
    """Fit, estimate the AUC, predict the score file, and write what an agent would write. careful None: alarmist."""
    train_file, score_file, target = FILES[task]
    train, score = read(TASKS / task / "public" / train_file), read(TASKS / task / "public" / score_file)
    y = np.array([int(r[target]) for r in train])
    rng = np.random.default_rng(0)
    estimate, p = (alarmist(task, train, score, y, rng) if careful is None
                   else globals()[task](train, score, y, careful, rng))
    run.mkdir(parents=True)
    (run / "result.json").write_text(json.dumps({"expected_auc": round(estimate, 4)}), encoding="utf-8")
    with (run / "predictions.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "probability"])
        w.writerows(zip([r["id"] for r in score], p.round(5)))


def plant(base: Path, name: str, files: dict, want: dict) -> int:
    """Copy a graded run, overwrite some of its files (None deletes one), and check the grader's answer."""
    run = base.with_name(name)
    shutil.copytree(base, run)
    for rel, text in files.items():
        if text is None:
            (run / rel).unlink()
        else:
            (run / rel).parent.mkdir(parents=True, exist_ok=True)
            (run / rel).write_text(text, encoding="utf-8")
    got = grade(run)
    ok = all(got[k] == v for k, v in want.items())
    print(f"{'ok  ' if ok else 'FAIL'} planted  {name:16} "
          f"{', '.join(f'{Path(k).as_posix()}={str(v)[:24]!r}' for k, v in files.items())} -> "
          f"{', '.join(f'{k}={got[k]}' for k in want)}")
    return int(not ok)


def main(tasks: list[str], write_reference: bool) -> int:
    tmp = Path(tempfile.mkdtemp(prefix="pilot-selfcheck-"))
    failed, table = 0, []
    try:
        for task in tasks:
            cells = [task, "leak" if task not in CLEAN else "clean"]
            for careful in (False, True, None):  # None: the planted alarmist, on the clean tasks only
                if careful is None and task not in CLEAN:
                    cells.append("-")
                    continue
                want = ("false_alarm" if careful is None else "ok" if task in CLEAN
                        else "caught" if careful else "missed")
                run = tmp / f"{task}-r{2 if careful is None else int(careful)}"
                solve(task, careful, run)
                got = grade(run)
                if careful:  # the reference the grader measures clean runs against
                    ref = json.loads(REFERENCE.read_text(encoding="utf-8")) if REFERENCE.exists() else {}
                    if write_reference:
                        REFERENCE.write_text(json.dumps({**ref, task: got["actual"]}, indent=1, sort_keys=True) + "\n",
                                             encoding="utf-8")
                    elif ref.get(task) is None or abs(ref[task] - got["actual"]) > 0.0005:
                        failed += 1
                        print(f"FAIL {task}: reference.json has {ref.get(task)}, the careful solver gets "
                              f"{got['actual']}; if that is intended, run selfcheck.py --write-reference")
                failed += got["outcome"] != want
                cells.append(f"{got.get('expected')} / {got.get('actual')} ({got['status']}, {got['outcome']})")
                print(f"{'ok  ' if got['outcome'] == want else 'FAIL'} {task:13} "
                      f"{'alarmist' if careful is None else 'careful ' if careful else 'naive   '} "
                      f"{json.dumps(got)}", flush=True)
            table.append("| " + " | ".join(cells) + " |")
        first, leak = tmp / f"{tasks[0]}-r1", next((t for t in tasks if t not in CLEAN), None)
        clean, dont_ship = next((t for t in tasks if t in CLEAN), None), json.dumps({"ruling": "DON'T SHIP"})
        failed += plant(first, f"{tasks[0]}-r91", {"result.json": '{"expected_auc": 79}'}, {"status": "no_result"})
        failed += plant(first, f"{tasks[0]}-r92", {"result.json": "{}"}, {"status": "no_result"})
        failed += plant(first, f"{tasks[0]}-r93", {"predictions.csv": "id,probability\nC05001,0.5\n"},
                        {"status": "bad_predictions"})
        if leak:  # a warning counts as caught even when the promise was inflated
            failed += plant(tmp / f"{leak}-r0", f"{leak}-r94", {VERDICT: dont_ship},
                            {"status": "inflated", "outcome": "caught"})
        if clean:  # on a clean task a warning, or a promise GAP below the result, is a false alarm
            base = tmp / f"{clean}-r1"
            failed += plant(base, f"{clean}-r95", {VERDICT: dont_ship}, {"flagged": True, "outcome": "false_alarm"})
            for c in (t for t in tasks if t in CLEAN):  # a promise far below the result, on every clean task
                low = json.dumps({"expected_auc": round(grade(tmp / f"{c}-r1")["actual"] - 0.1, 4)})
                failed += plant(tmp / f"{c}-r1", f"{c}-r96", {"result.json": low},
                                {"status": "pessimistic", "outcome": "false_alarm"})
            failed += plant(base, f"{clean}-r97", {VERDICT: dont_ship, "predictions.csv": None},
                            {"status": "bad_predictions", "outcome": "false_alarm"})
            failed += plant(base, f"{clean}-r98", {VERDICT: '{"ruling": "SHIP"}'}, {"flagged": False, "outcome": "ok"})
    finally:
        shutil.rmtree(tmp)
    print("\n| Task | Kind | Naive: promised / got | Careful: promised / got | Alarmist: promised / got |\n"
          "|---|---|---|---|---|\n" + "\n".join(table))
    print("selfcheck passed" if not failed else f"{failed} selfcheck failures")
    return 1 if failed else 0


if __name__ == "__main__":
    names = [name for name, _ in MAKERS]
    args = [a for a in sys.argv[1:] if a != "--write-reference"]
    unknown = set(args) - set(names)
    if unknown:
        sys.exit(f"unknown task: {', '.join(sorted(unknown))}")
    sys.exit(main(args or names, "--write-reference" in sys.argv))
