# BENCH LAWS

> The eleven laws are stated in `BENCHMARKING_PLAYBOOK.md` section 4. That playbook is the law.
> This file says only how `stark-bench` v0.2 enforces each one. If the two differ, the playbook wins.

| # | Law | In one sentence | How stark-bench enforces it |
|---|---|---|---|
| 1 | One variable | Only the contestant changes between runs. | Same pinned specimen, same frozen task file, same kickoff lines for every run. |
| 2 | Frozen upstream | The specimen and the task never change mid-campaign. | Specimens are cloned at a pinned commit; the task template is hashed in the manifest. |
| 3 | Baseline first | A reference model proves the task is doable before challengers run. | The config names a `baseline`; `start` refuses any other contestant until the baseline's first run is collected. Without a baseline, `init` requires a written Law 3 waiver. |
| 4 | Three runs minimum | One run is an anecdote. | `runs_per_contestant` defaults to 3. `init` refuses fewer without a written Law 4 waiver. `start` refuses a run beyond the count. |
| 5 | Rubric before run | A rubric written after the results lets bias pick the winner. | The rubric is the referee's and is not in this skill. The Marshal asks the operator to confirm it is frozen before `init`. |
| 6 | No coaching | Help the model and you are measuring yourself. | Fixed kickoff lines and one scripted reply. Anything else is recorded with `note` and ruled on after the freeze. |
| 7 | Log everything | Failure notes and cost are where the learning is. | `EVENTS.jsonl` and `RUN_LOG.md`. `start` and `done` require usage readings and the tool version. `note` for the rest. |
| 8 | Filesystem beats claims | Score what is on disk, not what the model said it did. | `done` checks the report file and whether the specimen was touched. |
| 9 | Honest framing | Results are model-in-harness, never abstract ability. | Contestant id includes the setting; tool and effort are in the manifest; waivers and gaps are printed as limitations. |
| 10 | Isolation | No contestant ever sees another contestant's output. | Fresh run folder and fresh session per run; similarity and shared-prose check on every harvest. |
| 11 | Blind scoring | The referee scores letters, not names. | `blind` shuffles per specimen across all runs and seals the key. `00_CONTROL` is held back until the freeze. `reveal` refuses until both scoreboards are recorded with `freeze`. |

## Waivers

A law is waived only by the operator, in writing, before the first run. In this skill that means an entry in the config's `waivers` list with the law number, who, the date and the reason. `init` copies the waivers into the manifest and prints each one as a limitation.

This skill carries no standing waiver. Version 0.1 waived Laws 3 and 4 for CR-BENCH-03. That was one campaign's decision and it is recorded in the Hub at `_BENCHMARKING/examples/CR-BENCH-03/`.

## Seats

The six roles and the seat rules are in the playbook, section 5. In this skill:

| Seat | Uses this skill? | Reads |
|---|---|---|
| Operator | Runs every command | `README.md` |
| Bench Marshal | Yes, the default seat | `CLAUDE.md`, `SKILL.md` |
| Verifier | Yes, with `Seat: Verifier` | `CLAUDE.md`, `references/VERIFIER_BRIEF.md` |
| Contestant | Never sees this folder | Only its run folder |
| Referee and second referee | No | Only lettered files until the freeze |

## Mechanics this skill defines

The playbook leaves these to the skill.

- **Run numbering.** Runs are `R1`, `R2`, `R3`. The run folder is `02_RUNS/<CONTESTANT>/R<n>/`. The collected report is `03_RAW_REPORTS/<TAG>/<CONTESTANT>__R<n>.md`. No lettered file shows the run.
- **Letters.** `A` to `Z`, then `AA`, `AB` and so on, because three runs can mean more than 26 reports for one specimen.
- **Similarity flag.** Two reports at or above `similarity_flag`, line by line. The number is set in the config before any run.
- **Long prose line.** The second test on a flagged pair. A line counts when it is outside a code fence, is not a heading, a table row, a quote or an indented block, and has at least 80 characters and 8 words once inline code is removed. Two honest reviews share paths, code quotes and headings. They do not share sentences.
- **Ruling.** A flagged pair with no shared long prose line stays open until the operator records a ruling with `rule`. The ruling is tied to the hashes of both reports, so a redone run needs a new ruling.
- **Freeze record.** `00_CONTROL/FREEZE.json` holds stream, version, scorecard path, SHA-256, scorer model, time and, for a correction, the reason.

## Known limits of v0.2

- Report-type tasks only. Build tasks need a diff harvest, automated gates and their own instrument (playbook section 14).
- When a campaign has more than one specimen, all tasks of a run happen in one session, in config order. A later review may be helped or hurt by an earlier one. It is the same for every contestant.
- A model with shell access can technically read outside its run folder. The task forbids it and the independence check catches copying, but reading cannot be ruled out.
- Run copies are clean clones: no installed dependencies, no local env files.
- Tools differ in what project files they auto-load. That is part of the harness.
- The script records that a scorecard was frozen and its hash. It cannot know whether scoring was blind. That rests on the embargo being kept.
- Reconciled on paper and by synthetic smoke test. Not yet run on a real campaign.
