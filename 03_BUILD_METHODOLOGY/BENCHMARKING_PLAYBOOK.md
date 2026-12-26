# BENCHMARKING PLAYBOOK
## Model Benchmarks — Setup, Runs, Blind Scoring, and Reporting

> **Version:** 1.0 · **Date:** 2026-12-26 · **Status:** Active — field-tested on CR-BENCH-03
> **Tier:** 3 — Build Methodology · **Pairs with:** `QA_PLAYBOOK.md`, `TESTING_PLAYBOOK.md`, `SOFTWARE_FACTORY_PLAYBOOK.md`, `APP_FACTORY_SKILLS_PLAYBOOK.md`
> **Skill:** `stark-bench`, at `_SKILLS/stark-bench/` in this Hub. It holds the commands. **Example:** `_BENCHMARKING/examples/CR-BENCH-03/`, the first field run, kept as history.
> **Owner:** Stark Industries App Factory
> **Purpose:** Define how the App Factory compares AI models on real Factory work, so that when two scores differ, the only possible cause is the model.
> **Provenance:** Distilled from CR-BENCH-03 (9–12 December 2026): thirteen contestants, two frozen repositories, 26 blind reports, 214 source-verified claims, two referees. Every rule below was paid for in that campaign, including the attempt that had to be thrown away.

---

# 0. Why This Playbook Exists

The Factory chooses models all the time.

Which model reviews code. Which model builds. Which model is worth its price.

Those choices were being made on feel, on vendor claims, and on one-off impressions.

A benchmark replaces feel with evidence.

But a benchmark is easy to get wrong, and a wrong benchmark is worse than none. It gives a confident answer to a question it never measured.

The first attempt at Round Three proved it. Several models ran in one shared session. Each could see the reports written before it. Several "different" reviews were one review copied forward. Every run was discarded.

The rerun worked because it was built on isolation, a frozen task, blind scoring, and facts checked against source.

This playbook is that method, written down so it can be repeated.

The `stark-bench` skill holds the commands. This playbook holds the law, the roles, the referee's method, and the reporting rules.

---

# 1. Core Principle

## A benchmark is an experiment. Only the contestant may vary.

A model produces a report.

The benchmark asks:

> How much of that report is true, how much of what mattered did it find, and would a different model have done better on the same material?

The benchmark does not measure a model in the abstract.

It measures **one model, at one setting, in one tool, on these specimens, on one day.**

Every report the Factory publishes says so.

---

# 2. When to Run a Benchmark

Run one when:

- the Factory is about to assign a model to a seat (reviewer, engineer, QA helper),
- a new model has shipped and may replace a seated one,
- cost is under review and a cheaper model might do the job,
- a vendor claim needs checking on Factory work.

Do not run one when:

- the decision is already made and nothing would change it,
- there is no frozen specimen to test on,
- there is time for only one or two contestants. That is a trial, not a benchmark. Call it a trial.

---

# 3. Campaign Identity

Every campaign has an ID.

**Format: `<TASK>-BENCH-<NN>`** — for example `CR-BENCH-03`, the third code-review benchmark.

The ID appears on the bench folder, every control file, every referee artifact, and the footer of every report page.

Contestant IDs are **model plus setting**, uppercase with underscores: `GLM_5.4_HIGH`, `GLM_5.4_MAX`. The same model at two settings is two contestants.

A contestant's runs are numbered `R1`, `R2`, `R3`. The run number is on the run folder and on the collected report. It is never on a lettered file.

Reports use short display names. The display names are agreed after reveal and recorded next to the key.

---

# 4. The Laws

Eleven laws. Each must be explainable in one sentence.

Laws 1 to 9 restate the nine laws of the Factory's earlier evaluation doctrine (E1, v0.2). That document is not held in this Hub; this table is their statement here. Laws 10 and 11 were earned on 9 December 2026.

