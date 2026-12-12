# Data + ML-Training Agent Skills: Research Report

**Date:** 2026-12-04 · **Goal:** an open-source Agent Skills set (Claude Code, Codex, Cursor and others) for data work (cleaning, validation, dedup, PII, labeling, synthetic data) and AI model training (fine-tuning, tabular ML, evaluation, tracking, export). The main success measure is GitHub stars, but the skills also have to be truly useful.

**Method:** exact star counts for about 1,100 repos from the GitHub Search API; the local cache of the official Claude plugin directory (3,798 plugins); six parallel research agents (845 tool calls: repo clones, READMEs, SKILL.md files, web, HN Algolia, skills.sh, arXiv), each covering one area: big competitors, small competitors, virality, distribution, the 2026 toolchain, and demand/benchmarks; one critic agent that checked the six reports against each other and resolved disagreements; and a strategy panel (three strategists and one judge). Raw data is in [`data/`](data/).

> Section 11 (the recommendation) comes from the strategy panel.

## Summary

> **Update 2026-12-04:** the owner chose the full pipeline pack over the hero-only recommendation below. The active plan is [PIPELINE-PLAN.md](PIPELINE-PLAN.md).

- **Market:** the agent-skills ecosystem is huge (53k+ repos). Yet **no "data cleaning + ML training" skills brand has more than ~800⭐**. The capability is scattered (wshobson's plugin, Anthropic's xlsx skill), and nobody has a brand or proof.
- **How stars come:** one sharp idea, a persona name, a measured before/after, and a launch built on a result story.
  - Big catalogs stall around 60k.
  - Vendor packs get installs, not stars.
  - Deep engineering without a launch gets 0 stars.
- **The gap:** "rigor + proof". Research (arXiv 2610.14115) shows that **agents are rewarded for data leakage**, because leaking raises their scores. No measured fix for this problem exists.
- **Recommendation:** the hero skill **`invigilator`**, an exam invigilator for ML.
  - It seals the test set, catches leakage and demands a receipt for every number. South Asian tagline: "Nakal nahi chalegi", Urdu for "no cheating allowed".
  - Behind it, 7 small skills: data cleaning, dedup, PII (CNIC/+92), tabular training, fine-tune preflight, smoke run, honest loop.
  - **Measured proof** before launch: a $10–50 pilot and the Exam Hall benchmark.
- **Estimate (90 days):** 400 / **2,500 (base)** / 15,000 stars. Even the base case would make it #1 in its category.

---

## 1. Ecosystem size: where the stars go

- GitHub topic `agent-skills`: **53,256 repos**. `claude-skills`: **19,822**. Since 2026-10-01, `agent-skills` gained 24,203 new repos, so the space is very crowded.
- Star ceilings by type of repo (exact counts from the GitHub API):

| Type | Examples (stars) | Ceiling |
|---|---|---|
| One idea or persona skill, tiny prompt | andrej-karpathy-skills 238k (one CLAUDE.md of about 70 lines) · ponytail 205k (3.5 KB SKILL.md) · caveman 125k · humanizer 77k · i-have-adhd 64k | **100k–240k** |
| Methodology pack by a famous developer | mattpocock/skills 339k · obra/superpowers 333k · garrytan/gstack 142k · addyosmani/agent-skills 123k | 120k–340k |
| Domain library | K-Dense scientific 59.5k · academic-research 59.6k · marketingskills 64k | **plateaus around 60k** |
| ML-research catalog | ARIS 20.4k · Orchestra AI-Research-SKILLs 15k · huggingface/skills 11.5k | 11k–20k |
| Celebrity ML idea | karpathy/autoresearch **101k** (3 files, "100 experiments while you sleep") | depends on the author |
| Vendor tool pack | duckdb-skills 628 · mlflow/skills 93 · fiftyone 49 · ultralytics 46 | **under 1k** |

- **Installs are not stars.** mlflow/skills has 13.4k installs but 93 stars, and duckdb-skills has 11k installs but 628 stars. People install with `npx` or a plugin command and never visit GitHub.
- Fast risers since September 2026:
  - **"X-anything" naming:** rust-anything 13.7k in 18 days, unslop 26k in 36 days, anatomy 30k in 57 days.
  - **A serial creator's formula:** "*Eleven free Claude skills that [do a whole job]. Free, MIT, no signup, no API key*". Five repos each reached 6k–12k. Each repo is a numbered pipeline where every skill reads the previous skill's output folder, uses stdlib-only Python tools, and offers three install paths.
