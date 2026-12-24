# REGRESSION_MATRIX — `<<MODULE_ID>>`

> TEMPLATE SET v0.4 — SET v0.3 ACCEPTED BY THE QA LEAD WITH EXACT AMENDMENTS (2026-10-14), AMENDMENTS ARCHITECT-VERIFIED; v0.4 ADDITIONS APPROVED BY THE DIRECTOR AT GATE 2 OF DOCSET SYNC SYNC_2026-12-24, NOT REVIEWED BY THE QA LEAD; INSTALLED BY DOCSET SYNC. Template `QAM/REGRESSION/REGRESSION_MATRIX.md` v0.4 (<EXECUTION-DATE>), new in set v0.4, from `QAM_PLAYBOOK.md` §8 (the regression component) and `QA_PLAYBOOK.md` §19 (Regression Doctrine). Owner: QA Executor (rows drafted in Q1 from `REGRESSION_PLAN.md`; Status and Evidence filled in Q2 and Q4). The QA Lead approves the rows with the plan and records the dispositions.

One row for each existing feature or workflow this module must keep working. Every row traces to `REGRESSION_PLAN.md` (its section and row). **An empty matrix is not evidence of successful regression testing:** a module with nothing to protect says so in the plan's §9 and still records its baseline here.

| Regression ID | Existing feature or workflow (plan § and row) | Risk and impact if it breaks | Test method (automated · manual · walkthrough) | Expected result | Associated automated test (application path and test name) or manual procedure (plan §5 row) | Evidence reference | Status | Disposition (QA Lead) |
|---|---|---|---|---|---|---|---|---|
| `R-<<nnn>>` | `<<…>>` | `<<…>>` | `<<…>>` | `<<…>>` | `<<…>>` | `evidence/regression/<<attempt>>/<<file>>` | NOT RUN | NOT RECORDED |

**Status values** (QA Executor's observation): `NOT RUN` · `PASS` · `FAIL` · `BLOCKED` (with the finding or stop that blocks it) · `SKIPPED` (only with a reason approved in the plan's §9 — a failing test is never silently removed or skipped).

**Disposition values** (QA Lead): `PROTECTED` (passed on the bound candidate) · `PRE-EXISTING FAILURE — PROVEN` (with the proof reference in `REGRESSION_RESULTS.md` §6) · `NEW REGRESSION` (with its finding ID in `FINDINGS.md`) · `NOT COVERED — DISCLOSED` (with the plan §9 row).

Rules for this matrix:

- An assertion is never weakened merely to obtain a pass.
- A regression ID, once issued, is not reused for a different feature.
- When a new defect is found and repaired, a row is added for it, naming the durable test that now guards it, or the recorded reason it is covered by hand.
- Coverage compounds: the next module starts its matrix from this one.