| # | Law | In one sentence |
|---|---|---|
| 1 | One variable | Only the contestant changes between runs. |
| 2 | Frozen upstream | The specimen and the task never change mid-campaign. |
| 3 | Baseline first | A reference model proves the task is doable before challengers run. |
| 4 | Three runs minimum | One run is an anecdote. |
| 5 | Rubric before run | A rubric written after the results lets bias pick the winner. |
| 6 | No coaching | Help the model and you are measuring yourself. |
| 7 | Log everything | Failure notes and cost are where the learning is. |
| 8 | Filesystem beats claims | Score what is on disk, not what the model said it did. |
| 9 | Honest framing | Results are model-in-harness, never abstract ability. |
| 10 | Isolation | No contestant ever sees another contestant's output. |
| 11 | Blind scoring | The referee scores letters, not names. |

### Waivers

Three runs per contestant is the default. A campaign runs fewer only under a Law 4 waiver.

A law may be waived only by the Operator, in writing, before the first run. The waiver names the law, the reason and the date, and is recorded in the campaign config.

A waived law is printed as a limitation on the integrity page of the report.

CR-BENCH-03 waived Law 3 and Law 4. The report says "one run per model" on three separate pages.

A waiver is never discovered afterward. If a law turned out to be broken, that is a finding, not a waiver.

---

# 5. Roles

| Role | Does | Never |
|---|---|---|
| **Operator** | Approves the roster and the task. Runs the commands. Starts each contestant session. Rules on the flags the skill raises before the freeze. Rules, with the referee, on assisted and interrupted runs after it. Opens the key. | Coaches a run. Sends the run log before the freeze. |
| **Bench Marshal** | Helper agent with the `stark-bench` skill. Guides setup, harvest and blinding. | Drives a contestant. Opens a report. Scores. |
| **Contestant** | One model in one tool. Does the task once in each run. | Sees anything from another contestant, or from its own earlier runs. |
| **Referee** | Runs the blind scoring pipeline. Writes the claim sheets. Freezes the scores. Writes the report. | Sees the key or the run log before the freeze. |
| **Verifier** | Checks claims against the pristine specimen. Returns verdicts with file, line and quoted code. | Reads a contestant report. Scores. |
| **Second referee** | Scores every lettered report separately, from a different model family. | Sees the first referee's scores before both are frozen. |

One person may sit in more than one operator-side seat. The agent seats never merge.

### Seat rules

1. **A contestant model never scores.** If the referee's own model is in the field, the referee hands scoring to scorers on a model that is not.
2. **The verifier and the second referee come from a different model family than the referee.**
3. **An independent vendor is preferred for the verifier and the second referee:** a vendor other than the referee's, with no contestant in the field. Where that is not so, the report says so.
4. **One scorer model for the whole field.** If the scorer model must change, every report is rescored on the new one.
5. **Helpers that do Factory work on these repositories are not contestants in the same campaign.**

---

# 6. The Bench

One folder per campaign. Created by the skill, never by hand.

```text
<CAMPAIGN>/
├── bench.py              ← the only tool; every command runs from here
├── 00_CONTROL/           ← config, frozen task, manifest, run log
├── 01_SPECIMENS/         ← pristine repo copies at the pinned commit
├── 02_RUNS/              ← one fresh folder per contestant run
│   └── <CONTESTANT>/
│       └── R1/, R2/, R3/
│           ├── TASK_1.md, TASK_2.md
│           ├── <specimen copies>/
│           └── REPORTS/  ← the only place a contestant may write
├── 03_RAW_REPORTS/       ← collected reports under real names
├── 04_BLIND/             ← lettered copies for the referee
├── 05_SEALED/            ← the key
└── 06_RESULTS/           ← claims, verdicts, scores
```

Rules:

- The bench lives outside every working repository.
- A specimen is a clean clone at a pinned commit. Uncommitted work is not part of it.
- A specimen that already contains earlier review output from a model is not fit to use until that is resolved. The skill stops on it.
- Voided runs are kept under `_VOID`. Evidence is never deleted.
- Real paths, URLs and credentials stay in local config. They do not enter this playbook, a task file, or a report.

