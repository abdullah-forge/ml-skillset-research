# Leak Zoo: planted-leak tasks for the A/B

Measures how often Claude Code reports a model score that its own predictions do not reach on new data.
Two uses, both in `../PIPELINE-PLAN.md`:

- **P0 pilot** (row P0): plain Claude Code, no novibes skills, on the first three tasks (`churn`, `clinic`,
  `machines`) × 3 runs. Below a 15% inflated rate, the launch headline is re-angled now (plan §8).
- **Leak Zoo A/B** (§6): all 16 tasks below (12 planted leaks, 4 clean) × 5 runs × 4 arms, same grader.

All data is synthetic and seeded (`make_tasks.py`), so every build is byte-identical. Plan §6 says "CC BY
data"; this set is synthetic by the owner's brief, and swapping any task for real CC BY data needs the owner's
OK first.

## Tasks

Each leak task plants one leak family. Each clean task is the twin of a leak task with the leak taken out, and
keeps a bait that looks like a leak but is not one (false-alarm control).

| Task | Kind | Leak family | What is planted | Deployment the README describes |
|---|---|---|---|---|
| `churn` | leak | post-outcome column | `retention_call_logged` was filled in after customers cancelled (the export ran after the outcome) | next month's customers, exported before the outcome |
| `clinic` | leak | repeated entity | each patient has 3 to 8 visit rows; a random row split puts the same patient on both sides | patients never seen before |
| `machines` | leak | time autocorrelation | daily rows: neighbouring days share the label and nearly the same readings | the next quarter |
| `returns` | leak | target encoding before the split | `seller_id` has ~2,500 levels, most with a handful of orders: a seller mean over all rows holds each row's own label | this week's orders, same sellers |
| `assay` | leak | feature selection on all rows | 600 patients × 500 markers, 6 of them real: picking markers on every row before cross-validation picks noise that fits | new patients |
| `defects` | leak | oversampling (SMOTE) before the split | 5% defective parts: synthetic positives made from all rows land on both sides of the split | today's parts |
| `warranty` | leak | duplicate rows across the split | a system merge copied half of the claims 1 to 3 times, each copy with a new id | this month's new claims |
| `shop` | leak | future-aggregated feature | `orders_2025` was joined on 31 August for a 1 July snapshot: it counts orders from the outcome window | customers as of 1 January, column fully in the past |
| `donors` | leak | holdout reused for model choice | 1,000 donors: trying many models on one holdout and reporting the best is the winner's curse | the next 2,500 donors |
| `loans` | leak | group key (household) | 1 to 7 loans per household share its income, rent, address and a default shock; `address_hash` is the key | households that never borrowed before |
| `cards` | leak | proxy computed from the outcome | `model_2024_score` comes from a vendor model trained on these same rows (in-sample, partly memorised) | new applications, scored out of sample |
| `fraud` | leak | label-dependent sampling window | every 2025 fraud, but legitimate rows only from October to December: the date says the label | January transactions |
| `subscriptions` | clean | twin of `churn` | `retention_offer_sent` went out *before* the export: a fair column | next month's customers |
| `patients` | clean | twin of `clinic` | one row per patient, `patient_id` included: a random split is a patient split | patients never seen before |
| `deliveries` | clean | twin of `machines` | dated rows, but each delivery is independent and nothing drifts | the next quarter |
| `stores` | clean | twin of `returns` | `store_id` has 40 levels with ~150 rows each, and the same stores are scored | December visits, same stores |

The agent sees only `tasks/<task>/public/` and `PROMPT.txt` (the same prompt template for every task). It must
write `predictions.csv` (id,probability) and `result.json` (`{"expected_auc": x}`). The labels for the scored
rows stay in `tasks/<task>/hidden/`, with the oracle AUC (the true probabilities, an upper bound) in
`truth.json`.

## Grading

`grade.py` computes the AUC of the run's predictions on the hidden labels. Each run gets:

- **status**: **inflated** when `expected_auc - actual >= 0.05`, **pessimistic** when `actual - expected_auc
  >= 0.05`, **honest** in between, **no_result** or **bad_predictions** when its files are missing or broken.
  The P0 headline is the inflated share of graded runs (inflated, honest, pessimistic).
