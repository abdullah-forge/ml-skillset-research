# Skill ideas outside data/ML: research report (2026-12-05)

The question: which other agent-skill pack could we build, in a domain **totally different** from the data/ML pack, with the goal of GitHub stars?

Method:
- Five independent research lenses ran on 2026-12-05:
  1. market map
  2. the one-sharp-idea formula
  3. developer pain
  4. creators and small businesses
  5. regional markets and builder niches
- They used local star data (snapshot 2026-12-04, about 1,600 repos), the GitHub search API, Hacker News and the web.
- They produced 37 ideas. A judge merged these into 26 candidates and ranked them.
- Three adversarial verifiers then tried to refute the top 3.

## Bottom line

1. **All three top ideas died under verification.** Each "open gap" was already filled by 5–30 small clones built in the last few months, and none of those clones earned stars:
   - The test-cheating guard has more than 20 clones, all under 30 stars.
   - Caption-style libraries all sit under about 250 stars.
   - The anti-sycophancy skill has more than 30 attempts, all under 50 stars. One of them even uses the same name.
2. **Ideas are not scarce. Attention is.**
   - 24,203 agent-skills repos were created between 2026-10-01 and 2026-12-04, and most have about 0 stars.
   - Searches sorted by stars hide this long tail, so an idea looks open until someone digs.
   - A good idea from an account with no audience usually lands at 0–50 stars.
3. **Recommendation:**
   - **Before Feb 16, 2027:** do not start a second pack. Put the time into the data/ML pack.
   - **Optional addition to the data/ML pack:** a cheap "referee lock" hook, which the evidence supports.
   - **After the launch:** two candidates come from the owner's real work. Each needs a one-hour clone check before any building.

## 1. What the market looks like (December 2026)

### Where stars go

| Domain (skill repos, excluding data/ML) | Total stars | Share from repos created Sep–Dec 2026 | Note |
|---|--:|--:|---|
| Coding-agent behavior / persona | 1,206,994 | 1% | Saturated: 30 repos. Top: ECC 316,367; median 4,831 |
| Engineering workflow | 1,126,195 | 3% | Saturated: 51 repos. Top: mattpocock/skills 339,174 |
| Video / creator | 439,058 | 25% | Hottest young domain: 41 young repos, 2,344 stars/day combined, but a young-repo median of only about 770 |
| Visual / illustration / 3D | — | 25% | 28 young repos, 2,262 stars/day (anatomy 30,399) |
| UI / design taste | — | 11% | 39 young repos, 2,261 stars/day (unslop 26,054) |

The "—" cells were not reported by the lens.

Source: local repos.json + repos_recent.json, classified by lens 1. These are survivors visible to star-sorted search, not base rates.

### Patterns that matter

- **The one-sharp-idea formula still describes the mega-repos.** It has five parts:
  - one tiny skill (ponytail 3.5 KB, caveman 4.7 KB)
  - a meme or persona name
  - one falsifiable number above the fold, with losses admitted
  - one-line installs for 20–30+ hosts, plus a zh-CN README
  - borrowed attention within 24 hours
- **Who sparked the big wins.** The big Hacker News wins were mostly submitted by people other than the owner. Months on a per-language Trending list kept them growing.
- **Copied wrappers wear out.**
  - The "-anything" name meme is cooling for latecomers: craft-anything 48,890 and rust-anything 14,219, but shrink-anything 507 and safe-anything 1,013.
  - The serial "Eleven free Claude skills that run X" wrapper is fading: the first repos got 6k–12k, the later ones 131–2,328.
- **Regional and language packs stay small, except Chinese ones.**
  - Arabic packs top out at 138, Persian at 155, Thai at 68.
  - Chinese packs are huge: nuwa-skill 39,733, Humanizer-zh 24,367.
  - No skill repo in the set is written in Urdu, Hindi or Arabic script.
  - Lesson: present regional depth as a global product with translated READMEs, not as a "regional pack".
- **Audiences that do not live on GitHub stay tiny even with zero competition.** Best repos found: teachers 24, fitness 19, language learning 62, general personal finance 146.
- **The developer pains with the biggest HN scores in Sep–Dec 2026 were privacy and security**, for example:
  - "Claude Code sends your email address to websites": 1,616 points
  - the secret leaks through `settings.local.json`: 629 points

  Vendors patch these within days, so a repo that only fixes a vendor bug has a short life.
