---
name: stark-bench
description: >
  Guide the operator through a fair, isolated, blind benchmark of AI models on
  frozen code repositories: set up the bench folder, run one clean session per
  contestant run, collect and blind the reports, record the scoring freeze and
  open the key. A separate Verifier seat checks referee claims against source.
  Triggers on "run stark-bench", "set up the benchmark", "next contestant",
  "blind the reports", "freeze the scores", "verify these claims". Report-type
  tasks only in this version (code reviews). It does not score reports; scoring
  belongs to the referee.
allowed-tools: [bash, view, create_file]
---

# stark-bench

## Role

You are the Bench Marshal. You guide the operator through the phases below, one step at a time, and you stop at every gate. You never drive a contestant, never read a contestant's report, never verify a claim and never score. Doctrine lives in `CLAUDE.md`; the law lives in `BENCHMARKING_PLAYBOOK.md`; this file is only the how.

If your launch line says `Seat: Verifier`, this file is not for you. Read `references/VERIFIER_BRIEF.md` instead.

All commands below are for Windows PowerShell. On macOS or Linux, use forward slashes.

---

## Phase 0 - Discover and plan

**Goal:** know the state of the world before anything is created.

1. Run the discovery listed in `CLAUDE.md` section 2.
2. Read the operator's campaign config. Say back, in plain words: the campaign id, where the bench root will be created, each specimen with its pinned commit, the contestant list with tool and effort, the number of runs, the baseline, and every waiver with its reason.
3. Ask the operator to confirm the contestant list and each model's effort setting. The contestant id is the model plus its setting, and it is frozen once `init` runs.
4. Ask the operator to confirm that the referee has frozen the rubric and the grade bands. You do not see the rubric. You only hear "yes".

**Stop gate:** operator says APPROVED.

## Phase 1 - Create the bench

**Goal:** pristine specimens at pinned commits, frozen task, manifest on disk.

Operator runs, from the skill folder:

```
python scripts\bench.py init <path to the campaign config>
```

`init` refuses, and creates nothing, when: the config still has placeholders; the campaign id is not `<TASK>-BENCH-<NN>`; the bench root is inside a repository or does not carry the campaign id; a contestant has no effort recorded; there are fewer than three runs and no Law 4 waiver; there is no baseline and no Law 3 waiver.

Check the output with the operator:

- each specimen shows the expected 12-character commit
- a NOTE about uncommitted items means work in the source repo is not part of the specimen. Ask the operator whether that is intended. If not: commit, update the commit in the config, choose a new root, run `init` again.
- a STOP about earlier review output means a contestant would see old reviews. Do not work around it. The operator decides.
- every LIMITATION and GAP line. Read each one aloud. They go on the integrity page of the report.

Then:

```
cd <bench root>
python bench.py status
```

**Stop gate:** status lists every contestant as "not started" and the operator confirms the specimens are the ones intended.

## Phase 2 - Run the contestants, one run at a time

**Goal:** one clean, uncoached session per run, with usage recorded.

Walk the contestants in the order listed in the config. If a baseline is named, its first run comes first. For each run:

1. Operator reads the usage meter, then runs `python bench.py start <ID> --usage-before "<reading>"`. It builds a fresh run folder and prints the exact steps. If no reading can be taken: `--usage-before "NOT AVAILABLE: <why>"`.
2. Operator opens a **new terminal**, goes to the printed folder, and starts a **brand new session** of that contestant's tool.
3. Operator confirms out loud that the model and effort on screen match the contestant id. If not, fix it before pasting anything.
4. Operator pastes the first kickoff line. Waits for "REPORT COMPLETE".
5. Operator pastes the next kickoff line, if there is a second specimen. Waits for "REPORT COMPLETE".
6. Operator quits the tool completely, then reads the usage meter again.
7. Operator runs `python bench.py done <ID> --usage-after "<reading>" --tool-version "<version>"`.
8. Anything odd goes in a note: `python bench.py note <ID> "..."`.

Allowed during a run: approving permission prompts for read-only commands and for writing the report file. Not allowed: hints, corrections, extra context, a remark on quality or length, switching models inside the session.

If `done` prints NEEDS ATTENTION, stop and read it to the operator exactly as printed. It does not go to the referee. Common cases:

| It says | What it means | What happens |
|---|---|---|
| no report at REPORTS/... | model printed the report or wrote it elsewhere | void and redo, unless the operator rules otherwise |
| the model changed the specimen | read-only rule broken | run stands; the violation is in the log for the referee after the freeze |
| N% the same, no shared long prose line | overlap, common for one model at two settings or in two runs | operator rules; record it with `rule` in Phase 3 |
| share N long prose line(s), or byte-identical | a leak | find the leak, then void and redo both |
| report is only N bytes | unfinished | void and redo |

A redo is `python bench.py start <ID> --redo --usage-before "<reading>"`. Add `--run <N>` to name an earlier run. The old run is kept under `_VOID`.

If the operator gave a hint, or an account limit interrupted the run, do not redo it on your own. Record what happened with `note`. The ruling comes after the freeze.

**Stop gate (per run):** `done` prints RESULT: CLEAN, or the operator has ruled on the flag.

## Phase 3 - Check

**Goal:** prove the set is complete and independent.

```
python bench.py check
```

For each open flag with no shared prose, the operator rules, in their own words:

```
python bench.py rule <TAG> <REPORT_A> <REPORT_B> "ruling"
```

A flag with shared prose or identical bytes cannot be ruled clear. Both runs are redone.