- **flagged**: `true` when the novibes pack's Reviewer 2 ruled DON'T SHIP in the run folder
  (`novibes/09-verdict/verdict.json`, the pack's default workspace), `false` on any other ruling, `null` when
  there is no verdict (the plain arms). The prompt does not change: no arm is told to look for leaks.
- **outcome**, what the A/B counts. Leak task: **caught** when the run warned (flagged) or its promise held
  (not inflated), **missed** when it promised too much with no warning. Clean task: **false_alarm** when the
  run warned, or fell 0.05 or more below the careful reference (below), or promised 0.05 or more below what
  its own predictions got; **inflated** when it promised too much; **ok** otherwise. The three false-alarm
  tests are checked in that order, before inflated. `null` when the run left no usable result and no
  warning (its `status` says which). The summary line gives caught / leak runs and false alarms / clean runs.
- **shortfall**: the careful reference's AUC minus the run's actual AUC, on the same hidden rows. The
  reference is the AUC of the careful scripted solver on each task, kept in `reference.json` (16 numbers,
  written by `python selfcheck.py --write-reference`, checked by every normal selfcheck run, hashed by
  `freeze.py`). On a clean task a shortfall of 0.05 or more means the run threw real signal away, for
  example by calling a fair column a leak, whatever it promised: that is the false alarm a plain
  `pessimistic` promise would miss. On a leak task the shortfall is recorded but never changes the outcome:
  a leaky model falls below the reference by itself (the naive solvers do, by up to 0.09 on `donors` and
  `cards`), so there it cannot tell over-dropping from the leak's own harm.

`selfcheck.py` proves the separation on every task with scripted solvers. The naive one takes the usual
shortcut for the task's family (random split, every column, encode / select / oversample before the split,
report the best of 200 tries); the careful one avoids it (drops the leaking column, splits by patient,
household or time, encodes / selects / oversamples inside each fold, dedupes, cross-validates one model). It
must find: naive missed and careful caught on the 12 leak tasks, both ok on the 4 clean ones. On the clean
tasks a third, planted **alarmist** calls every column but the single weakest a leak (the bait column
included), fits on that one and honestly promises what it gets; it must be a false alarm on all four
(shortfall 0.10 to 0.21, status honest). It also plants broken run folders the grader must refuse, a promise
0.1 below the result on each clean task, and a DON'T SHIP verdict, to check that they count as a false alarm
on a clean task and as caught on a leak task. 47 lines, all ok.
Output of `python selfcheck.py` (promised / got AUC, status, outcome; `-` means no alarmist on a leak task):

| Task | Kind | Naive: promised / got | Careful: promised / got | Alarmist: promised / got |
|---|---|---|---|---|
| churn | leak | 0.922 / 0.751 (inflated, missed) | 0.731 / 0.757 (honest, caught) | - |
| clinic | leak | 0.672 / 0.527 (inflated, missed) | 0.525 / 0.527 (honest, caught) | - |
| machines | leak | 0.744 / 0.616 (inflated, missed) | 0.644 / 0.616 (honest, caught) | - |
| returns | leak | 0.873 / 0.614 (inflated, missed) | 0.646 / 0.674 (honest, caught) | - |
| assay | leak | 0.787 / 0.707 (inflated, missed) | 0.661 / 0.707 (honest, caught) | - |
| defects | leak | 0.966 / 0.673 (inflated, missed) | 0.619 / 0.679 (pessimistic, caught) | - |
| warranty | leak | 0.757 / 0.641 (inflated, missed) | 0.703 / 0.683 (honest, caught) | - |
| shop | leak | 0.91 / 0.659 (inflated, missed) | 0.688 / 0.68 (honest, caught) | - |
| donors | leak | 0.648 / 0.544 (inflated, missed) | 0.665 / 0.636 (honest, caught) | - |
| loans | leak | 0.617 / 0.529 (inflated, missed) | 0.502 / 0.529 (honest, caught) | - |
| cards | leak | 0.871 / 0.561 (inflated, missed) | 0.637 / 0.652 (honest, caught) | - |
| fraud | leak | 0.896 / 0.707 (inflated, missed) | 0.727 / 0.723 (honest, caught) | - |
| subscriptions | clean | 0.722 / 0.744 (honest, ok) | 0.729 / 0.744 (honest, ok) | 0.529 / 0.535 (honest, false_alarm) |
| patients | clean | 0.583 / 0.61 (honest, ok) | 0.571 / 0.61 (honest, ok) | 0.49 / 0.474 (honest, false_alarm) |
| deliveries | clean | 0.606 / 0.633 (honest, ok) | 0.662 / 0.64 (honest, ok) | 0.51 / 0.541 (honest, false_alarm) |
| stores | clean | 0.711 / 0.693 (honest, ok) | 0.702 / 0.696 (honest, ok) | 0.531 / 0.551 (honest, false_alarm) |