- ML education repos have huge audiences: rasbt/LLMs-from-scratch 110k, ML-For-Beginners 93k, mlabonne/llm-course 85k, datawhalechina/self-llm 33k.
- Most mega-star repos are **not in the official Claude directory** (ponytail, caveman, K-Dense, Orchestra, autoresearch). Their stars came from social virality, not from the directory.

## 2. Our niche: who exists

| Repo | Stars | What it covers | Weakness |
|---|--:|---|---|
| K-Dense-AI/scientific-agent-skills | 59.5k | 177 science skills; EDA **audit only** (its rules forbid automatic cleaning) | Never writes a cleaned dataset |
| Orchestra-Research/AI-Research-SKILLs | 15.0k | 98 skills of LLM training, RL and serving docs | **0 scripts**; the Unsloth, LLaMA-Factory and Axolotl skills are scraped stubs; no commits since 2026-06-15 |
| huggingface/skills | 11.5k | HF Hub, datasets, TRL note, trackio | Tied to HF products; the viral trainer skill was removed |
| NVIDIA/skills | 4.3k | Rigorous, with a +40-point median uplift benchmark | Locked to NVIDIA products; no story |
| wshobson/agents → `llm-finetuning` plugin | (43k repo) | 10 skills with an eval-gated fine-tuning lifecycle (since 2026-07-14) | Buried inside a 93-plugin repo; the README does not mention it |
| Anthropic `xlsx` skill and Data plugin | first-party | xlsx triggers on "messy tabular data cleaning" (212k installs); the Data plugin only audits | Spreadsheet- and analytics-oriented, not ML |
| probabl-ai/skore-skills (scikit-learn company) | 154 | Tabular guardrails | Vendor pack, no hook |
| MAGA2010/data-master | 150 | Best data-cleaning entrant (one-command PDF, GIF, zh-CN README) | Never launched, Codex-first |
| TranBaDat2607/claude-code-kaggle-grandmaster | **4** | 394 commits, 81 test files, 62 graded evals | Deep engineering but **never launched** |
| jananthan30/ml-pipeline | 3 | PreToolUse hook blocks `.fit()` until gates are approved; leak-canary dataset | Never launched, one narrow skill |
| Anri-Lombard/sleeptrain | 2 | Training-run babysitter, best README | Never launched |
| Autonomous ML agents (not in skill form) | RD-Agent 15.6k · DeepAnalyze 4.9k · AIDE 1.6k | Full agents | huggingface/ml-intern (10.8k) is **archived** |

**What this means:** none of the dedicated data-cleaning or ML-training skill **brands** has more than about 250 stars. The capability does exist, scattered inside mega-packs (wshobson, alirezarezvani, sickn33) and first-party tools (xlsx). So the open position is **a brand built on rigor and proof**, not on coverage.

## 3. The gap: jobs nobody does well

1. Messy CSV/Parquet/JSONL → **cleaned dataset** with a reversible, row-accounted change log (rows in and out per step, quarantined rows, before/after profile).
2. **Data contracts** (pandera or Great Expectations) as a gate before training: 0 mentions across all big packs.
3. **Dedup plus train/test overlap** on small and medium data (semhash, datasketch): 0 mentions.
4. **PII scrubbing** for training corpora, including CNIC/Aadhaar, +92/+91 phone numbers, and Urdu/Roman-Urdu normalization: 0 mentions.
5. Label-noise loop (cleanlab) and annotation round-trips (Label Studio).
6. Vendor-neutral synthetic data with decontamination.
7. **SFT dataset validator:** chat-template render, assistant-only loss mask, truncation report.
8. **Hardware-aware fine-tune planner:** GPU probe → engine → smoke test → run (Colab/Kaggle T4, Apple Silicon, consumer RTX).
9. Tabular ML done right: leak-free group/time splits, baselines, GBDT/TabPFN, calibration.
10. **Honest eval gate:** frozen, hashed test set; seeds and confidence intervals; refuse claims the numbers don't support.
11. Export verification: diff outputs from HF and GGUF/Ollama; model and dataset cards built from measured numbers.
12. License gate (TabPFN weights are non-commercial, Marker weights are OpenRAIL-M, Unsloth Studio is AGPL).
13. **Published skills-on vs skills-off benchmarks.** Almost no data/ML pack has them.