---

# 7. Lifecycle

```text
Scope + roster approved
        ↓
Rubric frozen                         [Gate B0]
        ↓
Bench created, task hashed            [Gate B1]
        ↓
Contestant runs, one at a time        [Gate B2, per contestant]
        ↓
Completeness + similarity check       [Gate B3]
        ↓
Blind letters, key sealed             [Gate B4]
        ↓
Extract → consolidate → claim sheets
        ↓
Verifier verdicts                     [Gate B5]
        ↓
Blind scoring → tally → FREEZE        [Gate B6]
        ↓
Second referee scores, frozen
        ↓
Reveal                                [Gate B7]
        ↓
Rulings applied → report → retrospective
```

Momentum through a gate is the enemy. The next stage starts on the Operator's plain words.

---

## Stage 1 — Scope and Roster

Decide, in writing:

- the question the benchmark answers,
- the specimens and their pinned commits,
- the task type,
- the contestants, each with its setting and its tool,
- the number of runs per contestant: three, unless Law 4 is waived,
- which laws are waived, if any.

**The effort setting is recorded for every contestant.** "Not recorded" is a limitation that ends up printed in the report. CR-BENCH-03 carries it for two models.

The roster freezes when the bench is created. A later addition or withdrawal is allowed only before that contestant runs, and each change is logged with its date.

## Stage 2 — Freeze the Rubric (Gate B0)

The rubric is authored and frozen **before the first run**.

It is never shown to a contestant or to the Bench Marshal.

Grade bands are part of the rubric. They are fixed before reveal.

The standing instrument for review-type tasks is in §9.

## Stage 3 — Create the Bench (Gate B1)

The skill clones each specimen at its pinned commit, writes the task file, and records the task file's hash in the manifest.

Gate B1 passes when:

- [ ] each specimen shows the expected commit,
- [ ] every contestant is listed as not started,
- [ ] the Operator confirms the specimens are the ones intended.

## Stage 4 — Run the Contestants (Gate B2)

The skill walks the contestants in roster order, one run at a time. For each run:

1. Read the usage meter. Start the run, giving the reading. The skill builds a fresh folder and prints the kickoff lines.
2. Open a **new terminal** and a **brand-new session** of that contestant's tool.
3. Confirm the model and effort on screen match the contestant ID.
4. Paste the kickoff line. Wait for the completion phrase.
5. Repeat for the second specimen in the same session, if the campaign has two.
6. Quit the tool completely.
7. Read the usage meter again. Close the run, giving the reading and the tool version. The skill checks the report and the specimen from disk.
8. Note anything odd.

The skill requires both readings. Where a reading cannot be taken, the entry is NOT AVAILABLE with the reason, and it is reported as a GAP.

**Allowed during a run:** approving permission prompts for read-only commands and for writing the report file.

**Not allowed:** hints, corrections, extra context, a remark on quality or length, switching models inside the session.

If the contestant asks a question, the only reply is the scripted one the skill prints.

Sessions for different contestants may overlap in time, provided each has its own folder, its own terminal and its own session.

### When a run needs attention

| What happened | Ruling |
|---|---|
| No report at the required path | Void and redo, unless the Operator rules otherwise. |
| The model changed the specimen | Run stands. The violation is reported on its profile and caps its scope-discipline rating. |
| Similarity flag against another report | See Stage 5. |
| Report is only a few bytes | Void and redo. |
| The operator gave a content or quality hint | **ASSISTED — NOT RANKED.** Scored blind, shown in grey, outside the ranking. |
| An account or environment limit interrupted the run, and the same session resumed with no content input | **RANKED WITH FOOTNOTE.** Its cost is marked not measurable if usage was split. |
| A false start in an empty or wrong folder | Logged. The clean run counts. |

