# CR-BENCH-03 - historical example

> History, not a template. Do not run from this folder. The reusable config is `_SKILLS/stark-bench/templates/bench.json`. The law is `03_BUILD_METHODOLOGY/BENCHMARKING_PLAYBOOK.md`.
> Campaign: the third code-review benchmark, 9 to 12 December 2026. Skill version at the time: 0.1.

## What is in this folder

| File | What it is |
|---|---|
| `bench.json` | The campaign config as shipped with skill v0.1, with the specimen names, source paths, bench root and pinned commits redacted. It lists the seven contestants configured on 9 December. It does not run. |
| `REFEREE_RUBRIC.md` | The referee's rubric, frozen on 2026-12-09 before the first run. Unchanged from skill v0.1. Its step 5 names an auditor; the playbook replaced that seat with a second referee. |

## What the campaign was

- One full code review with special focus on security, per specimen. Read-only. Report-type task.
- Two specimens, both clean clones at pinned commits. They are private repositories and are not named here.
- Thirteen contestants ran. Seven were in the first config; the roster changed after setup, and the run log recorded each change.
- One run per contestant. Laws 3 and 4 were waived by the operator, and the report says so.
- 26 blind reports, 432 findings in 176 issue families, 214 claims checked against source.
- Verdicts: 116 confirmed, 90 partly true, 4 refuted, 4 cannot verify.
- Two referees from two vendors scored separately. Rank correlation 0.96 on each specimen, the same top three in the same order.

## What went wrong, and what it changed

| What happened | What it changed |
|---|---|
| The first attempt ran several models in one session. Reports were copied forward. Every run was discarded. | Isolation became Law 10. One fresh folder and one new session per run. |
| The referee received the run log before scoring. It lists report sizes beside names. Scoring was handed to fresh blind scorers. | The run log is embargoed until the freeze (v0.2). |
| The operator told one model its report looked small. | That run was shown as assisted and not ranked. A quality remark is coaching. |
| An account limit interrupted one run; the same session resumed. | Ranked with a footnote. Its cost is not measurable. |
| A usage limit stopped the scorers. All reports were rescored on one other model. | One scorer model for the whole field. |
| Two reports of one model at two settings were 30 percent the same, with no shared prose line. | The shared-prose test and the operator's recorded ruling (v0.2). |
| Effort was not recorded for two contestants, and usage was captured cleanly for one pair only. | Effort is required in the config and usage readings are required on every run (v0.2). |

## What is not here, and why

The campaign report (`STREAM_ONE_CR-BENCH-03_REPORT.pdf`, 12 pages) is not in the Hub. It names the private specimens, lists their open defect families, and shows billing figures. The Director holds it privately. The leaderboard is left out of this summary on purpose: one run per model is not a general ranking.

The lessons the Factory kept are in `BENCHMARKING_PLAYBOOK.md`, section 16.