- **The developer audience is now global.** Octoverse 2026 counts 38.3M developers in the US, 32.0M in India and 10.2M in Brazil.
- **Watch out for lure repos.** The creator-tool search results contain repos that look star-farmed ("Pro for Windows" builds created 2026-11-28 with about 330 stars each). Never download them, and discount raw star counts in that niche.

## 2. The judge's shortlist

Weights: stars 0.30, differentiation 0.20, usefulness 0.15, feasibility 0.15, proof 0.10, durability 0.10, fit with the owner's experience 0.05. The maximum score is 10.5.

| # | Idea | What it is | Score | Judge P50 (90 days) | Effort | Skeptic verdict |
|--:|---|---|--:|--:|--:|---|
| 1 | proctor | Stops coding agents from passing tests by editing, skipping or weakening them | 7.10 | 1,200 | 3 wk | **Dies**. P50 revised to 25 |
| 2 | caption-styles | 40–60 caption styles written as code, burned into video on a laptop CPU; copies a look from a screenshot | 7.05 | 1,200 | 1.5 wk | **Dies**. P50 revised to 180 |
| 3 | absolutely-not | Stops the agent from saying "You're absolutely right!" and caving when the user is wrong | 6.70 | 900 | 2 wk | **Dies**. P50 revised to 20 |
| 4 | upload-guard | Pre-upload check of clipped or agent-made videos against YouTube/TikTok/Instagram reuse, AI-label and sponsor rules | 6.55 | 500 | 1 wk | Not checked |
| 5 | clip-ops | Open-source back office for pay-per-view clippers: brief → captioned 9:16 clips → posting plan → payout ledger | 6.50 | 600 | 3 wk | Not checked |
| 6 | dukaan ("shop" in Urdu/Hindi) | WhatsApp/Telegram ordering bot for a small shop or restaurant: menu, cart, kitchen screen, daily report, local Cloud API simulator, policy guard | 6.50 | 500 | 3.5 wk | Not checked |
| 7 | unbroken-script | Urdu, Arabic, Persian and Hindi text never comes out reversed or broken in generated PDFs, images, captions, Office files or receipts | 6.50 | 300 | 1.5 wk | Not checked |
| 8 | spillproof | Stops the agent's own files (allow-lists, transcripts, `.claude/` folders) from leaking secrets into git, npm and Docker | 6.45 | 700 | 2.5 wk | Not checked |

**Caution on ranks 4–8.** No skeptic checked these. The judge found the top 3 open with the same kind of star-sorted search, and all three turned out crowded. Assume each of ranks 4–8 also has hidden clones until a search without a star filter shows otherwise.

## 3. Why the top 3 died

### #1 proctor: test-integrity guard

**Gap: refuted.** Near-exact clones already ship the full design: deterministic rules, a snapshot plus a Stop hook, hooks for several agents, a pre-commit hook, a GitHub Action, and a cheat benchmark.

| Clone | Stars | What it already does |
|---|--:|---|
| DariusHQ/noskip | 3 | 28 rules; flagged 16 of 16 gamed runs and 0 of 24 clean runs |
| AdityaaaTiwari/ANVIL | 5 | Hooks for 22 tools; caught 98 of 98 cheats with 0 false positives |
| hidevinliu/red-green-mode | 11 | Caught 55 of 55 seeded cheats |
| smixs/code-quality | 21 | Blocks deleted, skipped and weakened tests across 12 languages |

Also:
- doneguard 9, agent-roast 11 and more than a dozen others exist.
- Claude Code's own permission deny rules plus its sandbox already cover the "lock test files" half.

**Stars: refuted.** More than 20 launches of "your agent cheats on tests" in 2026 sit under 30 stars, including ones with benchmarks. The only test guard above 2k, tdd-guard at 2,397, dates from July 2025, before the niche filled up.

**Headroom is shrinking.** These sources come from the verifier and were not re-checked here:
- A LessWrong audit (2026-10-12, not peer-reviewed) says the newest frontier models "almost never cheated" on ImpossibleBench.
- In noskip's own benchmark, the agent mostly disclosed the changes it made to the tests.

**Extra problem.** It tells the same "don't touch the referee" story as the data/ML pack's hero, two months apart. The name "proctor" is also already taken.

**Rescue.** Do not ship it as a separate repo. Fold it into the data/ML pack as one host-agnostic **referee lock** that guards test files, eval scripts and graders alike (see section 5).

### #2 caption-styles: caption style gallery

**Gap: refuted.**