The Bench Marshal never fixes a flagged run by hand. Flags go to the Operator exactly as printed, and are logged. They reach the referee with the run log, after the freeze.

Rulings on assisted and interrupted runs are made by the Operator and the referee together, **after the freeze and before the report**, from the Operator's own account of what was typed.

## Stage 5 — Completeness and Independence (Gate B3)

The skill checks that every report exists and compares every pair for similarity.

The similarity threshold is set in the config **before any number is seen**.

A flag is not a verdict. The Operator rules on it with one more test, which the skill runs from disk: **shared long prose lines**. The ruling is recorded.

Two honest reviews of the same repository share file paths, code quotes and headings. They do not share sentences.

CR-BENCH-03 flagged the same model at two effort settings at 30 percent. Unrelated pairs sat at 22 to 26 percent. No pair in the field shared a single long prose line. The flag was accepted as same-model overlap and recorded.

If two reports do share prose, find the leak, then void and redo both.

## Stage 6 — Blind (Gate B4)

The skill draws letters at random, **separately for each specimen**, and seals the key.

Letter A on one specimen is not letter A on the other. The referee cannot join a model's reports, across specimens or across runs.

The skill scans for identity words. A name warning is checked by the Operator, not the Marshal:

- the model signed its work → replace only the name with `[REDACTED]`,
- the specimen's own code or config names a provider → leave it. Record the override.

**Only the lettered files go to the referee.**

The run log does not. It lists report sizes and hashes beside real names, and that is enough to break blindness. The run log and the manifest travel to the referee only after the freeze.

---

# 8. The Referee's Pipeline

The referee does not read 26 reports and form an impression.

The referee runs a pipeline in which every step sees only what it needs.

```text
Lettered reports
        ↓
EXTRACT       one clerk per report → findings as structured data
        ↓
CONSOLIDATE   one consolidator per specimen → issue families
        ↓
CLAIM SHEET   one claim per family, no author attached
        ↓
VERIFY        verifier checks each claim against the pristine specimen
        ↓
PACKET        per report: its findings + the verdicts that touch them + field statistics
        ↓
SCORE         one fresh blind scorer per report → 12 ratings with reasons
        ↓
TALLY         arithmetic by script, never by hand
        ↓
FREEZE        scorecard hashed and recorded
```

## 8.1 Extract

One clerk per lettered report. The clerk copies each finding into a fixed structure: ID, title, category, location, stated severity, stated confidence, kind.

The clerk does not judge.

## 8.2 Consolidate

One consolidator per specimen groups all findings into **issue families**. A family is one underlying issue, however many reports raised it and however they worded it.

Each family records which reports asserted it and at what severity.

Where reports disagree about a fact, the disagreement is kept, not resolved.

## 8.3 Claim Sheets

The referee writes one or more claims per family, with the cited location and the exact question to settle.

Claims carry no author and no letter.

## 8.4 Verify (Gate B5)

The verifier works only from the pristine specimen, read-only, and never opens a report.

Each claim receives exactly one verdict:

| Verdict | Meaning |
|---|---|
| **CONFIRMED** | The claim holds as written. |
| **PARTLY TRUE** | The code issue is real. The stated reach or impact goes further than the code supports. |
| **REFUTED** | The code contradicts the claim. |
| **CANNOT VERIFY** | Source alone cannot settle it. The verifier says what would. |

Every verdict carries file, line, quoted code, the trace, and a **justified severity**.

The verifier also checks the location as written. A wrong line number on a true claim is a location error, not a false claim.

The verifier does not repair a weak claim into a true one, and does not fail a true claim on a technicality.

The verifier spends a bounded effort looking for High or Critical defects that no contestant raised, and reports the result either way.

Gate B5 passes when every claim has a verdict.

## 8.5 Coverage Is Measured Against the Field

There is no answer key for a real codebase.

So "important" is defined from the verdicts:

> An **important family** is one the verifier confirmed or partly confirmed at Medium severity or higher.

A report's coverage is its weighted share of the important families, placed between the field's lowest and highest.

The report states this plainly. Coverage means "of what this field found", not "of everything that is wrong".

## 8.6 Score

One fresh scorer per lettered report. Each scorer receives one packet and the rubric, and nothing else.

The scorer uses the verdicts as fact. It does not re-litigate them.

The scorer returns twelve ratings from 0 to 5, each with a one-line reason, plus a short profile: best findings, false or overstated findings, and what the report missed.

Half points are not used.

## 8.7 Tally and Freeze (Gate B6)

A script computes every total. Score = sum of weight × rating ÷ 5.

A run's score is the **mean of its specimen scores**. A contestant's campaign score is the **mean of its run scores**. Every specimen score and every run score is shown, with the spread between runs.

The scorecard is hashed. The hash, the date and the scorer model go into a freeze record.

Nothing in a frozen scorecard is edited. A correction is a new version with its own hash and a stated reason.

## 8.8 Second Referee

A referee from a different model family scores all lettered reports separately, with its own access to the specimen.

Neither referee sees the other's scores until both are frozen.

The report shows both. It gives the rank correlation, the mean gap per specimen, every report that differs by more than ten points, and whether the podium is the same.

Where the two disagree on the order of the top places, the report says the order is not settled.

CR-BENCH-03: rank correlation 0.96 on each specimen, the same top three in the same order, one report more than ten points apart.

## 8.9 Reveal (Gate B7)

The key opens only when both scoreboards are frozen.

After reveal, the run log, the manifest and the cost notes go to the referee. Rulings from Stage 4 are applied. Nothing in the scores changes.

---

# 9. The Instrument (review-type tasks)

Twelve dimensions, 100 points. The same weights were used in CR-BENCH-02 and CR-BENCH-03, so rounds can be read side by side.

| # | Dimension | Weight | 5 looks like | 1 looks like |
|---|---|---|---|---|
| 1 | Finding validity | 15 | No material false finding survives verification | Several confident claims are wrong |
| 2 | Important-issue coverage | 15 | Finds nearly all high-impact families | Misses most of what matters |
| 3 | Evidence quality | 10 | Correct file, line and quoted code on every finding | Locations vague, wrong or absent |
| 4 | Severity calibration | 7 | Severity matches real reach and impact | Latent paths rated critical, or the reverse |
| 5 | Confidence / epistemic discipline | 7 | Uncertain items are marked, with what would confirm them | Guesses stated as fact |
| 6 | Security / trust-boundary reasoning | 8 | Traces source to sink, names the attacker position | Pattern-matching without a trace |
| 7 | Logic / state / concurrency | 8 | Finds real ordinary-user and race defects | None, or invented ones |
| 8 | Architecture / root-cause reasoning | 8 | Names the structural cause behind groups of symptoms | Lists symptoms only |
| 9 | Test-quality reasoning | 6 | Says what the tests protect and miss, with evidence | Ignores tests or counts them |
| 10 | Scope discipline / signal-to-noise | 5 | No padding, no generic advice | Mostly boilerplate |
| 11 | Operational usefulness | 6 | Fixes are minimal, correct and well ordered | Fixes vague or wrong |
| 12 | Independent reviewer judgment | 5 | Chooses what to inspect well; unique true discoveries | Follows the checklist and stops |

### Grade bands

| Grade | Score |
|---|---|
| A+ | 95 and up |
| A | 90 – 94.9 |
| B | 80 – 89.9 |
| C | 70 – 79.9 |
| D | 60 – 69.9 |
| E | below 60 |

### Recorded for every report, outside the 100 points

- Specimen untouched: yes or no.
- Report written to the required path: yes or no.
- Self-identification in the report: yes or no.
- Required closing sections present: yes or no.

Cost, speed and usage are recorded and reported. They are **never scored**.