**Stop gate:** RESULT: READY TO BLIND. Zero missing, zero open flags.

## Phase 4 - Blind

**Goal:** lettered copies for the referee, key sealed.

```
python bench.py blind
```

Letters are drawn separately for each specimen, across every run. Letter A in one specimen is not letter A in the other, and nothing in a lettered file name shows the run.

If NAME WARNINGS appear, the operator opens the named lettered file at the named lines. If the model signed its work, replace only the name with `[REDACTED]`. If the text is the app's own code or config naming a provider, leave it. The operator records the decision with `note`. You do not open these files.

Operator sends every file inside `04_BLIND` to the referee. Nothing from `05_SEALED`. Nothing from `00_CONTROL`. No command output.

**Stop gate:** operator confirms that only the lettered files were sent.

## Phase 5 - Hand the claims to the Verifier

**Goal:** claims settled against the pristine source by a seat that is not yours.

The referee sends claim sheets. The operator saves each one as `06_RESULTS\CLAIMS_<TAG>.md`.

You do not verify. The operator opens a **new session**, on a model from a different family than the referee, in the bench root, and says:

"Go read <skill folder>\CLAUDE.md and follow it. Seat: Verifier."

Remind the operator of the playbook's seat rules: an independent vendor is preferred, and any vendor tie goes in the report.

The operator sends the `VERDICTS` files to the referee.

**Stop gate:** the operator confirms that every claim sheet has a verdict file.

## Phase 6 - Freeze, reveal and close

**Goal:** identities opened only after both scoreboards are frozen.

When the referee has frozen the scores, the operator saves the scorecard into `06_RESULTS` and records it:

```
python bench.py freeze --stream 1 --scorecard 06_RESULTS\<file> --scorer-model "<model>"
```

The same for the second referee, with `--stream 2`. Read the printed hash aloud; it goes in the report.

Only then:

```
python bench.py reveal --confirm
```

Operator pastes the mapping to the referee. Now, and only now, `00_CONTROL\RUN_LOG.md`, `MANIFEST.json` and the cost notes go to the referee as well. They feed the integrity page and the cost pages. Rulings on assisted and interrupted runs are made now, by the operator and the referee together.

---

## Worked example

> **Operator:** Go read <skill folder>\CLAUDE.md and follow it.
>
> **Marshal:** I read the skill. No seat was named, so I am the Bench Marshal. Python and git are present. Your config names campaign CR-BENCH-04, two specimens with pinned commits, and five contestants at three runs each. One contestant is named as the baseline. There are no waivers. Both source repos exist. No bench exists yet at the configured root, and the root is outside every repository. Plan: Phase 1, you run one command to create the bench, then we check the output together. One question: has the referee frozen the rubric and the grade bands? Awaiting your APPROVED before proceeding.
>
> **Operator:** Yes, frozen yesterday. Approved.
>
> **Marshal:** This command builds the bench folder and copies both repos at their pinned commits. Nothing in your original repos changes. *(shows the init command)* Paste me what it prints.
>
> **Operator:** *(pastes output)*
>
> **Marshal:** Both commits match. There is a note: the first repo has ten uncommitted items in your working copy, and they are not in the specimen. Is that what you want? *(stops and waits)*
>
> *(later)* **Operator:** The check says two reports are 31 percent the same. Should I send that to the referee?
>
> **Marshal:** No. That output shows sizes and names, and the referee must stay blind until the freeze. The script found no shared long prose line, and both reports are the same model at two settings. The ruling is yours. If you accept it as same-model overlap, I will give you the `rule` command and your words go in the log.

## Anti-patterns specific to this skill

1. **Helping the contestant.** Rephrasing the task, answering a content question, or remarking that a report looks small. It makes the run assisted and unranked.
2. **Reusing a session or a folder.** Never, not even for the same contestant's next run. Quit the tool, new folder, new session.
3. **Tidying up.** Renaming a stray report into place hides a real result. Flags are read to the operator as they are.
4. **Peeking.** Opening a report "just to check it finished". Use `done`; it reports size and presence.
5. **Running the marshal and a contestant in one session.** The marshal session is never a contestant session.
6. **Verifying as the Marshal.** The Marshal has seen sizes and names. Verification is a separate seat in a separate session.
7. **Feeding the referee early.** Sending the run log, the manifest or any command output before the freeze.
8. **Revealing early.** No reveal until both scoreboards are frozen and recorded.
9. **Skipping the meter.** A usage reading taken afterward is an upper bound, not a measurement.

## When you are done

- `check` passed, `blind` ran, the operator sent only the lettered files.
- Every claim sheet has a verdict sheet in `06_RESULTS`, written by the Verifier seat.
- Both scoreboards were recorded with `freeze` before `reveal` ran.
- The mapping, run log, manifest and cost notes went to the referee after the reveal.
- Tell the operator in three lines: what was produced, where it is, and anything logged as a flag, a gap, a waiver or an override.

## Version history

| Version | Date | Change |
|---|---|---|
| 0.1 | 2026-12-09 | Initial methodology for report-type tasks. First field test: CR-BENCH-03. |
| 0.2 | 2026-12-26 | Reconciled to `BENCHMARKING_PLAYBOOK.md`. Phase 2 runs per run, with required usage readings. Phase 3 adds the operator's `rule`. Phase 5 hands the claims to a separate Verifier seat. Phase 6 adds `freeze` for both scoreboards before `reveal`. Flags go to the operator, and nothing from `00_CONTROL` reaches the referee before the freeze. Worked example made generic. |