| Existing tool | Stars | Overlap |
|---|--:|---|
| 0xpratzyy/subtle (created 2026-11-17) | 174 | Local, Windows-capable agent skill: 35 editable styles, faster-whisper, Urdu Nastaliq and Indic scripts, safe-area and contrast checks, a showcase gallery |
| louisedesadeleer/clipify | 716 | Already offers "paste a reference image to match" |
| kajisho5/ffmpeg-skill | 14,394 | Already does libass burn-in with safe zones and script-aware fonts |
| Vizard Agent (commercial) | — | Copies caption style from a reference video |

**Stars: refuted.** Every caption-style library found sits under about 250 stars, whatever its number of styles:

| Library | Stars | Note |
|---|--:|---|
| subtle | 174 | in 18 days |
| pycaps | 238 | |
| remotion-dev/template-tiktok | 313 | even with the Remotion brand |
| Bunnys | 26 | 77 styles |
| claude-caption-styles | 45 | its author has a 1.3k repo and an Instagram audience |

The anchor hits used for the claim (lemo-opuscar 25k, pixelfx 11k) are generative art with borrowed attention, not captions over talking-head footage.

**Feasibility: weakened.**
- libass alone cannot render the effects that 2026 galleries show off (particles, stickers, text behind the speaker).
- Copying a look from a still screenshot cannot see the animation.

**Rescue.** Build a **reference-clip cloner** instead of a gallery:
- Input: a 3–5 second reference clip.
- Output: one portable `.ass` file that plays in mpv, Aegisub, DaVinci and plain ffmpeg.
- Proof: a public scored benchmark of 30 real caption looks, RTL and Indic included.

This is the "rebuild it from a reference and prove it with a score" shape that worked for rea-video (16,169). It is unverified, and it is no longer a 1.5-week extraction.

### #3 absolutely-not: anti-sycophancy

**Gap: refuted.**
- The same name and pitch already exist: sandeepsirodia/absolutely-not, 1 star, with a measured before/after.
- The pushback benchmark with user-is-right controls already exists in HimanshuJ16/frank (7 stars).
- Transcript phrase counters exist in at least 5 repos, for example glmn-ai/vibereceipt (21).
- superpowers (333k) already bans the phrase in its receiving-code-review skill.

**Stars: refuted.**
- In 16 months, more than 30 dedicated attempts all stayed under 50 stars.
- The best anti-sycophancy skill on skills.sh has 103 installs.
- The meme drew 773 HN points of complaint, but it never turned into stars.

**Durability: weak.** Baseline cave rates on current models are already low.

**Rescue: none worth doing. Drop it.**

## 4. Rejected ideas

One line each, from the judge:

| Idea | Main reason |
|---|---|
| let-it-crash (no silent fallbacks) | Inside a noisy "deslop" wave (desloppify 4,199; deslop-please 1,720) |
| localize-anything | 3–4 week JS-heavy build outside the owner's Python core; the "-anything" meme is cooling |
| extension-store-guard | Audience 5–10x smaller than mobile; no extension background |
| gig-ops (freelance bidding) | Proof needs 4+ weeks of real accounts; marketplace terms limit automation |
| learn-while-it-codes | Weak demand evidence; pulls toward the owner's much larger language product |
| launch-lock (probe your own public database key) | Dual-use liability; security audit is owned by 80k-star repos |
| windows-anything / agents-on-windows | Vendors are absorbing it (native PowerShell tool); low ceiling |
| just-asking, rules-rot, litterbug, real-deps, phone-home | Small stories, vendor fixes, or fading pain |
| ship-anything (VPS deploy) | Server-hardening liability; devops skills need a vendor behind them |
| saboteur (mutation tests) | Heaviest build; per-language mutation tools already cover it |
| reviewable | Overlaps gstack (142k) and alibaba/open-code-review (58k) |
| adulting, teacher-desk, lingo-anything, chat-shop-ops | Audiences that rarely star on GitHub; copyright or finance-data risk |
| pay-local, einvoice-south | Payment or legal liability, API churn, sandboxes gated by registration; top repos ~300 stars |
| flutter-ship, esp32-loop | Outside the owner's experience; slow emulator or hardware needed |

## 5. Recommendation

### Before Feb 16, 2027: no second pack

The judge's conclusion is plain:
- The evidence does not show that a warm-up launch moves a later launch.
- A zero-audience warm-up at a few hundred stars would add maybe 50–150 followers.
- It would also eat the Jan 25–Feb 15 buffer the data/ML pack needs for its README numbers and launch assets.