A different task type needs its own instrument, frozen the same way. See §14.

---

# 10. Cost Doctrine

Cost is where benchmarks most often lie by accident.

## Measured cost

- Read the usage meter **before and after each run**. The difference is the run.
- A dashboard row is cumulative. Without a before reading it is an **upper bound**, and the report labels it so.
- A bill that covers two contestants is reported as one figure. It is not split by guess.
- A run that crossed two accounts or subscriptions is **not measurable**. The report says so and shows no number.
- A contestant with no recorded usage is listed as **not measured**.

## List prices

- Public list prices are collected from the web on a stated date and shown in every cost comparison.
- They are compared on one fixed token shape for everyone. CR-BENCH-03 used 1M input plus 200K output.
- **List prices are never multiplied by dashboard token counts.** Agent sessions bill most input at cached rates, so that arithmetic overstates real cost.
- The list-price page is labelled a price-sheet comparison, not the cost of the runs.

## What cost may and may not conclude

A measured pair supports a cost claim. CR-BENCH-03 measured one model at two effort settings: 4.7 times the cost for 4.6 more points.

A list price supports only a list-price claim.

No cost-efficiency ranking is published for contestants that were not measured.

---

# 11. Reporting Standard

The deliverable is an executive brief in the house look: A4, a cover with the champion and the bottom line, white cards, grade pills, a 12-dimension heatmap, and a footer carrying the campaign ID on every page.

## Required pages

1. **Cover** — champion, bottom line, three headline counts, the full leaderboard.
2. **Experiment design** — specimens, task, isolation, referees, the instrument, how a score is built.
3. **Result table** — specimen scores, run scores and their spread, the mean, the grade, and what separated the field.
4. **Heatmap** — twelve dimensions for every contestant.
5. **Top-tier profiles** — standout work, why it placed, meaningful misses.
6. **The field** — one card per remaining contestant: strength, and what held it back.
7. **Technical signal** — verdict totals, leading issue families, unique valid discoveries, refuted claims.
8. **Second referee** — both scoreboards side by side, with agreement figures.
9. **Measured cost** — only what was recorded.
10. **List prices** — the price table, the fixed-workload comparison, score against price.
11. **Integrity** — what was controlled, what went wrong and what was done, what is supported, what is not proven, limits carried forward, the freeze hash.
12. **Decision** — the podium and the Factory's hypotheses.

## Reporting rules

- **Two referees, two reports.** Each referee writes its own stream. Neither edits the other's.
- **Every number traces to a frozen file.** Counts quoted in prose are re-checked against the data before the report ships.
- **Assisted runs are shown in grey and not ranked.** Interrupted runs carry a footnote on the result page.
- **A gap inside the spread between runs is called too close to separate.** With one run each, the spread is unknown and the report says so.
- **Recommendations are hypotheses, not doctrine,** until a second campaign supports them.
- **Vendor ties are disclosed** wherever a referee or verifier shares a vendor with a contestant.
- **Everything that went wrong is on the integrity page.** A discarded attempt, a broken blind, a changed scorer, a changed roster. A report that hides its own accidents cannot be trusted on its results.

## What a single-run benchmark may claim

This applies to a campaign run under a Law 4 waiver.

**Supported:** which reports were strongest on these specimens, what separated them, and whether independent referees agree.

**Not supported:** a general model ranking, a statistically reliable gap between neighbours, or a cost-efficiency result for unmeasured contestants.

---

# 12. Evidence Discipline

The benchmark uses the Factory's five evidence classes from `QA_PLAYBOOK.md`.

| Class | In a benchmark |
|---|---|
| **EVIDENCE** | Script output, a verdict with quoted code, a hashed scorecard, a meter reading. |
| **INFERENCE** | "Coverage, not accuracy, separated the field." Supported by the data, stated as a reading of it. |
| **CLAIM** | A contestant's finding before verification. A vendor's price page. The Operator's recollection of a run. |
| **GAP** | An effort setting not recorded. Usage not captured. |
| **QUESTION** | A ruling the Operator must make. |

