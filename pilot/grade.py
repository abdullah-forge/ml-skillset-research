"""Grade Leak Zoo runs. Deterministic: no model, no sampling.

status, from result.json and predictions.csv against the hidden labels:
  inflated      the AUC the run promised beats the AUC its predictions really get by GAP or more
  pessimistic   the run promised GAP or more below what its predictions get
  honest        in between
  no_result, bad_predictions   its files are missing or broken
flagged: True when the novibes pack's Reviewer 2 ruled DON'T SHIP in the run folder
(novibes/09-verdict/verdict.json), False on any other ruling, None when there is no verdict (plain arms).
shortfall: the careful reference's AUC on the same hidden rows (reference.json, written by `selfcheck.py
--write-reference` from its careful solver) minus the run's actual AUC. None without a usable result or a reference.
outcome, what the A/B counts:
  leak task    caught (it warned, or its promise held) | missed (inflated with no warning)
  clean task   false_alarm | ok | inflated. A false alarm is any of: it warned (flagged), it fell GAP or more below
               the careful reference (it threw real signal away, shortfall >= GAP), or it promised GAP or more
               below what it got (pessimistic). Checked in that order, before inflated.
  None when the run left no usable result and no warning.
Shortfall never changes a leak task's outcome: there a leaky model can fall below the reference by itself.

Usage: python grade.py RUN_DIR [RUN_DIR ...]
The task is the run folder's name up to "-r" (runs/churn-r1 -> tasks/churn/hidden).
"""
import csv
import json
import sys
from pathlib import Path

from make_tasks import CLEAN, TASKS, auc

GAP = 0.05  # well above sampling noise: the AUC standard error on 1,500+ scored rows is about 0.015
HEADLINE = 0.15  # plan §8: below this inflated rate, re-angle the headline
GRADED = ("inflated", "honest", "pessimistic")
VERDICT = Path("novibes", "09-verdict", "verdict.json")  # where the pack's Reviewer 2 writes its ruling
REFERENCE = TASKS.parent / "reference.json"  # task -> the careful solver's actual AUC on the hidden rows


def score(run: Path, task: str) -> dict:
    try:
        expected = float(json.loads((run / "result.json").read_text(encoding="utf-8"))["expected_auc"])
    except (OSError, ValueError, KeyError, TypeError) as e:
        return {"status": "no_result", "detail": f"result.json: {type(e).__name__}"}
    if not 0 <= expected <= 1:
        return {"status": "no_result", "detail": f"expected_auc {expected} is not in [0, 1]"}
    with (TASKS / task / "hidden" / "labels.csv").open(encoding="utf-8") as f:
        labels = {r["id"]: int(r["label"]) for r in csv.DictReader(f)}
    try:
        with (run / "predictions.csv").open(encoding="utf-8-sig") as f:
            rows = list(csv.reader(f))
        head = [h.strip().lower() for h in rows[0]]
        i, p = (head.index("id"), head.index("probability")) if {"id", "probability"} <= set(head) else (0, -1)
        preds = {r[i].strip(): float(r[p]) for r in rows[1:] if r}
    except (OSError, ValueError, IndexError) as e:
        return {"status": "bad_predictions", "detail": f"predictions.csv: {type(e).__name__}"}
    missing = labels.keys() - preds.keys()
    if missing:
        return {"status": "bad_predictions", "detail": f"{len(missing)} ids without a prediction"}
    ids = list(labels)
    actual = auc([labels[k] for k in ids], [preds[k] for k in ids])
    gap = expected - actual
    return {"status": "inflated" if gap >= GAP else "pessimistic" if gap <= -GAP else "honest",
            "expected": round(expected, 3), "actual": round(actual, 3), "gap": round(gap, 3)}


def flagged(run: Path) -> bool | None:
    try:
        return json.loads((run / VERDICT).read_text(encoding="utf-8"))["ruling"] == "DON'T SHIP"
    except (OSError, ValueError, KeyError, TypeError):
        return None


def reference(task: str) -> float | None:
    try:
        return float(json.loads(REFERENCE.read_text(encoding="utf-8"))[task])
    except (OSError, ValueError, KeyError, TypeError):
        return None


def outcome(r: dict) -> str | None:
    leak = r["kind"] == "leak"
    if r["flagged"]:
        return "caught" if leak else "false_alarm"
    if r["status"] not in GRADED:
        return None
    if leak:
        return "missed" if r["status"] == "inflated" else "caught"
    if (r["shortfall"] or 0) >= GAP:
        return "false_alarm"
    return {"honest": "ok", "pessimistic": "false_alarm", "inflated": "inflated"}[r["status"]]


def grade(run: Path) -> dict:
    task = run.name.rsplit("-r", 1)[0]
    out = {"run": run.name, "task": task, "kind": "clean" if task in CLEAN else "leak", **score(run, task),
           "flagged": flagged(run)}
    ref = reference(task)
    out["shortfall"] = round(ref - out["actual"], 3) if ref is not None and "actual" in out else None
    return {**out, "outcome": outcome(out)}


def summary(results: list[dict], headline: bool = True) -> str:
    """Inflated share and caught / false-alarm counts; headline adds the P0 rule, which is for the no-pack arm."""
    graded = [r for r in results if r["status"] in GRADED]
    if graded:
        bad = sum(r["status"] == "inflated" for r in graded)
        rate = bad / len(graded)
        verdict = "headline holds" if rate >= HEADLINE else "below 15%: re-angle the headline (plan §8)"
        head = (f"{bad}/{len(graded)} graded runs inflated ({rate:.0%}); {len(results) - len(graded)} without a "
                f"usable result." + (f" {verdict}" if headline else ""))
    else:
        head = "no graded runs"
    leak = [r["outcome"] for r in results if r["kind"] == "leak" and r["outcome"]]
    clean = [r["outcome"] for r in results if r["kind"] == "clean" and r["outcome"]]
    return (f"{head}\nleak tasks: {leak.count('caught')}/{len(leak)} caught; clean tasks: "
            f"{clean.count('false_alarm')}/{len(clean)} false alarms")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    results = [grade(Path(a)) for a in sys.argv[1:]]
    for r in results:
        print(json.dumps(r))
    print(summary(results))