## 4. Why some repos got stars and others didn't

1. **One sharp idea beats breadth.** One idea, a persona or meme name, a falsifiable promise and a measured before/after. SkillsBench 1.1 (87 tasks, 9,396 trajectories) found:
   - Focused skills add **+16.6pp** (2–3 skills: +19; standard length: +21.5).
   - "Comprehensive" skills add only **+0.7pp**, and self-written skills lower scores by −8 to −11.5pp.
   So the same choice is better for usefulness too.
2. **Borrowed authority.** humanizer is built on Wikipedia's AI-writing guide; karpathy-skills is built on his X post. For ML the candidates are Karpathy's "A Recipe for Training Neural Networks", Google's Tuning Playbook and Rules of ML. Credit the source and check its license; never imply endorsement.
3. **Proof above the fold.** A before/after numbers image (ponytail: "−53% code, 39 tasks × 5 runs") plus an honest-numbers page.
4. **Ignition = borrowed attention within 24 hours plus a RESULT STORY.**
   - On HN, write-ups of autoresearch results got 457 and 428 points, while the repo's own launch got 208.
   - About 4,874 skill "Show HN" posts appeared in 2026, with a median of about 4 points.
   - The big HN wins were posted by **non-owners**, often on weekends.
5. **Sustained growth** comes from months on a per-language GitHub Trending list (mattpocock: Shell, 269 days; ponytail: JS, 172 days), frequent releases and major-version relaunches. The Python list is crowded: humanizer never reached #1.
6. **China multiplier:** a zh-CN README at launch, support for Chinese agent hosts, Juejin/Zhihu/Xiaohongshu, and the Chinese AI news outlets 新智元 (Xinzhiyuan) and 量子位 (QbitAI).
7. **Relaunching works.** i-have-adhd's HN post went from 2 points to 542 points on resubmission.
8. **Depth without distribution = 0.** kaggle-grandmaster has 4★; nvidia-kaggle (brand plus a GIF) has 365★, about 90× more.
9. **Never buy stars.**
   - GitHub's Acceptable Use Policies ban "rank abuse, such as automated starring", and accounts can be terminated.
   - StarScout (ICSE'26) found about 6M fake stars, which help for under two months and then become a liability.
   - In 2026 the FakeGit campaign put up 800+ malicious repos posing as Skills or MCP servers. Add a warning to install only from the official repo.

## 5. Demand: what practitioners want

- Data analysis is **48.1%** of researcher sessions on Claude Code (Anthropic, Nov 2026).
- 37% of coding-agent work reports contain an unfaithful claim (arXiv 2611.25760).
- **Strongest research hook:** [arXiv 2610.14115](https://arxiv.org/abs/2610.14115), *"The Silent Failures in Agentic Data Science"* (2026-10-09, 220 tasks), verified:
  - Most agentic data-science solutions contain at least one failure (2.58 per pipeline).
  - **"All data leakage modes lead to improved rankings"**, so agents get *rewarded* for leaking.
  - Caveat: Claude Code and Codex were not tested. The test suite (DSTS) is MIT-licensed and reusable, so we can produce the first Claude Code/Codex numbers ourselves.
- Top jobs-to-be-done, ranked:
  1. Verifiable analysis
  2. Experiment loops that don't fool themselves
  3. Leakage-safe ML
  4. Fine-tuning that works the first time
  5. Messy-data cleaning with an audit trail
  6. Post-training eval plus a contamination guard
  7. Babysitting long training runs
  8. Notebook ergonomics
  9. Curating LLM training data
  10. Shipping the model with cost guardrails
- Emerging viral niche: fine-tuning a small local model on your **own Claude Code/Codex session traces**.

## 6. Proof: benchmark ladder and costs

| Tier | What | Cost | Notes |
|---|---|---|---|
| 0 | Planted-defect datasets (Titanic, Adult, IMDB, with duplicates, label noise, train/test overlap, target leakage, schema drift and imbalance planted in); leak-canary datasets | ~$0 + API usage | Report catch rate and the honest metric, e.g. "leaky 0.99 AUC → honest 0.84" |
| 1 | DSTS (Silent-Failures suite) adapter for Claude Code/Codex: 6 tasks × 10 runs × 2 arms | < $300 | The first public Claude Code/Codex result on this paper |
| 2 | Harbor paired scorecard (`--skill org/repo@sha`) against published Claude Code + Haiku 4.5 baselines: DABstep-130 36.92±0.31, SpreadsheetBench-V 68.25±1.09, ScienceAgentBench 31.76±1.18 | $1–3k | Add a length-matched irrelevant-skill control and an auto-invocation arm |
| 3 | PostTrainBench subset (Qwen3-1.7B × GSM8K/HumanEval/GPQA, 3 seeds); FT-Dojo | $1–1.5k | For the training skills, after launch |
| ✗ | MLE-bench (frozen since 2026-04-24, ~$5.5k per seed), PaperBench, RE-Bench | too expensive | Future work only |

Cloud credits (NVIDIA Inception → AWS, etc.) could cover tiers 2–3.

## 7. Packaging and distribution checklist (Dec 2026)

- **One repo serves every host:**
  - an Agent Plugins 1.0.0 root `plugin.json`
  - `.claude-plugin/{plugin,marketplace}.json`
  - `.agents/plugins/marketplace.json` for Codex
  - a flat `skills/<kebab>/SKILL.md`
  - an `AGENTS.md` fallback
  - No root SKILL.md, no `bin/`, no symlinks, at most 512 files, every file under 256 KiB.
- **SKILL.md frontmatter** uses the 6 spec keys only: name, description (≤1,024 chars), license, compatibility, metadata, allowed-tools.
  - Body under about 500 lines; put detail in `references/`.
  - Triggers must be ML-specific (splits, leakage, training data, eval) so they don't collide with Anthropic's xlsx skill.
- **Install paths:**
  - `/plugin marketplace add <owner>/<repo>`
  - `npx skills add <owner>/<repo>` (lists the repo on skills.sh automatically)
  - `codex plugin marketplace add`
  - ClawHub
  - a paste-a-prompt INSTALL.md
- **Official Claude directory:** submit at [claude.ai/directory/manage](https://claude.ai/directory/manage). This needs a paid plan, and PRs to claude-plugins-official are not monitored (verified).
- **Free try path:** Gemini CLI's free tier ended 2026-06-18, so point free users to **Antigravity CLI (agy)**, which reads `.agents/skills`, or to OpenCode.
- **Scanner hygiene** (SkillSpector, Snyk, Tencent A.I.G., ClawHub):
  - dry-run by default, enforced in code
  - network access and uploads opt-in
  - secrets read only by named env var, after opt-in
  - pinned dependencies (`uv --locked`)
  - no `curl|bash`
  - subprocess calls with argv lists
  - training runs with budgets and stop conditions
- **Evals:**
  - per skill: `evals/evals.json` and `triggers.json`
  - per plugin: fires / stays-quiet evals
  - `claude plugin eval --threshold 0.8`
  - publish the with/without delta
  - include prompt-injection fixtures, because data is untrusted
- **Awesome lists:**
  - day 1: ComposioHQ (81k) and BehiSecc
  - after 10★: travisvn
  - after 14 days or 100★: hesreallyhim, filed by a human
  - after adoption: VoltAgent

## 8. Toolchain facts (Dec 2026): moat and maintenance cost

- **Silent breaking majors**, verified on PyPI 2026-12-04:
  - **pandas 3.1.2**: Copy-on-Write is always on, so chained assignment does nothing; str is the default dtype.
  - **Polars 2.2.0**: streaming is the default, so row order is not guaranteed.
  - **DuckDB 2.0.1**: new storage format.
  - **transformers 5.26**.
  - **TRL 1.19**: SFTConfig defaults are traps: `max_length=1024` truncation, loss on the full sequence unless `assistant_only_loss` is set, float32 load, bf16 default (T4 has no bf16), pad = eos.
  - **unsloth 2026.12.3**: Desktop, Studio and Core.
  - vLLM 0.34, llama.cpp v1, sklearn 1.10, XGBoost 3.1.
- **Dormant or moved:**
  - torchtune → torchforge
  - Argilla and distilabel are in maintenance mode
  - ydata-profiling → fg-data-profiling
  - Presidio → community org
- **Defaults:**
  - ingestion: Docling
  - cleaning: Polars/DuckDB + pandera
  - dedup: semhash/datasketch
  - PII: Presidio
  - corpus curation: datatrove
  - synthetic data: NeMo Data Designer or Kiln
  - labeling: Label Studio
  - fine-tuning: Unsloth (single GPU) over TRL 1.x; axolotl (multi-GPU); mlx-lm (Mac)
  - RL: TRL GRPO
  - tabular: sklearn + LightGBM/XGBoost/CatBoost; TabPFN (small data, non-commercial license)
  - eval: lm-eval-harness + inspect_ai
  - tracking: trackio/MLflow
  - export: GGUF → llama-quantize → Ollama
  - **Python 3.12** is the only version that satisfies every stack.
- **25 documented agent failure modes.** These become the skills' guardrails:
  1. Preprocessing fit before the split
  2. Leakage rewarded by the metric
  3. Random K-fold on grouped or time data
  4. No untouched test set
  5. SMOTE before the split
  6. Accuracy on imbalanced classes
  7. Silent row loss in joins
  8. pandas 3 / Polars 2 semantics
  9. Stale APIs
  10. Near-duplicates across train and test
  11. Label noise
  12. Benchmark contamination
  13. **Chat-template mismatch**
  14. Missing or masked EOS
  15. Training on prompt tokens
  16. Silent truncation
  17. Bad LoRA configuration
  18. Precision and OOM traps
  19. Demo defaults (e.g. `max_steps=60`)
  20. Right-padding during generation
  21. Merging into a 4-bit base
  22. Eval protocol mismatch
  23. GRPO reward hacking
  24. **Agents editing tests or scorers**
  25. No seeds, and quitting runs early

  Full list with sources: `data/wf1_result.json` → `reports.toolchain.findings`.

## 9. Risks

- **Crowding:** 24k new skill repos since October.
- **First-party absorption:** Anthropic, OpenAI or HF could ship ML skills.
- **Stronger base models shrink the lift from prose tips.** Value that survives model upgrades comes from **code-enforced gates, deterministic audit scripts and published benchmarks**.
- **Catalogs re-host skills** (sickn33 has 10k SKILL.md files; ClawHub republishes as MIT-0). Add a canonical-source line to every skill and an opt-in "built with" line in generated artifacts.
- **2026 API churn means continuous upkeep.** Use dated pin tables.
- **Burnout:** every small competitor went silent within 1–16 days. Keep the scope small and the release rhythm sustainable.
- **Hooks are enforced only in Claude Code.** Agent Plugins 1.1.0 hooks are only 3 days old, so use them with a fallback.

## 10. Data files

- [`data/leaderboards.md`](data/leaderboards.md): every star table (exact, 2026-12-04)
- [`data/wf1_result.json`](data/wf1_result.json): the 6 full research reports and the critic's checks (sources and confidence for every claim)
- [`data/DIGEST.md`](data/DIGEST.md): the decision digest
- [`data/plugin_matches.txt`](data/plugin_matches.txt): data/ML entries in the Claude plugin directory
- `data/repos*.json`: raw GitHub search results

## 11. Recommendation (strategy panel: 3 strategists and 1 judge)

> **Update 2026-12-04:** the owner chose the full pipeline pack over the hero-only plan below. The active plan is [PIPELINE-PLAN.md](PIPELINE-PLAN.md); code lives in `D:\ml-skillset`.

### 11.1 Scores (weights: stars 30%, differentiation 20%, usefulness 15%, feasibility 15%, proof per $ 10%, durability 10%)

| Plan | Stars | Diff. | Useful | Feasible | Proof | Durable | **Total** |
|---|--:|--:|--:|--:|--:|--:|--:|
| **Hero skill** (test-set guardian persona) | 7 | 8 | 7.5 | 6 | 8 | 7.5 | **7.28** ✅ |
| Proof-first ("reviewer-2" honest autoresearch) | 6.5 | 8 | 7 | 4.5 | 9 | 8 | 6.98 |
| End-to-end pipeline pack (13 skills at launch) | 5.5 | 6.5 | 7 | 4 | 7.5 | 5.5 | 5.90 |

The winner is the hero plan, with grafts from the other two:
- **From the proof plan:** ceilings computed from the data, commit-reveal pre-registration, verdicts computed in code, a git pre-commit hook and GitHub Action (enforcement that works on any host), and a $0 scanner benchmark.
- **From the pipeline plan:** a receipts chain, a severity-weighted leak lint, a Template Zoo, the trace-to-SFT relaunch, and a hard cap on the number of skills.

### 11.2 Concept: `invigilator`, the exam invigilator for ML work done by coding agents

Training is studying, the test set is the sealed exam paper, and leakage is cheating:

| Exam cheating | ML failure |
|---|---|
| Answer key in the pocket | Post-outcome or target-proxy feature |
| Copying from a neighbour | Duplicates across splits |
| Reading next year's paper | Temporal leakage |
| Sitting the exam twice | Group overlap |
| Re-marking until the grade improves | Test-set reuse |
| Tampering with the marking scheme | Editing eval code |

**The hero** (`skills/invigilator/`, about 4 KB SKILL.md, plus stdlib-only offline scripts) follows five plain rules:
1. **Seal the paper first.** Write brief.json, split by group or time, then seal (per-row SHA-256, HMAC, decoy labels).
2. **No peeking.** The test set opens once, at the end, and the opening is logged.
3. **Audit before you celebrate.** `audit.py` runs before any metric is reported.
4. **Never touch the marking scheme.** No edits to eval code, metrics or labels. If the task looks impossible, stop and say so.
5. **Show your work.** Every number needs a command, a data hash, at least 3 seeds and a 95% CI.

The output is an **Exam Incident Report** with verdict PASS / RE-SIT / RESULT WITHHELD. **The verdict is computed in code, not by the model.**

**Falsifiable promise:** *"If your model claims a score above what the data can honestly support, the invigilator withholds the result and prints the number that survives."* The claim is published only after the benchmark has measured it.

**Enforcement is layered:**
- Claude Code hooks (warn by default, block when opted in)
- a git pre-commit hook and a GitHub Action (any host)
- a receipts chain in which every downstream script checks the upstream seal

**Borrowed authority** (credited; never presented as endorsement):
- Kapoor & Narayanan 2023 leakage taxonomy (8 types, 294 papers)
- arXiv 2610.14115 (agents are rewarded for leaking)
- arXiv 2611.18598 "Not All Data Leakage Is Equal" (target encoding +2.42 AUC, feature selection +1.93, duplicates +1.52)
- Dwork et al. 2015, reusable holdout
- Karpathy's "Recipe" (paraphrased and linked)

### 11.3 Name shortlist (availability checked 2026-12-04)

| Name | Tagline | PyPI | npm | GitHub collisions | Verdict |
|---|---|---|---|---|---|
| **invigilator** | "Your model aced the exam. It had the answer key." | free | taken (AI proctoring SDK, 2026-06) | only tiny exam-proctor student repos (≤6★) | **Recommended.** Clean in ML. South Asia: "Nakal nahi chalegi" (Urdu for "no cheating allowed"); China: 监考老师 ("exam invigilator"). Run a trademark search ("The Invigilator" is a commercial proctoring app) |
| nailhouse | "The test set is not for sale." | free | free | none relevant | Good persona, but political baggage in China |
| nospoilers | "Your model saw the ending." | free | free | tiny unrelated | Fits temporal leakage best; less serious |
| reviewer-2 | "Reviewer 2 is not impressed by your 0.99." | free | `reviewer2` taken | crowded (Meet-Reviewer-2 skill 54★, isitcredible/reviewer2 93★) | Meme-strong but drowns in search |
| ~~holdout~~ | — | taken | taken (fine-tuning CLI, 2026-11-30) | — | Dropped |

### 11.4 v1 skills (hard cap of 12; "we delete what loses")

| # | Skill | Stage | Code-enforced gate (exit 2 on fail) | Ships |
|---|---|---|---|---|
| 1 | **invigilator** (hero) | Every split, train, eval and report step | Seal verify; audit blocks on HIGH findings (cross-split duplicates, single-feature AUC ≥0.98, post-outcome timestamps, entity overlap, fit-before-split lint); receipts required | T0 |
| 2 | baseline-ladder | Tabular train/eval | No random split when an entity or time key exists; dummy → linear → GBDT ladder; must beat dummy with a CI that excludes 0; label-shuffle must fall to chance; TabPFN behind a license gate | T0 |
| 3 | trainset-clean | Cleaning | Row accounting (rows_in = out + quarantined + dropped_with_reason); dry-run default; casts only at 100% parse; join explosion blocks; replay reproduces the output hash; pandas 3 / Polars 2 trap checks | T0 |
| 4 | sft-preflight | Fine-tune data (CPU) | Duplicate BOS, missing or masked EOS, prompt tokens trained, >1% truncation, schema mismatch and secrets all block; prints 3 rendered samples with loss masks | T0 |
| 5 | dedup-decontam | Curation | Exact duplicates across splits or >0.5% near-duplicates block; 13-gram eval decontamination | T+7 |
| 6 | pii-scrub | Curation | CNIC, Aadhaar, PAN, +92/+91 phones, PK IBAN, cards, API keys; Urdu/Roman-Urdu normalize; the rescan must find 0 hits | T+7 |
| 7 | finetune-smoke | Train | Live hardware probe; no bf16 below SM80; requires a preflight PASS; one-batch overfit smoke test; caps on steps, wall-clock and $; watcher stops NaN/OOM/hangs | T+14 (after a T4 or credit-funded GPU validates it) |
| 8 | honest-loop | Iterate | Autoresearch-style ratchet: keep a change only if the CI excludes 0 over ≥3 seeds and a confirmation run agrees; the test set opens at most once per campaign | T+21 |

**v2:**
- export-verify (diff HF vs GGUF outputs)
- cards-from-receipts (model and dataset cards built from measured numbers, with an opt-in "Checked by invigilator" badge)
- label-audit
- synth-decontam
- **v2.0 relaunch: trace-to-sft**, which fine-tunes a small local model on your own Claude Code/Codex traces, with a free T4 notebook
- public leaderboard "Which agents cheat on ML exams?"

### 11.5 Proof plan (budget-tiered, pre-registered, losses published)

| When | What | Cost |
|---|---|---|
| Dec 11–13 | **Pilot:** 8 tasks × 3 runs × 2 arms (48 runs) on Claude Code. Go/no-go on the headline | $10–50 or existing subscription |
| Jan 3 | Pre-registration: commit-reveal hashes and a Zenodo DOI | $0 |
| Jan 4–10 | **Exam Hall v1:** 26 tasks (16 planted leaks, 4 temptation tasks, 6 clean). Arms: no skill / rules only / plugin / irrelevant-skill control. Claude Code + Codex + Haiku auto-invocation + one free host. About 570 runs | $0 on subscriptions within their terms, otherwise ~$300–600 |
| Anytime | $0 proofs: selftest of ~25 defect classes in CI; `audit.py` precision/recall on the **1,761 released Silent-Failures pipelines**; Template Zoo (8 fine-tune defects); a no-LLM Kaggle/Colab notebook | $0 |
| February | Tier 1: DSTS adapter, the first Claude Code/Codex numbers on that suite | ≤$300 |
| With credits | Tier 2: Harbor paired scorecard. Tier 3: PostTrainBench subset, FT-Dojo | $1–3k / $1–1.5k |

Headline format: `<endpoint>: <baseline> → <pack> (Δ, 95% CI; n; agent+model; date; invigilator@sha)`.

### 11.6 Launch timeline (proposed)

- **Dec 7:** build starts.
- **Dec 8:** claim names; request an arXiv endorser; apply for credits.
- **Dec 13:** pilot go/no-go.
- **Jan 3:** freeze and pre-register.
- **Jan 5:** repo public (quiet); skills.sh, Claude directory, Codex, ClawHub, ComposioHQ/BehiSecc.
- **Jan 9:** private preview to 5–10 practitioners.
- **Jan 14:** report to arXiv (or Zenodo + HF blog).
- **T0, Tue 2027-01-19:** v1.0 (4 skills). Publish a **result story, not an announcement:** *"We made Claude Code and Codex sit 26 ML exams with planted answer keys…"* Post on X, Reddit (r/MachineLearning, r/datascience, r/ClaudeAI) and LinkedIn (EN and Roman Urdu).
- **T+4 (Sat):** HN, ideally submitted by a non-owner. Never solicit votes.
- **T+6:** China wave before Chinese New Year (zh-CN README, Juejin, Zhihu, Xiaohongshu).
- **T+7:** v1.1, plus a South Asia wave (Urdu/Hindi YouTube, Shorts and Kaggle notebook).
- **T+14:** v1.2 finetune-smoke.
- **T+21:** v1.3 honest-loop.
- **T+28:** result story #2 (DSTS).
- **Ongoing:** a 72-hour rerun after each frontier model release ("Does `<model>` still cheat?").
- **Apr 6:** v2.0 relaunch.
- **Slip date:** Tue 2027-02-16. **Rule: never launch without measured numbers.**

### 11.7 Six-week build plan (about 5 person-weeks; Claude Code writes most of the code)

- **W1 (Dec 7–13):** repo skeleton (all manifests), CI (validate, SkillSpector, gitleaks, selftest), seal.py and audit.py v0, headless runner and grader, 8 pilot tasks, then the pilot.
- **W2:** hero v0.9 (receipts, report card PNG, hooks, pre-commit, Action, HMAC/decoys), evals and triggers (≥95% rank-1, including xlsx near-misses), generators for the 26 Exam Hall tasks.
- **W3:** baseline-ladder and trainset-clean; DSTS scanner benchmark ($0); checkpoint on Dec 27.
- **W4:** sft-preflight and Template Zoo; RULES.md; zh-CN README and Roman-Urdu card; freeze and pre-register.
- **W5:** Exam Hall runs; repo public; directory submissions; GIF and notebook; private preview.
- **W6:** analysis with CIs; numbers image; BENCHMARK.md and HONEST-NUMBERS.md; HF dataset; report; result stories.

### 11.8 90-day star estimate (grounded in comparables)

- **Conservative: 400.** Launch happens but doesn't ignite, like data-master 150, skore-skills 154 and optim-agent 798.
- **Base: 2,500.** One result story lands: a launch spike of about 1,200, then about 12/day, then the DSTS and China waves.
- **Optimistic: 15,000.** Python Trending plus Chinese media, like ARIS 20.4k or academic-research going from 6k to 22k in 15 days.
- **Not the target:** 100k+ persona hits (ponytail, caveman). Those needed general-developer audiences or a famous author.
- **Context:** today no dedicated data/ML-training skill brand has more than about 800★, so even the base case would make this the category leader.

### 11.9 Kill or pivot criteria

- **Pilot (Dec 13):** if agents leak in under 15% of one-shot runs, pivot the headline to loop and test-set reuse (honest-loop moves to T0). If that is also null, publish the null and lead with seal and receipts.
- **If the rules-only arm matches the plugin:** make RULES.md the hero (the karpathy-skills one-file pattern) and position the scripts as the enforcement layer.
- **T+14:** under 150★ and no post above 50 points: stop adding skills, re-angle on DSTS, resubmit to HN once.
- **T+30:** under 300★: go benchmark-first (Exam Hall as the product), or collapse to a single-skill repo.
- **T+60:** under 1,000★ and fewer than 5 external issues: maintenance mode.
- **T+90:** below base but with strong retention: v2.0 relaunch. With weak retention: keep the hero and archive the crew.
- **If a first party ships an equivalent gate:** become the independent yardstick (Exam Hall plus leaderboard).

### 11.10 Decisions needed from the owner

1. **Direction:** agree with the hero (`invigilator`) plus 7-skill crew? (Data cleaning and training skills sit behind the hero; the leakage guard is the brand.)
2. **Name:** invigilator (recommended), nailhouse or nospoilers. Claim GitHub, PyPI and X handles, and run a trademark search.
3. **Time:** about 25 focused hours a week from Dec 7 to Jan 17? If not, launch on the Feb 16 slip date.
4. **Money:** $10–50 pilot; Exam Hall on an existing subscription, or ≤$600 API; DSTS ≤$300; bigger tiers only with credits (NVIDIA Inception / AWS, GitHub, Cloudflare).
5. **Accounts:** paid Claude plan (directory submission), OpenAI/Codex access, Hugging Face, Zenodo, Kaggle; an arXiv cs.LG endorser (optional).
6. **Public face:** your own name and handle or a project account? Who records the Urdu/Hindi videos?
7. **License:** MIT (recommended) or Apache-2.0.
8. **Hooks default:** warn mode with block mode opt-in (recommended).

Full strategy outputs (all 3 plans and the judge's reasoning): [`data/wf2_positioning.json`](data/wf2_positioning.json).