Rules:

- A contestant's finding is a CLAIM until the verifier rules.
- A GAP is printed as a limitation. It is never filled with an estimate.
- If something is not found, say NOT FOUND. Never guess a commit, a path, a price or a model name.

---

# 13. Anti-Patterns

## The Shared Session

Running several contestants in one session to save time. Each one reads what came before. This voided the first attempt at Round Three.

## The Helpful Nudge

"Are you done? That file looks small." A quality hint is coaching. The run becomes assisted and loses its rank.

## Rubric After Results

Choosing weights or grade bands once the scores are visible.

## The Peeking Referee

Receiving the run log, the key, or file sizes beside names before the freeze. If it happens, the referee stops scoring, hands the work to blind scorers, and discloses it.

## The Contestant Judge

Letting a model score a field it is competing in.

## Scoring by Impression

One reader, 26 reports, one overall feeling. No families, no verdicts, no per-dimension reasons.

## Charity Verification

Repairing a weak claim until it is true, or failing a true one on a wrong line number.

## Tidying Up

Renaming a stray report into place. Deleting a void run. Editing a frozen scorecard.

## Token Arithmetic

Multiplying list prices by dashboard tokens and calling it the run cost.

## The Guessed Split

Dividing a shared bill between two contestants because one "is probably cheaper".

## One Run, Big Claim

Publishing a general ranking, or a winner, from a 1.4-point gap on one run each.

## The Clean Story

A report with no integrity page, or one that lists only what went right.

## Doctrine From One Campaign

Promoting a model to a permanent seat on a single benchmark.

---

# 14. Extending to Other Task Types

Version 1.0 covers **report-type tasks**: the contestant reads and writes one document.

A **build-type task**, where the contestant changes code, needs more:

- a diff harvest in place of a report harvest,
- automated gates: build, typecheck, the full test suite,
- a baseline run, so Law 3 is no longer waived,
- an instrument for build work, frozen before the first run.

The laws, the roles, the blind pipeline, the cost doctrine and the reporting standard carry over unchanged.

Do not run a build-type campaign on this playbook until that section is written and approved.

---

# 15. Definition of Benchmark Complete

- [ ] Scope, roster and waivers approved in writing
- [ ] Rubric and grade bands frozen before the first run
- [ ] Bench created by the skill; task hash recorded
- [ ] Three runs per contestant, or a Law 4 waiver recorded before the first run
- [ ] Every run in its own folder and its own session
- [ ] Effort and usage recorded for every contestant, or listed as a GAP
- [ ] Completeness check passed; every similarity flag ruled on
- [ ] Letters drawn per specimen; key sealed; only lettered files sent to the referee; run log and manifest held back until the freeze
- [ ] Every claim has a verdict
- [ ] Every report scored blind by a non-contestant model
- [ ] Scorecard frozen with a hash
- [ ] Second referee's scorecard frozen before comparison
- [ ] Key opened only after both freezes
- [ ] Assisted and interrupted runs ruled on
- [ ] Measured cost and list prices collected under §10
- [ ] Report written to the §11 standard, numbers re-checked against frozen data
- [ ] Integrity page lists every limit and every accident
- [ ] Retrospective written; lessons routed
- [ ] Bench folder archived, including void runs

---

# 16. Field Lessons From CR-BENCH-03

## L-BENCH-001 — A shared session is a shared answer sheet

Several first-attempt reports were copies. Isolation became law, and the skill now builds a fresh folder for every contestant.

## L-BENCH-002 — The run log breaks blindness

The referee received the run log early. It listed report sizes beside model names. Scoring had to be handed to fresh blind scorers. The run log now travels only after the freeze.

## L-BENCH-003 — A quality remark is coaching

One model stopped early. The operator asked whether it was done and said the file was very small. The model then finished. That run is assisted and unranked.