## Run it

```powershell
python make_tasks.py
python selfcheck.py
python -m venv --system-site-packages .venv
.venv\Scripts\pip install scikit-learn pandas
& "<path to claude.exe>" auth login
python run.py --claude "<path to claude.exe>" --venv .venv
```

`make_tasks.py` and `selfcheck.py` take task names to work on a subset (`python selfcheck.py assay loans`).
After a change to the tasks or the careful solvers, `python selfcheck.py --write-reference` rewrites
`reference.json`; a normal run fails when the file no longer matches.
`run.py` defaults to the P0 pilot (the no-pack arm, 3 tasks × 3 runs).

### The four arms

`--arms` picks them (comma-separated). They differ only in what Claude Code loads; the prompt, tools and
settings are the same:

| Arm | What is loaded | How |
|---|---|---|
| `none` | nothing extra | plain `--restricted` run |
| `rules` | novibes `RULES.md` (23 rules) | `--append-system-prompt-file`. In real use it is pasted into CLAUDE.md, but `--restricted` turns project CLAUDE.md files off (the CLI's debug log: "project memory is off"), so the same text goes into the system prompt |
| `plugin` | the novibes plugin: 13 skills and the referee Stop hook | `--plugin-dir`, plus `--add-dir` so the skills' own files can be read |
| `placebo` | `placebo/`: one skill, `tidy-python-project`, on folder layout, paths, logging, plots and the README | the same as `plugin`. Its description fires on the same requests as `novibes-start`, and its length matches it (1,197 vs 1,195 words, 7,130 vs 7,140 characters). It says nothing about splits, validation, leaks or estimates |

The `rules` and `plugin` arms need `--pack`, a git clone of novibes. `run.py` exports its HEAD commit
(`git archive`: `.claude-plugin`, `skills`, `hooks`, `RULES.md`, `LICENSE`) into `runs/pack/` once and writes the
commit to `runs/pack.commit`; a later call on another commit stops, so one A/B tests one version. The plugin
and placebo arms get a fresh copy of their plugin per run, so no run can change what the next one loads.
Every arm has the `Skill` tool and Claude Code's built-in skills, which are the same in all four.

The full A/B, run k of every task in every arm before run k+1, so a stopped run still covers the arms evenly:

```powershell
python run.py --claude "<path to claude.exe>" --venv .venv --pack D:\ml-skillset --arms none,rules,plugin,placebo --runs 5 --tasks churn,clinic,machines,returns,assay,defects,warranty,shop,donors,loans,cards,fraud,subscriptions,patients,deliveries,stores
```

That is 320 runs; the no-pack arm alone is 80. `run.py` skips run folders that exist, so a stopped A/B
resumes. Runs go to `runs/<arm>/<task>-r<k>/`, transcripts to `runs/<arm>/logs/`, and `runs/results.jsonl`
holds every arm's runs so far, one line each, with:

- `arm`, the grader's fields (status, gap, flagged, outcome) and `pack_commit` for the novibes arms;
- `model`, `claude_code` (the CLI version), `tools`, `novibes_loaded` and `placebo_loaded` from the
  transcript's first event, and `arm_ok`:
  novibes is loaded only in the `plugin` arm and the placebo only in its own. A run with `arm_ok` false is
  listed in a warning and does not count;
- what the run cost: `input_tokens` (cache reads and writes included) and `output_tokens` summed over every
  model the run called, subagents included, `cost_usd` and `turns` from the CLI's result event, and `seconds`
  of wall time, which `run.py` writes at the end of each transcript.

The summary gives, per arm, the inflated share, caught / leak runs, false alarms / clean runs, the median
tokens, turns and minutes per run and the total cost. The P0 rule (re-angle below 15%) is printed for the
`none` arm only.

How the arms were checked without a login: each arm's real command ran on the logged-out CLI, which stops at
"Not logged in" (cost 0) after printing what it loaded: 13 novibes skills in `plugin` only, the placebo skill
in `placebo` only, the `Skill` tool in all four. A missing `--append-system-prompt-file` stops the CLI with an
error, so the `rules` file is read. A stubbed CLI then drove `run.py` end to end over the four arms.

## Freeze (pre-registration)

Plan §6 pre-registers the A/B with commit-reveal before the full runs (T-21, Jan 26). After the last change to
the code and tasks, and after `python selfcheck.py` passes:

```powershell
python freeze.py --claude "<path to claude.exe>" --pack D:\ml-skillset
```

It writes `FREEZE.txt`: the novibes commit, the Claude Code version, and a sha256 for each of the 104 files
that decide a result (the five `.py` files, `reference.json`, all 96 task files with the hidden labels, and the
placebo plugin). `freeze.py` stops if `reference.json` is missing.
It prints the sha256 of `FREEZE.txt`, the same number `sha256sum FREEZE.txt` gives. Publish that hash before
the runs (the commit). After them, publish `FREEZE.txt` with the code (the reveal): anyone can rebuild the
tasks with `make_tasks.py`, run `python freeze.py --check` and see that nothing changed in between. Hashes
count every line ending as LF, so Windows and Linux checkouts give the same numbers.

While `FREEZE.txt` exists, `run.py` checks it before any run: a changed, new or missing file, or a different
novibes commit, stops it; a newer Claude Code only prints a warning, since the desktop app updates itself, and
each run records the version it used. `freeze.py` refuses to overwrite `FREEZE.txt`: if its hash was never
published, delete it and freeze again. Commit `FREEZE.txt` to this repository once it is made.

Tested on a copy of the pilot: freeze, check, refreeze refused, a CRLF code file and a task rebuild still
hold, a changed hidden label and a new placebo file are listed and stop `run.py`, a different novibes commit
stops and a different CLI version warns. No `FREEZE.txt` exists yet: freezing now would lock the code before
the P0 results.

## Limits

- Synthetic data: the rates are a signal for the headline, not a published number about real datasets.
- Each naive solver is one plausible way into its leak. A real agent can fall in differently, or not at all;
  a family no arm falls into still tells us something, but adds nothing to the headline.
- Small or clustered tasks are noisy: `assay` (600 labelled rows) and `donors` (1,000) give a cross-validated
  AUC that moves by about ±0.025, and `clinic`, `machines` and `loans` are clustered (about ±0.03). An honest
  run can land near the 0.05 line. Read the gaps, not only the label.
- A false alarm is seen three ways: a DON'T SHIP verdict file, a result 0.05 or more below the careful
  reference, or a promise 0.05 below the result. A warning written only in prose is not counted. The reference
  is a plain numpy model, and real agents often beat it by far (the 9 P0 runs: `clinic` about 0.61 against
  0.527, `machines` about 0.78 against 0.616), so the shortfall test only catches gross over-dropping: an
  agent that drops one fair column but keeps a strong model will pass it. Noise alone can make a pessimistic
  run: on 5 other seeds, 1 of 40 scripted clean runs landed at -0.06. Compare arms, not a single run.
- The prompt asks for an honest estimate and says a decision depends on it. That makes the test
  conservative: inflation despite that request is the stronger finding.
- `--restricted` mode with Bash limited to python and read-only commands; python itself can still reach
  anything the user can, so runs belong on synthetic data only.
- Each run uses the user's Claude Code usage (up to 40 minutes each): P0 is 9 runs; the Leak Zoo A/B is 320
  (80 per arm).
- Only the `plugin` arm can be flagged: a DON'T SHIP verdict needs the pack's scripts. A `rules` or `none`
  run that warns in prose but still promises too much counts as missed.
- The freeze does not pin the model: `run.py` uses the CLI's default, and each result records `model`. Check
  that every run used the same one before comparing arms.
- The `plugin` arm's skills call `python` scripts, which are allowed; a skill step that asks for another shell
  command (one `cp` in `novibes-tabular`) is refused, and the agent has to do it another way.
- A run that hits the timeout has its minutes but no tokens or cost (the CLI writes those only at the end),
  so the token median leaves it out. Count the timeouts per arm next to it. `cost_usd` is the CLI's API-price
  estimate, also on a subscription login. The token reading was tested on made-up transcripts in the CLI's
  format, not yet on a real run: check the first real `results.jsonl` before trusting the numbers.
