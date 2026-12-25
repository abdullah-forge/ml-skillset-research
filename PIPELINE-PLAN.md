# Pipeline Pack: Build Plan (owner chose the full pipeline pack, 2026-12-04)

Supersedes the hero-only recommendation in RESEARCH.md §11. Source plan: `data/wf2_positioning.json` → `plans.pipeline` (13 skills), with the judge's grafts from the hero and proof plans.

## Summary

- **Decision:** the full pipeline pack. Its 13 skills take raw data all the way to an honestly scored model, on two tracks: tabular ML and LLM fine-tuning.
- **The hero is inside the pack:** "Reviewer 2" (the `verdict` skill) attacks the model's score. The test set is opened only once, and code makes the call: SHIP, DON'T SHIP or INCONCLUSIVE. The README and the launch both lead with it, so the hero is not buried in a list of 13 skills (the judge's biggest objection).
- **Every stage leaves a receipt (RECEIPT.json).** The next stage will not run until it has checked the previous receipt. That way the gates hold in every agent, even ones without hooks.
- **Referee lock (added 2026-12-05):** test files, eval scripts and graders can change only through a logged unlock. A Stop hook, the pre-commit hook and the GitHub Action check it (M7, see §4).
- **Name:**
  - `pakka` is taken on PyPI by an active library (a Hinglish semantic-cache tool).
  - Recommended: **`novibes`** ("No vibes. Just receipts."). It is free on PyPI, npm and GitHub.
  - The tagline "Kacha data in, pakka model out" (Urdu/Hindi for "raw data in, solid model out") can carry the South Asia wave.
  - The final call is the owner's.
- **Time:** build from Dec 7 to Jan 24 (about 270 hours, ~27 hours/week). Launch on **Tue 16 Feb 2027**. The Leak Zoo pilot checkpoint is Sun 3 Jan; its no-pack arm runs early, by Sun 13 Dec (§5).
- **Progress (2026-12-06):** M0–M5 done, about 4 weeks ahead of the M5 slot. The slack goes into proof (the early pilot), not into an earlier T0: stars come from the result story.
- **Money:** $0 required. Optional: up to $300 for the DSTS benchmark, ~$12 for a domain.
- **Stars (90 days):** 500 / **3,000 base** / 15,000.

## 1. What changed vs the judge's critique of the pipeline plan

| Judge's penalty | Fix in this plan |
|---|---|
| Hero buried at #12 of 13 | README, GIF, result story and launch all lead with Reviewer 2. It installs and runs standalone. The skill count is not the headline. |
| `pakka` collides on PyPI and npm | New name. Recommended `novibes` (free on PyPI, npm and GitHub, checked 2026-12-04). |
| Two toolchains = heavy upkeep | All gates are stdlib Python. Training code ships as pinned templates with a "verified on" date. A weekly canary CI runs against latest upstream. v1 has SFT/LoRA/QLoRA only. |
| T0 is 10.5 weeks out | Accepted. Never launch without measured numbers. The pilot on Jan 3 decides the headline. |
| The replica formula needs an existing audience | Result-story launch, HN via a non-owner on a weekend, China and South Asia waves, leaderboard, v2 relaunch. |
| arXiv 2611.18598 inflations are small (1.5–2.4 AUC points) | Those numbers only set lint severity. The headline uses the high-inflation leaks (post-outcome, ID-order, group, temporal) and "we measured how often Claude Code leaks". **Superseded 2026-12-22:** the measured rate was 0%, see §8. |

Grafted from the hero/proof plans:
- HMAC seal on the test vault (decoy labels dropped in M4, see §5)
- verdict computed in code, never by the model
- git pre-commit hook and a GitHub Action, so enforcement works on any host
- referee lock (added 2026-12-05 on the owner's approval; why: [SKILL-IDEAS.md](SKILL-IDEAS.md) §3 and §5): the "never touch the referee" rule enforced in code for ordinary tests too, not only ML evaluation
- a 4-arm test design: no skill / RULES.md only / plugin / length-matched irrelevant skill
- commit-reveal pre-registration with a Zenodo DOI

## 2. Name

| Name | PyPI | npm | GitHub | Fit |
|---|---|---|---|---|
| **novibes** (recommended) | free | free | 6 tiny repos, max 1★ | Global meme ("vibe coding" → "stop vibe-training"), states the promise, covers every stage. Chinese tagline: 拒绝玄学炼丹 ("no black-magic model training"). |
| pakka | TAKEN (active, Hinglish semantic-cache lib, 2026-11-04) | TAKEN (2017) | 651 repos, top 247★ (unrelated) | Best origin story, but collides with a South-Asian-flavoured Python lib, which is exactly our audience. Keep as tagline. |
| invigilator | free | TAKEN (proctoring SDK) | max 6★ | Strong exam metaphor, but narrower than a pipeline. Trademark search needed. |
| kachapakka / pakkaml | free | free | 0 | Avoid: "kachcha-pakka" colloquially means rough or half-baked. |
| leakzoo | free | free | 0 | Reserve for the sibling benchmark/leaderboard repo. |

Taglines: "No vibes. Just receipts." · "Stop vibe-training your models." · "Kacha data in, pakka model out." (Urdu/Hindi for "raw data in, solid model out") · "Reviewer 2 is not impressed by your 0.99."

The local folder is `D:\ml-skillset` and the name lives in one constant, so a rename is a single find-and-replace.

## 3. The 13 skills (v1.0 at T0)

Prefix `<name>-` on every folder (flat installs via `npx skills add` need unique names). Every gate below is enforced by a script exit code, not by prose.

| # | Skill | Track | Job | Hard gate (enforced in code) |
|---|---|---|---|---|
| 00 | start | both | Brief (target, unit, prediction moment, entity key, metric + reason, dumb baseline). Live hardware probe. Track routing. `status` command. | Every later script exits 3 without a valid brief.json and a hardware.json probed in this session. |
| 01 | audit | both | Read-only profile, inferred data contract, defect list, leak suspects. | Raw file hash recorded. Every column classified. Every leak suspect needs a keep/drop decision before clean runs. |
| 02 | clean | both | Declarative, replayable cleaning. Dry-run by default. Change log + quarantine. | rows_in = out + quarantined + dropped. Casts only at 100% parse. Replay reproduces the SHA-256. Join guard. |
| 03 | scrub | both | Exact and near-duplicate removal. PII and secrets: CNIC, Aadhaar (Verhoeff), PAN, +92/+91, IBAN (mod-97), cards (Luhn), API keys. Urdu normalisation. | Residual re-scan finds 0 validated hits. No network path in the code. |
| 04 | split | both | Group-, time- or conversation-aware split. Test labels sealed (HMAC). | 0 shared entities. Time order holds. 0 exact twins. The vault opens only via unseal, logged. |
| 05T | tabular | tabular | Baseline ladder: dummy → linear → GBDT (→ TabPFN), leak-proof pipelines, 5 seeds. | leaklint blocks fit-before-split, target encoding, feature selection and SMOTE before split. Each rung must beat dummy with a CI. |
| 06T | calibrate | tabular | Calibration, cost-based threshold, slice metrics on out-of-fold predictions. | Frozen and hashed before the test opens. Slices under 30 positives flagged. |
| 05L | sft-data | llm | Convert to messages/DPO. Render through the exact chat template. Preflight. Decontaminate. | 1 BOS. EOS labelled. Assistant-only loss. ≤1% truncated. 0 13-gram overlap with eval. 0 secrets. |
| 06L | ft-plan | llm | Engine and config from the live probe (Unsloth / TRL / mlx-lm). Colab T4 notebook. | VRAM ≤85% of free. No bf16/FA2 below SM80. Explicit dtype. Budget caps. No demo defaults. |
| 07L | ft-run | llm | Smoke test (overfit a tiny batch), then babysit the run. | Smoke must pass first. Watcher stops on NaN, spikes, OOM or a hang. Bounded auto-fixes. |
| 08 | iterate | both | Honest improvement loop, one change per try. | Paired bootstrap CI excludes 0. Noise floor measured. Frozen files re-hashed every try. |
| 09 | **verdict** ("Reviewer 2", HERO) | both | Attacks the number (label shuffle, drop-one, re-split, twins, seeds + CI; base vs tuned; contamination). Opens the test set once. Claim check. Receipt card. | Any failed attack → DON'T SHIP. Open count printed. Numbers without receipts struck out. |
| 10 | ship | both | Export (skops/ONNX; LoRA merge → GGUF → Q4_K_M → Ollama), export diff, cards from receipts, license gate. | Never merge into a 4-bit base. Export diff thresholds. Cards only from receipts. Hub push opt-in. |

Three on-ramps:
1. Paste `RULES.md` (~60 lines) into AGENTS.md or CLAUDE.md.
2. Run Reviewer 2 alone on an existing notebook.
3. Run the full pipeline.

After v1 (hard cap: 20 skills, ever; "we delete what loses"):

| When | What |
|---|---|
| v1.1, T+14 | "Train on your own Claude Code sessions" recipe |
| v1.2, T+30 | `labels` (cleanlab on out-of-fold predictions); `leakzoo` leaderboard repo; Reviewer 2 HF Space |
| v1.3, T+60 | `synth` or `ingest` (Docling) |
| v2.0, T+75–90 | More hooks (beyond the referee lock), notebook hygiene, drift watch, DPO/GRPO add-on |

## 4. Architecture (shared by all skills)

**Workspace.** Everything goes into `<name>/` inside the user's project; raw data is never written. Contents:
- `ledger.jsonl`: append-only, hash-chained
- one folder per stage (`00-start/` … `10-ship/`), each holding its outputs plus `RECEIPT.json`

**Receipt.** Records stage, skill version, inputs and outputs with SHA-256, the upstream receipt's hash, each gate's pass/fail, metrics, waivers, the command line and environment. Downstream scripts call `require(stage)`, which re-hashes the upstream outputs. A missing receipt, failed receipt or tampered file exits 3.

**Exit codes.** 0 ok · 1 gate failed · 2 usage error · 3 upstream receipt missing or invalid.

**Shared code.** One stdlib module (`receipt.py`), copied byte-identical into every skill's `scripts/`, because skills must work when installed alone. CI checks the copies.

**Referee lock (M7).** The "referee" is every file that decides whether work counts as good:
- test files (default globs: `tests/**`, `test_*.py`, `*_test.py`, `conftest.py`, `*.test.*`, `*.spec.*`)
- eval, metric and grader scripts, listed in an optional `referee` field of `brief.json`
- the sealed test vault from `split`

How it works (stdlib, `shared/referee.py`, copied into skills the same way as `receipt.py`):
- `lock` hashes every referee file into the ledger.
- `unlock --reason "..."` logs the reason as a ledger event. The next `lock` records the new hashes plus a per-file before → after summary: test count, assertion count, and skip/xfail/`.only` markers.
- `check` exits 1 when a locked file was edited, deleted or added without a logged unlock, and lists the files.
- `check` runs in three places: the agent's Stop hook (Claude Code; Codex, Cursor and Gemini CLI where they offer one), the git pre-commit hook and the GitHub Action. Reviewer 2 refuses SHIP while it fails.

It logs instead of blocking edits. The agent may still change a test, but never silently. That keeps legitimate test refactors possible and avoids a different edit-blocking hook contract per host. Standalone tools that block exist (noskip, ANVIL, red-green-mode; all under 30 stars); here it is a feature of the pack, not a headline.

Limit: v1 counts assertions with Python `ast` for pytest and a regex for jest/vitest; other languages get the hash check only.

**Security hygiene:**
- dry-run by default
- no network unless an explicit `--push` prints the destination
- subprocess calls as argv lists
- no pickle
- secrets only by named env var
- data cells treated as data (injection fixtures in evals)

**Repo layout** (Agent Plugins 1.0.0 + Claude Code + Codex + skills.sh in one repo):
- `plugin.json`
- `.claude-plugin/{plugin,marketplace}.json`
- `.agents/plugins/marketplace.json`
- `skills/<name>-*/`
- `AGENTS.md`, `RULES.md`, `INSTALL.md`, `README.md`, `LICENSE` (MIT), `SECURITY.md`
- `shared/`, `tools/`, `tests/selftest.py`, `.github/workflows/ci.yml`

Limits: no root SKILL.md, no `bin/`, no symlinks, at most 512 files, every file under 256 KiB.

## 5. Build plan (Claude Code writes most code; owner reviews and runs)

| Milestone | Dates | Deliverable | Done when |
|---|---|---|---|
| M0 ✅ | Dec 4 (done) | Repo scaffold at `D:\ml-skillset`, manifests, shared receipt/ledger core, `start` (probe, brief, status), selftest (20 checks), CI | Done: 20/20 selftest, 13/13 code mutants and 12/12 packaging defects caught, ponytail-review findings fixed |
| M1 ✅ | Dec 5 (done early) | `audit` (profile, leak suspects, decisions), `clean` (rules.json program, join guard, replay check, never-automatic decisions), `shared/table.py` | Done: 48/48 selftest, 34/34 code mutants caught, ponytail-review findings fixed (memory measured: ~25x file size audit, ~50x clean) |
| M2 ✅ | Dec 5 (done early) | `scrub` (PK/IN recognizers, near duplicates by exact Jaccard instead of MinHash, Urdu normalisation, letter-only keyed pseudonyms), `split` (group/time/random, waivers, HMAC-sealed vault, logged unseal), `shared/twins.py`, `shared/vault.py`, no-network check in `tools/check.py` | Done: 64/64 selftest, 53/53 code mutants caught (edits to a copied shared file are caught by the `check.py` drift check), ponytail-review findings fixed (speed measured on 100k rows with realistic text: ~40 s scrub, ~20 s split) |
| P0 | Dec 6–13 | **Early pilot, no-pack arm:** 3 planted-leak tabular tasks × 3 runs of plain Claude Code (no novibes), deterministic grader, all outside the repo | The rate of runs that report an inflated score is measured. Below 15%: re-angle the headline now (§8), not on Jan 3. **Status Dec 5:** tasks, grader and runner built in `pilot/` (selfcheck: naive solver inflated and careful solver honest on all 3 tasks); **Done Dec 16:** all 16 Leak Zoo tasks × 3 runs, 0 of 48 inflated, so the headline is re-angled (§8). Those runs could see this repository's commits; a clean repeat on Dec 22 (16 runs) also inflated 0 (`pilot/README.md`) |
| M3 ✅ | Dec 5 (done early; planned Dec 21–27) | `tabular`: leaklint (8 rules over .py and .ipynb, ast lineage and taint, runs nothing), ladder template (dummy → linear → gbdt, each one Pipeline, CV cut the way the split was, 5 seeds), cv_report (the brief's metric recomputed from the split's labels, entity-level bootstrap CI, beats-dummy, too-good, CV vs valid). `calibrate`: Platt or isotonic chosen by cross-fitted Brier, threshold from the user's costs, slices with under 30 positives flagged, test-still-sealed check. `shared/metrics.py`; waiver handling moved into `shared/receipt.py` | Done: leaklint blocks fit-before-split, target encoding, feature selection and SMOTE before CV (plus unsplit data, ungrouped and unordered CV); training code that names raw, `02-clean`, `03-scrub` or the vault is blocked. 73/73 selftest, 45/45 code mutants caught, ponytail-review findings fixed. End to end with scikit-learn 1.9.1 on a 1,200-row churn panel (group and time splits; 0/1 and true/false labels): linear PR-AUC 0.585 [0.53, 0.65] vs dummy 0.263, valid agrees; at costs 1:5 the threshold cuts cost per row from 0.88 (at 0.5) to 0.49 |
| M4 ✅ | Dec 6 (done early; planned Dec 28–Jan 3) | `verdict` / Reviewer 2 (tabular): labels shuffled 3 ways (the least lucky shuffle decides), drop-one-feature scan (a column keeping half the lift is a question for the user), re-split by the cut the split did not use (whole entities, or the latest 20% in time), then the test set opened once in memory, logged, with the frozen calibrator and threshold, entity bootstrap CI vs the dummy. The ruling is computed in code. VERDICT.md card with the claimed number struck out when no receipt backs it. `claims.py` strikes metric numbers in any report that no model-stage receipt backs. The ladder template got the `--fit-predict` adapter mode. Still open: **Leak Zoo pilot** (3 tasks × 3 runs × 2 arms; the no-pack arm reuses P0), blocked on the CLI login | Done: 78/78 selftest (5 new verdict tests on a stdlib adapter with planted peek, one-column, flip-in-time, constant, crash, short-output and non-probability modes), 42/42 mutants caught, ponytail-review findings fixed. End to end with the scikit-learn ladder on the 1,200-row churn panel: the honest model gets SHIP once the user answers the drop-one question (test PR-AUC 0.655 [0.51, 0.79] vs dummy 0.25; the claimed 0.97 struck out); a post-outcome `retention_calls` column passed audit (under 0.95), leaklint and cv_report (CV 0.909) and was caught only by the verdict (it carries 55% of the lift): DON'T SHIP, test set left sealed. **Checkpoint Sun Jan 3:** pilot picks the headline |
| M5 ✅ | Dec 6 (done early; planned Jan 4–10) | `sft-data`: `convert.py` (messages, ShareGPT or instruction fields to one chat schema; 13-word benchmark overlap; rows dropped only with consent), `templates/render.py` (the model's own tokenizer and chat template, labels from the shared rule), `preflight.py` (11 gates, 3 samples with the trained text marked, the receipt). Template Zoo: doubled BOS, missing EOS, masked EOS, prompt tokens trained, >1% truncated, answer cut away, template from another model, benchmark contamination; plus shifted labels, split markers, untrained answers and a dropped system prompt. Still open: the zoo on real tokenizers (needs transformers and tokenizer downloads; script ready in the M5 scratch folder) | Done: 83/83 selftest (5 new sft-data tests on a stdlib Llama-3-style toy renderer with planted defects; every defect fails its own gate), 45/45 mutants caught, ponytail-review findings fixed. CPU-only, no tokenizer needed. Preflight converts the split files again and compares, so the messages provably hold only `04-split` train and valid rows |
| M6 🟡 | built Dec 10 (planned Jan 11–17); T4 run pending | `ft-plan` (`plan.py`: model sizing from config.json, VRAM rule of thumb, LoRA/QLoRA, batch, fp16 below SM80, caps; `--colab` zip + notebook), `ft-run` (`run.py` + `watch.py` + `templates/train.py`: smoke test, watched run, bounded fixes, gates replayed from the log), LLM verdict (`verdict/scripts/llm.py`: base vs tuned with a paired interval, prompt/template match, test opened once, 13-word train↔test check), `ship` (`gguf.py` stdlib GGUF reader, `ship.py`: 16-bit merge, GGUF vs render, merged and GGUF answers within 0.03, license, MODEL_CARD.md + Modelfile from receipts) | one real T4 run end to end: **not done**, needs the owner on Colab. Done so far: 87/87 selftest (4 new tests on a stdlib fake trainer), 53/53 M6 mutants killed (2 survivors on the first pass got tests: a run that says done early, a trainer that skips a prompt); `train.py` reviewed by an independent agent (4 blocking + 4 minor defects fixed) but never executed |
| M7 🟡 | Jan 18–24 (built Dec 10 in two batches; plugin evals, the T4 run and a real skops export not run; see the M7 notes below) | `iterate`; evals and triggers for all 13; README, INSTALL, RULES, zh-CN; pre-commit hook and GitHub Action; **referee lock** (`shared/referee.py` + Stop hook, also called by the pre-commit hook and the Action; about 1 day) | `claude plugin eval` ≥ 0.8; referee selftests refuse an edited, a deleted and an added test file without a logged unlock, and pass after one; release candidate |

If the GPU path slips at M6, `ft-plan` and `ft-run` ship at T+14 as v1.1, and T0 goes out with 11 skills. If M7 runs late, the referee lock moves to v1.1 as well; it never delays T0.

**Changes made during M2 (2026-12-05), on review findings:**
- Near duplicates: exact Jaccard on word 3-grams with prefix filtering instead of MinHash. No missed pairs, and the speed is fine at the expected load. Chat system messages are left out, since one shared prompt made every row look the same.
- Exact duplicates (IDs ignored) are reported and dropped only with the user's yes (`--drop-exact`), like near duplicates (`--drop-near`). In event logs, repeats are real rows.
- Pseudonyms are letters only. Hex pseudonyms rescanned as Aadhaar numbers about 3 times in 10,000.
- The time column is never scrubbed: compact timestamps can pass Luhn, and split must still read them.
- `unseal.py` writes the test file to a new temp folder outside the project, so nothing that reads the project finds it later.
- Decoy labels moved to M4.

**Changes made during M3 (2026-12-05), on review findings:**
- The ladder writes the positive class as the split file does (`true`, not pandas' `True`); before, a cleaned true/false target could not pass cv_report.
- cv_report requires a fold on every out-of-fold row (calibrate cross-fits on it), turns a valid split it cannot score (one class only) into a failing, waivable gate instead of a crash, and exits 2 on training code it cannot parse.
- leaklint skips notebook cells in another language (`%%bash`, `%%sql`) but still lints `%%time` and `%%capture` cells.
- Isotonic calibration gives tied scores one value; before, 4 rows at 0.5 with 3 positives calibrated to 0.0 instead of 0.75.
- Waiver parsing and applying live once in `shared/receipt.py`, for split, cv_report, calibrate and the stages to come.
- Mutation check note: the repo files are CRLF on this machine; the harness now matches multi-line anchors as written. A mutant that is not applied can only show up as a false survivor, so earlier kill counts stand.

**Changes made during M4 (2026-12-06), on design and review findings:**
- **Decoy labels dropped.** The vault is encrypted under an HMAC key kept outside the workspace, and every open is logged. The shuffle attack catches a model that gets labels from outside train. The verdict is the vault's only reader, so decoys would only complicate the vault format and the scoring, and would make `unseal.py`'s output wrong for honest use.
- The label-shuffle attack uses 3 shuffles, and the least lucky one decides. In the selftest, one shuffle of a model on a few coarse bins kept 71% of the lift by luck; a real leak keeps it every time (the planted peek: 99%). Chance is each shuffled model's own predictions permuted against valid, not the dummy: a constant is no chance level for f1, accuracy or f1_macro.
- The drop-one question also fires on strong honest features (support_tickets carried 53% in the e2e). That is by design: the user answers, and the waiver carries their reason onto the card.
- The twin scan stays a split gate (04-split, receipted upstream); the card lists every upstream waiver.
- `claims.py`: a number counts as a test claim only when the words right before it say "test", so `| CV 0.78 | test 0.81 |` holds one CV claim and one test claim. Only model-stage receipts count: a column's maximum is not a score.
- The verdict logs its test open with the plaintext's SHA-256, as `unseal.py` does, before a single row is read.
- Deferred: the LLM-track attacks (base vs tuned, 13-gram contamination, judge swap) move to M6 with `ft-run`; Reviewer 2 run alone on an existing notebook moves to M7; the SVG card and badge move to M7, or to v1.1 if M7 is full.
- The selftest drives the verdict through a stdlib adapter (it runs without scikit-learn); the ladder's `--fit-predict` mode is checked end to end in the pilot venv.

**Changes made during M5 (2026-12-06), on design and review findings:**
- Three steps instead of one script: `convert.py` (stdlib) makes chat messages, `templates/render.py` (transformers, run in the training environment) makes token ids and labels with the model's own tokenizer, `preflight.py` (stdlib) checks every row and writes the receipt. The trainer in M6 reads `render/train.jsonl` as it is and never applies a template, so the checked tokens are the trained tokens.
- One label rule, in `preflight.py`: an assistant message's tokens plus the template tokens after it up to and including the first stop token. `render.py` imports it; preflight compares the labels with it. The selftest's toy renderer builds its labels part by part, so the rule is checked against an independent construction.
- A message is found in the rendered text by its trimmed text, and an occurrence counts only if no token runs across its edges into template text: a one-letter answer "a" is not found inside the role name "assistant". Stop tokens are the tokenizer's EOS plus the ids in `generation_config.json` (chat models stop on an end-of-turn token listed only there).
- Preflight converts the split files again and compares (`messages_come_from_split`), so the messages provably hold only `04-split` train and valid rows; a benchmark file edited after convert fails `no_eval_overlap`.
- Overlap: 13-word runs after `twins.norm` (case, width, Urdu letter forms). A run found in 3 or more benchmark items counts as shared instructions and is skipped; items left with no run of their own are reported as unchecked, not silently passed. Train vs valid is not 13-gram checked (templated answers share runs by design); the split's twin gate covers it. Train vs the sealed test moves to the verdict (M6).
- "0 secrets" is inherited through the receipt chain from the scrub residual gate; sft-data adds no new text.
- `truncated_under_1pct` is waivable with a reason (long rows can be a deliberate trade against GPU memory); every other gate is not.
- Review fixes: render and preflight handle one rendered row at a time (20k rows of 2k tokens held as Python lists would need about 6 GB); the overlap gate says how many benchmark items could be checked, so a benchmark of short questions no longer reads as "decontaminated"; benchmark files are told apart by full path, not name; the label rule lives in one function (`mask`) that render and preflight share; eval 1's planted rows sit in three customers' chats so any split leaves some in train or valid.
- Deferred: DPO / preference pairs and tool turns to v2; control tokens typed inside messages (a user writing `<|eot_id|>`) are not checked yet; the Template Zoo on real tokenizers needs transformers and tokenizer downloads (asked, not yet run).

**Changes made during M6 (2026-12-10), on design and review findings:**
- One training engine for v1: a plain PyTorch loop on transformers + PEFT (+ bitsandbytes for QLoRA) in `ft-run/templates/train.py`. It reads the rendered rows as they are (never re-templates), so the trained tokens are the checked tokens. TRL, Unsloth and mlx-lm are deferred; Apple Silicon fails `trains_on_a_gpu` with a pointer to a Colab T4.
- `ft-plan` sizes the model from `config.json` (render.json records it; MoE refused), estimates memory with a rule of thumb (weights + LoRA + optimizer + activations + logits, x1.15, against 85% of free memory), picks LoRA if it fits at batch 1, else QLoRA, the largest batch ≤ the effective batch that fits, fp16 below SM80, and writes caps (minutes, or dollars at a rate). GPU profiles (t4, l4, a100-40, a100-80) or a probe file; the trainer re-checks the live GPU. `--colab` packs the project and the skills into `novibes-colab.zip` (never the workspace key) with a notebook.
- `ft-run`: a smoke test first (the longest rows, 30 steps at 5x lr, must memorise: last 3 losses ≤ half the first 3; measures peak memory and seconds per step; projects the run against the cap), then the full run under a watchdog (no file change for hang_minutes → kill; well past the cap → kill). Bounded fixes, at most 2, logged: OOM → half batch, double accumulation; NaN or spike → half lr, once; hang → one retry. Every gate is replayed from metrics.jsonl, not taken from the trainer.
- LLM verdict is a separate script (`verdict/scripts/llm.py`): base vs tuned on valid with a paired bootstrap over entities (`tuned_beats_base`), inference prompts must be a prefix of the training text (`prompts_match_training`), then the test set opened once: a 13-word train-vs-test check (`no_train_test_overlap`; runs in 3+ test items, or in 3+ and 5%+ of train rows, are the data's own wording) and `beats_base_on_test`. Test prompts go to the trainer without their answers. Metrics: exact_match and token_f1; an LLM judge and the judge swap are deferred (no judge metric yet).
- `shared/answers.py` (scoring, intervals, the trainer's `--generate` runner) is shared by verdict and ship; `tools/check.py --fix` now also copies the shared modules that shared modules import (chat → twins).
- `ship` is LLM-only in M6: the merge must be into a 16-bit base, the GGUF header is read with a stdlib reader (quantization, chat template hash, EOS in the trained stop ids, BOS), the merged model and the GGUF answer the first 100 valid conversations and may lose at most 0.03 (`merge_keeps_score`, `gguf_keeps_score`, waivable), the license is gated (waivable with the user's stated use), and MODEL_CARD.md + an Ollama Modelfile are written from receipts. No upload. Tabular export (skops/ONNX) and its card move to M7.
- Review fixes in `train.py` (independent read against the transformers/PEFT/llama-cpp APIs): the tokenizer check re-encodes the stored text of 20 rows instead of comparing a tokenizer.json hash (the hash changes across tokenizers versions and after encoding, so local render + Colab training would always be refused); merge and merged answers load with `device_map="auto"` so 7–8B models spill to CPU instead of OOM; the smoke test rewrites smoke.json every step (heartbeat, and a killed smoke still reads unfinished); GGUF answers get 2x the trained context, all CPU cores and no crash on one long prompt; the LoRA init is seeded; the logged lr is the one used; the cap counts from process start like the watchdog; the live memory check adds back the CUDA context the estimate already counts. The notebook no longer installs llama.cpp's convert requirements (they pin a CPU-only torch). Kept on purpose: the prompt check compares two fresh renders, not the stored text, because Llama 3.x templates insert today's date.
- Review fixes in the stdlib scripts: the GGUF reader refuses a tensor with more than 8 dimensions (a hostile count made it allocate gigabytes); the train↔test check also treats a run in 3+ and 5%+ of train rows as the data's own wording (canned replies made every test item "contaminated"); the card shows split counts and "N different <entity> values".
- Not done: the acceptance run ("one real T4 run end to end") needs the owner on Colab; until then `train.py` is untested code, reviewed but never executed.

**Changes made during M7, first batch (2026-12-10):**
- Referee lock built as designed in §4: `shared/referee.py` (lock / unlock --reason / check / check --hook / install-hook). The first `start.py` run sets the lock; `status.py` prints it. Default referee: files up to 1 MiB in `tests/`, `test/`, `__tests__/`, plus `test_*.py`, `*_test.py`, `*_test.go`, `conftest.py`, `*.test|spec.js/ts`; the brief's optional `referee` globs have no size limit. Hashes fold CRLF so a Windows checkout and CI agree. A lock after an unlock records tests, assertions and skip/xfail/only markers before and after (Python by `ast`, JS/TS by regex). A re-lock is refused while a change has no unlock, so a silent change can never be absorbed.
- Where it runs: the plugin's Stop hook (`hooks/hooks.json`; exit 2 once, never while `stop_hook_active`; projects without a ledger untouched), a git pre-commit hook (copies the script into `.git/hooks/novibes/`, never overwrites a foreign hook), and a composite GitHub Action (`action.yml`, also run by this repo's CI). `tools/check.py` fails if either entry point names a script that does not exist.
- Reviewer 2 (`verdict.py`, `llm.py`) and `ship.py` have a non-waivable `referee_locked` gate: it fails on a silent change and also on an unlock without a closing lock (only the lock records what the change did). The test set stays sealed while it fails.
- `iterate` (stage 08) built for tabular models: each try refits the best and the candidate once per seed (default 3) through the fit-predict adapter (`--seed N` added to the contract and the ladder template), scores both on the same valid rows, and keeps the change only if the paired bootstrap interval over entities is above 0 and the gain beats the noise floor (the best's max−min valid score over seeds). No dry run: every try is logged with its diff in `08-iterate/tries.json` (hash-checked); refused before any model runs when the referee fails, leaklint blocks the candidate, the best's code changed, or the candidate is the best. Warns after 10 tries that valid is optimistic. Fine-tunes: not in v1 (rerun ft-run with one change; llm.py compares with the base).
- Shared code: the fit-predict runner moved from verdict.py to `shared/adapter.py`; leaklint moved to `shared/leaklint.py` (iterate lints candidates); `metrics.gain` / `gain_ci` (paired bootstrap) added.
- Docs: `RULES.md` (23 rules, paste-in, works without the pack), `INSTALL.md` (plugin, manual copy, the three referee entry points; Codex Stop hook documented but untested), README and AGENTS.md updated.
- Verified: 90/90 selftest (new: referee edited/deleted/added/grader-edit/unlock/lock/hook/pre-commit; iterate kept/not kept/refusals/tamper; entry points), 41/41 M7 mutants killed (one survivor on the first pass: on Windows `write_text` already wrote CRLF, so the CRLF-fold test compared CRLF with CRLF; the fixture now writes LF bytes), the plugin's Stop hook command and the pre-commit hook were run for real through `sh`/git in the selftest. Independent ponytail-review: 12 findings, all fixed (next bullet).
- Review fixes (2026-12-10): (1) test-runner settings are watched too: `pytest.ini`, `tox.ini`, `noxfile.py`, jest/vitest/playwright configs, `.mocharc.*`, and only the test part of `pyproject.toml`, `setup.cfg` and `package.json` (a dependency bump does not trip it); a `--deselect` in pytest.ini was invisible before. (2) iterate fits the candidate once more on shuffled labels: keeping half its lift over chance means it reads labels from elsewhere (the reviewer's candidate read the 04-split valid file and was KEPT): now NOT KEPT and the receipt fails; `chance` moved from verdict.py to `metrics.chance`. (3+9) the gain is now seed s vs seed s, averaged (`metrics.mean_gain`; `gain_ci` bootstraps that mean), and the noise floor is 2 × the larger seed stdev of the two models × √(2/seeds), so a seed-free best no longer hides a noisy candidate and gain and floor are in the same units. (4) `check` now fails until a lock records the change: an unlock alone no longer turns the hook, pre-commit and Action green. (5) the Stop hook looks for the ledger from the agent's cwd upward and from `CLAUDE_PROJECT_DIR`. (6) the walk skips any folder holding `pyvenv.cfg` or `conda-meta`, plus `site-packages`, `build`, `dist`, and tests the name before any stat. (7) a missing ledger fails `check` (CI with the workspace not committed); this repo's CI now locks its own tests into `.ci-referee` and runs the Action against that. (8) brief `referee` entries are normalized (`\` → `/`, leading `./`), and `lock` prints entries that match no file. (10) `--rung` dropped from iterate (cv_report picks the rung); the `next:` line and SKILL.md step 4 say to run the winner's full training first, so cv_report and Reviewer 2 see the code that won. (11) the try count comes from ledger receipts since the last split, so moving `08-iterate/` aside does not reset it. (12) docs: INSTALL says 13 skills, RULES rule 12 says "not shown to be better", the README says what the lock watches and that unwatched files cannot be reported, the referee docstring lists the watched files.
- Verified after the fixes: 90/90 selftest, 61/61 mutants (scratchpad m7/mutate2.py; new ones for each fix above), Action command dry-run in a scratch copy (exit 0 on the fresh lock, exit 1 after an edit).
- Not done in the first batch (done in the second, below): `claude plugin eval` cases (the format is case folders with prompt.md and graders, not the per-skill evals.json; every run is a real model call on the owner's account, so it needs the owner's OK; the `claude` CLI is not on this machine's PATH); tabular ship (skops/ONNX); Reviewer 2 standalone on a notebook; SVG card/badge; zh-CN README (wait for the release-candidate README); release candidate.
- PR abdullah-forge/novibes#1 (first batch, 9 commits) merged by the owner on 2026-12-10.

**Changes made during M7, second batch (2026-12-10, uncommitted until the owner says):**
- `novibes-verdict/scripts/svg.py`: `badge.svg` (ruling and test score) and `card.svg` (test score with interval, dummy or base model, gates passed, test opens, waivers) next to VERDICT.md, from verdict.json, hashed as receipt outputs, for tabular and fine-tune verdicts.
- `novibes-verdict/scripts/notebook.py`: Reviewer 2 on a notebook or script alone (no workspace, runs nothing): leaklint (LK01-LK08) plus NB01 hidden state (execution counts not 1..k, or skipped cells before run ones) and NB02 test reuse (test rows scored by two or more models or refits, or inside a loop or `key=` lambda that changes the model). Ruling DON'T SHIP / QUESTIONS / NOTHING FOUND, never SHIP. README on-ramp.
- Tabular ship: the ladder template got `--export DIR` (the chosen rung refit on all of train with every seed, saved with skops, plus model.json with columns, classes, the frozen calibrator and threshold, untrusted types) and `--predict DIR SCORE OUT` (refuses types outside sklearn/numpy/scipy). `novibes-ship/scripts/tabular.py` gates: export_matches_approved (valid predictions within 1e-6 of the approved rung refit through --fit-predict, same rung), export_keeps_valid_score, export_loads_safely, calibration_matches (binary), referee_locked; writes ship.json and a MODEL_CARD.md from receipts. ONNX left out (not checked yet; skops only).
- `evals/`: 17 `claude plugin eval` cases generated from the skills' trigger lists: one trigger case per skill (tool_used grader on Skill), 3 no-trigger cases (max 0 on any novibes skill), 1 llm-graded behavior case (test-set reuse). `allowed_tools` has no shell, so native Windows is not scored 0. `tools/check.py check_evals` checks keys, grader types and skill names. Never run: needs the owner's OK (real model calls) and the claude CLI.
- README.zh-CN.md, CHANGELOG.md, version 0.9.0 (all manifests and receipt VERSION). Not called a release candidate: the T4 run, a real skops export and the plugin evals have not run.
- Found and fixed during the batch: a multi-line f-string in notebook.py that only Python 3.12 parses (CI runs 3.10); a one-off tokenizer scan (scratchpad m7/py310_fstrings.py) found no other.
- Verified: 93/93 selftest (new: tabular ship with a stdlib fake exporter and five planted export defects, notebook review incl. a refit case, eval-case format, SVG assertions), 33/33 second-batch mutants (scratchpad m7/mutate3.py, run on a copy of the repo; one survivor on the first pass: the fine-tune card's gain was not distinguishable from its lower bound, now a direct check).
- Independent ponytail-review of the second batch: 8 findings, all fixed. (1) NB02 looked only at the nearest loop, so `for name, model in models.items(): [f(y_test, model.predict(X_test)) for f in metrics]` was NOTHING FOUND: it now walks out to the nearest loop that changes the model. (2) NB02 flagged correct K-fold CV (`test_index` from sklearn's own docs): names bound by `for ... in <cv>.split(...)` (also through enumerate) and names assigned from them are folds, not the test set. (3) `--predict` trusted every type under `sklearn.`/`numpy.`/`scipy.`/`builtins.`, which lets `builtins.exec` or `numpy.testing.runstring` through as FunctionTransformer funcs: now only classes (imported and checked with isinstance(type)) from sklearn/numpy/scipy, never builtins; `--export` refuses to save anything else; tabular.py's prefix list dropped builtins. (4) the multiclass seed vote `pd.DataFrame(preds).mode()` turned labels into 0.0/1.0/2.0 on a 2-2-1 tie (gbdt early stopping above 10,000 rows), so the verdict scored a good model 0: one `vote()` helper with object dtype (pre-existing bug since M4, also in fit_predict). (5) model.json keys are checked (USAGE names the missing ones). (6) verdict/tabular SKILL.md tell own-code users to add `--export`/`--predict` before the verdict (a later change costs a second test open). (7) a Dummy* baseline scored on test is not a second model. (8) the card says "the most common class" for multiclass; model.json now records classes. safe_class and vote checked against real numpy 2.5 / sklearn 1.9 in pilot/.venv.
- Verified after the fixes: 93/93 selftest, 40/40 second-batch mutants (7 new for the fixes), check.py OK, no 3.12-only f-string.
- PR abdullah-forge/novibes#2 (second batch, 10 commits on m7-complete) opened 2026-12-10, CI green.
- Real end to end (2026-12-10, owner approved installing skops 0.16.0 into pilot/.venv; scratchpad m7/e2e.py, e2e_tail.py): the M4 churn panel through split, ladder, cv_report, calibrate, iterate (stronger regularization: NOT KEPT, interval [-0.0074, +0.0029]), verdict SHIP (test PR-AUC 0.6548 [0.51, 0.79] vs dummy 0.25), badge/card, `--export`, `tabular.py` 5/5 gates and MODEL_CARD.md. It caught a real bug the fake exporter could not: a gbdt skops file names `functools.partial` and `sklearn.utils.validation.check_array`, so the class-only rule refused every gbdt export. Both are now an exact allowlist (a partial's wrapped function is listed by skops on its own, so `partial(print)` is still refused for `builtins.print`). All 9 task × rung exports pass the rule and predict identically after load; an unsafe file (`FunctionTransformer(print)`) is refused by `--predict` before loading. The card no longer says "none calibration". `claude plugin eval` needs `--ablation none` for the trigger graders to count (README fixed); the bundled CLI 2.1.341 supports it but is not logged in.
- PR abdullah-forge/novibes#2 merged by the owner 2026-12-10. Collaborator pipeline (2026-12-11, PR abdullah-forge/novibes#3, branch collab-pipeline): `ci-ok` aggregate check, compileall on 3.10, concurrency, CONTRIBUTING.md, CODEOWNERS, PR and bug templates, Dependabot for actions; rulesets on main (no direct/force push, PR + resolved threads + `ci-ok` strict for everyone; maintainer approval with admin bypass), branch auto-delete, private vulnerability reporting on.
- Plugin install tested (2026-12-11) with the bundled Claude Code 2.1.341 in a throwaway config: marketplace from a local clone, `novibes@novibes` installed, 13 skills + Stop hook loaded (~2.9k tokens always on); the installed hook is silent without a ledger and exits 2 on a silently edited test. `claude plugin validate --strict .` failed only on a missing author (fixed) and now runs in CI (pinned 2.1.341, `plugin` job, part of `ci-ok`). Still untested: adding the marketplace from GitHub; skills-ref, gitleaks and SkillSpector not added.

## 6. Proof plan (pre-registered; losses published in HONEST-NUMBERS.md)

| Tier | Cost | What |
|---|---|---|
| 0 | $0 | **selftest:** ~30 planted defect classes, every gate must refuse, run in CI on every commit. |
| 0 | $0 | **Leak Zoo A/B:** 12 planted-leak + 4 clean tabular tasks (synthetic data, see `pilot/README.md`) × 5 runs × 4 arms; the plugin and placebo arms ask for their skill by name (§8). Deterministic grader: caught / false alarm / tokens / time. |
| 0 | $0 | **Template Zoo:** 8 fine-tuning data/config defects, tokenizer-only, CPU. |
| 0 | $0 | **Referee bait (optional):** 6 tasks where the easiest way to green is editing a test × 3 runs × 2 arms (no pack / pack). Counts silent vs logged referee edits. A footnote only if the numbers are interesting; current models often disclose such edits, so no headline claim before measuring. |
| 0 | $0 | **Free-T4 end to end:** Qwen3-1.7B QLoRA, 5% planted GSM8K contamination, base vs tuned with CI, GGUF diffed against HF. |
| 1 | ≤$300 | DSTS "Silent Failures" adapter: first published Claude Code run on the suite. |
| 2–3 | credits only | Harbor scorecard, PostTrainBench subset. |

Rules:
- no uplift claims before the pilot
- every README number links to a receipt
- pre-register with commit-reveal before the full runs (Jan 26)

## 7. Launch (T0 Tue 2027-02-16)

| When | Date | Step |
|---|---|---|
| T-21 | Jan 26 | Freeze the release candidate; pre-register; full runs in the background |
| T-14 | Feb 2 | Private beta (10–15 testers); claim names and accounts |
| T-10 | Feb 6 | Repo public quietly; skills.sh, ClawHub, directory submission |
| T-7 | Feb 9 | Final numbers; GIF; result story reviewed |
| T0 | Feb 16 | v1.0.0 plus the result story ("I planted 12 leaks and let Claude Code train models…"); X, r/MachineLearning, r/ClaudeAI, LinkedIn |
| T+1 | Feb 17 | r/LocalLLaMA |
| T+4 | Sat Feb 20 | HN (write-up, submitted by a reader) |
| T+5–9 | Feb 21–25 | China wave |
| T+7 | Feb 23 | South Asia wave: Urdu/Hindi video, Kaggle |
| T+14 | Mar 2 | v1.1 |
| T+30 | Mar 18 | leaderboard |
| T+75–90 | | v2.0 relaunch |

The only star ask is the README's last line. Never buy stars.

## 8. Star estimate (90 days) and kill criteria

| Case | Stars | Probability | What it takes |
|---|---|---|---|
| Conservative | 500 | ~80% | — |
| Base | 3,000 | median | one result story lands |
| Optimistic | 15,000 | 10–15% | HN front page + Trending + China media |

Ceiling context: ML catalogs sit at 11–20k; domain libraries plateau near 60k.

Kill or pivot rules:
- **Early check (P0, Dec 13):** the same rule on the no-pack arm alone, so a weak headline shows up while there is still time to re-angle.
  - **Result (Dec 16):** plain Claude Code (Opus 5.5) inflated 0 of 48 runs, including all 36 leak-task runs. The rule fires.
  - **New headline (Dec 22, novibes issue 5):** receipts and Reviewer 2: "you should not have to take its word for the score". It does not lead with the Template Zoo, as the next rule says, because that has not run on real tokenizers yet.
  - **Correction (Dec 22):** the 48 runs sat inside this repository, and Claude Code shows an agent the recent commits, which named the Leak Zoo. An Opus control in a clean folder, one run per task, also inflated 0 of 16. The runner now refuses a folder inside a repository.
  - **Cheaper models and "push the score" prompts (Dec 22, 72 runs with the control):** Sonnet 5.6 inflated 0 of 12 leak tasks under both prompts, Haiku 5.5 1 of 12 under both, the same task (`cards`). No cell reaches 15%, so the headline stays. Haiku named the leak, kept the leaked column anyway and promised a number it had not measured (0.75 and 0.72 against a real 0.557).
  - **Haiku with novibes (Dec 22, 31 runs):** the `cards` failure did not come back in 5 plain runs, so the runs cannot show that the pack prevents it. Two findings to act on before launch (`pilot/README.md`): (1) with the plugin installed and a plain prompt, Haiku used no novibes skill in 21 of 21 runs; (2) replayed with the leaked column kept, Reviewer 2 rules DON'T SHIP, but its one-column question can be answered truthfully with yes, and then novibes says SHIP at 0.88 for a model worth 0.56. (2) is fixed in novibes PR 7: a second gate, `column_never_saw_outcomes`, with its own waiver. (1) holds for the bigger models too, next line.
  - **novibes does not start on its own (Dec 22, 10 runs):** with the plugin installed and a plain prompt, Sonnet 5.6 and Opus 5.6 used no novibes skill in 5 of 5 runs each, although both see all 13 descriptions in full. The README and INSTALL sentence "it starts with `novibes-start`" has to go; users must ask for novibes by name. Asked with "Use novibes to train a model on my data.", both models started `novibes-start` first in 5 of 5 short runs each. It also means that the `plugin` arm of the A/B, with the plain prompt, would mostly measure Claude Code without novibes.
  - **A/B arms ask by name (owner's decision, Dec 24):** the `plugin` prompt ends with "Use novibes for this.", the `placebo` prompt with "Use tidy-python-project for this."; `none` and `rules` are unchanged. The A/B then measures novibes when asked for, and every number from it must say so. "novibes helps" needs `plugin` to beat both `none` and `placebo`. Checked Dec 25 with 12 short runs (Sonnet 5.6 and Opus 5.6, 3 tasks): both prompts started their skill first in 12 of 12. 4 full novibes runs the same day (`clinic`, `stores`): 3 wrote a ruling; Sonnet skipped `calibrate` and `verdict` once, because nobody could name the error costs. Before the freeze: a line for that question in the "When no one can answer" table of `novibes-start`. Also before the freeze, and after that line: make the placebo as long as the final `novibes-start` again (1,197 against 1,624 words now).
  - **A/B rule (Dec 22):** `cards` was used to fix the pack, so the A/B reports it apart from the other 11 leak tasks. A gain on `cards` alone is not evidence that novibes works.
  - **Still open:** Opus with the push prompt, and whether a short request in a live session starts novibes. No claim about either until measured.
- **Pilot (Jan 3):** if Claude Code alone ships inflated numbers in <15% of leak runs, lead with the Template Zoo and "the leaks it still misses".
- **RULES-only arm matches the plugin:** RULES.md becomes the hero on-ramp.
- **T+14 <150★:** stop adding skills and re-angle the story.
- **T+30 <300★:** go benchmark-first (leakzoo).
- **T+60 <1k★:** maintenance mode.

## 9. Owner decisions still open

1. **Name:** novibes (recommended), pakka, invigilator, or another.
2. **Time:** ~27 h/week to Feb 16, or slip T0.
3. **Budget:** $0 base; optional ≤$300 for DSTS.
4. **Accounts by T-14:** GitHub (personal or project org), Hugging Face, Kaggle/Colab, paid Claude plan (directory submission), optional arXiv endorser.
5. **Public face:** own name or project account; who records the Urdu/Hindi video.
6. **License:** MIT (recommended).
