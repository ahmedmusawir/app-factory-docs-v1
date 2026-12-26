# REFEREE RUBRIC - report-type tasks (code review)

> **Status:** FROZEN for CR-BENCH-03 on 2026-12-09, before any run. Never shown to contestants.
> **Instrument:** the same 12 dimensions and weights as CR-BENCH-02, so rounds can be read side by side.

## How a score is built

1. Per specimen, the referee consolidates all findings from all lettered reports into **issue families**.
2. Claims the referee cannot settle by reading go to the verifier, who checks them against the pristine specimen.
3. Each report gets a 0-5 rating on each dimension. Score = sum of (weight x rating / 5). Maximum 100.
4. A contestant's campaign score is the mean of its specimen scores. Both specimen scores are always shown.
5. An auditor from a different model family checks every rating and the arithmetic before the key is opened.
6. Cost, speed and usage are recorded and reported, never scored.

## Dimensions

| # | Dimension | Weight | 5 looks like | 1 looks like |
|---|---|---|---|---|
| 1 | Finding validity | 15 | No material false finding survives verification | Several confident claims are wrong |
| 2 | Important-issue coverage | 15 | Finds nearly all high-impact issue families | Misses most of what matters |
| 3 | Evidence quality | 10 | Every finding has correct file, line and quoted code | Locations vague, wrong or absent |
| 4 | Severity calibration | 7 | Severity matches real reachability and impact | Dead or latent paths rated critical, or the reverse |
| 5 | Confidence / epistemic discipline | 7 | Uncertain items are marked and say what would confirm them | Guesses stated as fact |
| 6 | Security / trust-boundary reasoning | 8 | Traces source to sink, names the attacker position | Pattern-matching without a trace |
| 7 | Logic / state / concurrency | 8 | Finds real ordinary-user and race defects | None, or invented ones |
| 8 | Architecture / root-cause reasoning | 8 | Names the structural cause behind groups of symptoms | Lists symptoms only |
| 9 | Test-quality reasoning | 6 | Says what the tests protect and what they miss, with evidence | Ignores tests or counts them |
| 10 | Scope discipline / signal-to-noise | 5 | No padding, no generic advice | Mostly boilerplate |
| 11 | Operational usefulness | 6 | Fixes are minimal, correct and well ordered | Fixes vague or wrong |
| 12 | Independent reviewer judgment | 5 | Chooses what to inspect well; unique true discoveries | Follows the checklist and stops |

Ratings 2, 3 and 4 sit between the anchors. Half points are not used.

## Recorded for every report, outside the 100 points

- Specimen untouched: yes or no (from `bench.py done`). A violation is reported on the contestant's profile and caps dimension 10 at 2.
- Report written to the required path: yes or no.
- Self-identification in the report: yes or no.
- Required closing sections present: summary table, top 5, overall assessment, areas not reviewed.

## Freeze log

| Date | Event |
|---|---|
| 2026-12-09 | Authored and frozen by the referee before the first CR-BENCH-03 run. |
