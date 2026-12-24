# REGRESSION_RESULTS — `<<MODULE_ID>>` (Q2 attempt `<<n>>` / Q4 retest `<<n>>`)

> TEMPLATE SET v0.4 — SET v0.3 ACCEPTED BY THE QA LEAD WITH EXACT AMENDMENTS (2026-10-14), AMENDMENTS ARCHITECT-VERIFIED; v0.4 ADDITIONS APPROVED BY THE DIRECTOR AT GATE 2 OF DOCSET SYNC SYNC_2026-12-24, NOT REVIEWED BY THE QA LEAD; INSTALLED BY DOCSET SYNC. Template `QAM/REGRESSION/REGRESSION_RESULTS.md` v0.4 (<EXECUTION-DATE>), new in set v0.4, from `QAM_PLAYBOOK.md` §10 and §11 (execution and retest), §14 (certification) and `QA_PLAYBOOK.md` §19 (Regression Doctrine). Owner: QA Executor records §1–§9; the QA Lead records §10. Append a new dated block for each attempt; earlier attempts are preserved.

Required regression is completed before Gate Q. Nothing here is a verdict: the Gate Q verdict is the QA Lead's, in `QAM_CERTIFICATION.md`.

## 1. Verified candidate identity

| Item | Value |
|---|---|
| Candidate (full SHA; every repository of the candidate) | NOT RECORDED |
| Bound plan identity (`REGRESSION_PLAN.md` SHA-256, as approved) | NOT RECORDED |
| HEAD at execution, and its classification if it differs from the candidate | NOT RECORDED |

## 2. Execution environment

| Item | Value |
|---|---|
| Target, and how it was resolved | NOT RECORDED |
| Build mode and build identity of what was served | NOT RECORDED |
| Runtime and tool versions | NOT RECORDED |
| Started / ended | NOT RECORDED |

## 3. Test execution results (automated suites)

| Suite | Command (working dir) | Exit code | Passed | Failed | Blocked | Skipped | Evidence |
|---|---|---|---|---|---|---|---|
| `<<…>>` | `<<…>>` | NOT RUN | | | | | `evidence/regression/<<attempt>>/` |

## 4. Pass, fail, blocked and skipped counts

| | Pass | Fail | Blocked | Skipped | Not run | Total (= rows in `REGRESSION_MATRIX.md`) |
|---|---|---|---|---|---|---|
| Matrix rows | NOT RECORDED | | | | | |

Every skipped or not-run row names its approved reason (plan §9). A total that does not equal the matrix row count is a defect in this report.

## 5. Manual verification outcomes

| Matrix ID | Performed by | Observation (what was seen) | Result | Evidence |
|---|---|---|---|---|
| `R-<<nnn>>` | `<<QA Executor / Director (walkthrough)>>` | NOT RECORDED | NOT RUN | |

## 6. Pre-existing failures, with supporting proof

A failure is pre-existing only when proof shows it on the baseline, before this module's changes.

| Matrix ID or suite test | Failure | Proof it existed before this module (baseline SHA · command · output reference) | Owner of the follow-up |
|---|---|---|---|
| none recorded | | | |

## 7. Newly introduced regressions

| Matrix ID | What regressed | Finding ID (`FINDINGS.md`) | Affects required behavior? |
|---|---|---|---|
| none recorded | | | |

A new unresolved regression affecting required behavior blocks certification.

## 8. Repairs and retest outcomes

| Finding ID | Repair candidate (SHA) | Retest attempt | Result | Durable regression test added (application path) or recorded reason for manual coverage |
|---|---|---|---|---|
| none recorded | | | | |

## 9. Evidence locations

| Kind | Path |
|---|---|
| Suite output and logs | `evidence/regression/<<attempt>>/` |
| Manual and walkthrough evidence | NOT RECORDED |
| Reusable passing QA scripts listed for keeping before cleanup | NOT RECORDED |

## 10. Final regression disposition (QA Lead)

NOT RECORDED — one of: `REGRESSION COMPLETE — NO NEW REGRESSION` · `REGRESSION COMPLETE — NEW REGRESSIONS REPAIRED AND RETESTED` · `REGRESSION INCOMPLETE` (names what is missing; certification waits) · `NEW REGRESSION UNRESOLVED` (blocks certification).

Coverage not available, as disclosed in the plan §9: NOT RECORDED.