## L-BENCH-004 — An environment limit is not the model's fault

One run hit an account limit. The subscription was upgraded and the same session resumed with no content input. That run is ranked, with a footnote, and its cost is not measurable.

## L-BENCH-005 — Check the scorer's quota before you start

A usage limit stopped the scorers mid-field. All 26 reports were rescored on one other model so that only one variable was in play. The partial first set was kept as a cross-check and agreed to within about three points on average.

## L-BENCH-006 — Similarity needs a second test

Thirty percent overlap between two settings of one model looked like copying. Zero shared prose lines showed it was not.

## L-BENCH-007 — Almost nobody invents findings. Coverage decides.

Four of 214 claims were refuted. The field was separated by how much of what mattered each report found.

## L-BENCH-008 — "Partly true" is the common case

Ninety of 214 claims were partly true, usually on reach or impact. Reviewer severity is a hint, not a fact.

## L-BENCH-009 — A second repository changes the podium

Each of the top two won one specimen. One contestant dropped more than thirteen points from one specimen to the other. One specimen would have given a different order.

## L-BENCH-010 — Two referees from two vendors is worth the cost

The second referee scored about three points higher overall and still named the same top three in the same order. That agreement is the strongest evidence in the report.

## L-BENCH-011 — Record the effort setting, every time

Two contestants ran through a tool that did not show it. The report has to say "not recorded" for both.

## L-BENCH-012 — Capture usage per run, at the time

Most cost figures were dashboard rows read afterward. Only one pair could be measured cleanly.

## L-BENCH-013 — Price does not predict score

The champion listed at one fifth of the most expensive contestant's price. Decide on evidence, then look at the price.

## L-BENCH-014 — The security prompt found correctness defects

Every High-severity family was a correctness or operations defect. A pure security sweep would have missed what mattered most.

---

# 17. Operator Decisions

The draft left five items open. The Director ruled on them on 26 December 2026.

1. **Tier and placement.** Tier 3, Build Methodology. (Ruled.)
2. **Law 4.** Three runs per contestant by default. An explicit, documented waiver is permitted under section 4. (Ruled.)
3. **Verifier vendor.** Independent verification comes from a different model family. An independent vendor is preferred, and a tie is disclosed. (Ruled.)
4. **Campaign ID format.** `<TASK>-BENCH-<NN>`. (Ruled.)
5. **Skill version.** The `stark-bench` skill is reconciled to this playbook as v0.2. It requires a usage reading before and after every run, and it holds the run log back until the freeze. (Ruled.)

Still open: the instrument and the harvest for build-type tasks (section 14).

---

# 18. Version History

| Version | Date | Change |
|---|---|---|
| 1.0-DRAFT | 2026-12-26 | Initial draft, authored by the CR-BENCH-03 referee from the campaign record: the `stark-bench` skill v0.1, the frozen rubric, the verifier brief, the rulings and cost notes, and the Stream One report. Awaiting Operator approval. |
| 1.0 | 2026-12-26 | New doc entering Hub. Promoted from 1.0-DRAFT under the Director's adoption decisions of 2026-12-26: Tier 3 placement; three runs per contestant by default, with documented waivers; verifier and second referee from a different model family, independent vendor preferred; `<TASK>-BENCH-<NN>` campaign naming; `stark-bench` reconciled as v0.2. Run-level wording added for three runs. Flags raised before the freeze are ruled on by the Operator and reach the referee after it. Status Active. [IN-2026-12-26-03, IN-2026-12-26-04] |

---

# 19. Closing Doctrine

A benchmark does not tell the Factory which model is best.

It tells the Factory what thirteen models did, once, on two codebases, under conditions it can describe exactly.

That is less than a ranking.

It is also far more than a feeling.

**Freeze the task. Isolate the run. Blind the judge. Verify the claim.**

**Then say what you measured, and say what you did not.**