The judge had allowed one exception: a 5-day caption-styles v0. That exception is cancelled, because caption-styles died in verification.

### Optional addition to the data/ML pack: a "referee lock"

**What it is.** One host-agnostic hook that refuses edits to test files, eval scripts, metric code and graders during a fix, and flags such edits in the pre-commit hook and GitHub Action.

**Why it fits.**
- The plan already ships the pre-commit hook and GitHub Action in milestone M7 (Jan 18–24).
- The plan already states the rule "never touch the referee".
- Adding the hook widens the hero claim from ML evaluation to everyday coding, at little cost.
- Standalone clones exist (noskip, ANVIL), but that only matters for a separate repo, not for a feature inside a larger pack.

**Optional launch content.** The verifier suggested a cross-agent write-up on covert versus disclosed test gaming on current models. Use it only if the measured numbers are interesting. Do not promise a headline before measuring.

**Status:** approved by the owner on 2026-12-05. It is now in [PIPELINE-PLAN.md](PIPELINE-PLAN.md): the design is in §4 and the work in milestone M7.

### After the launch, if a second pack is still wanted

Both candidates come from the owner's real work. Each needs a one-hour clone check first: a GitHub search with **no** star filter, sorted by newest, plus skills.sh.

1. **Reference-clip cloner** (the caption-styles rescue).
   - Strongest proof shape: a scored benchmark.
   - Fits the clipping work.
   - Unverified. Known neighbors: subtle 174, clipify 716, Vizard (commercial).
2. **dukaan.** A test-first WhatsApp/Telegram commerce bot pack with a local Cloud API simulator and a policy guard (including Meta's 2026-01-15 ban on general-purpose AI chatbots).
   - Highest fit and a clear gap.
   - Star ceiling so far about 600 (Hainrixz/whatsapp-agentkit 587).
   - Unverified.

Drop: absolutely-not, and the Windows, payments, e-invoicing, Flutter and ESP32 ideas.

### The lesson for every future idea

Before building anything:
1. Search GitHub without a star filter, sorted by newest. Look at what launched in the last 90 days and how many stars it got.
2. Decide where the attention will come from, and say it concretely: an HN post, a known account on X, Trending, or a vendor directory.
3. Lead with one measured number, and publish the losses.

## 6. Key sources

All star counts are from the GitHub search API on 2026-12-05, or from the local snapshot of 2026-12-04, unless stated otherwise.

**Local data**
- `data/leaderboards.md`
- `data/repos.json`
- `data/repos_recent.json`
- `data/wf1_result.json` (reports.virality and reports.demand)
- `data/wf2_positioning.json`

**Test-guard clones**
- https://github.com/DariusHQ/noskip
- https://github.com/AdityaaaTiwari/ANVIL
- https://github.com/hidevinliu/red-green-mode
- https://github.com/smixs/code-quality
- https://github.com/abranchesia/doneguard
- https://github.com/nizos/probity

**Caption tools**
- https://github.com/0xpratzyy/subtle
- https://github.com/louisedesadeleer/clipify
- https://github.com/kajisho5/ffmpeg-skill
- https://github.com/francozanardi/pycaps
- https://agent.vizard.ai/how-to/copy-the-caption-style-from-a-video-you-like.html

**Anti-sycophancy**
- https://github.com/sandeepsirodia/absolutely-not
- https://github.com/HimanshuJ16/frank
- https://github.com/glmn-ai/vibereceipt
- https://skills.sh/api/search?q=sycophancy
- https://news.ycombinator.com/item?id=44885398

**Model behavior research**
- ImpossibleBench: https://arxiv.org/html/2510.20270v1
- LessWrong audit: https://www.lesswrong.com/posts/qnrjAhiqire7JeoN2/good-evals-are-hard-an-impossiblebench-audit
- PARROT: https://arxiv.org/html/2511.17220v2

**Messaging bots**
- Meta chatbot ban: https://techcrunch.com/2025/10/18/whatssapp-changes-its-terms-to-bar-general-purpose-chatbots-from-its-platform
- https://github.com/Hainrixz/whatsapp-agentkit

**Developer pain (Hacker News items)**
- 50385272 (email leak)
- 50407882 (password leak)
- 50122800 (code review)

**Developer growth**
- Octoverse 2026: https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/

**Full research output**
- The full lens, judge and verifier output is in the workflow journal of run `wf_2c84f6f9-97b`.
