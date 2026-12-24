# REGRESSION_PLAN — `<<MODULE_ID>>`

> TEMPLATE SET v0.4 — SET v0.3 ACCEPTED BY THE QA LEAD WITH EXACT AMENDMENTS (2026-10-14), AMENDMENTS ARCHITECT-VERIFIED; v0.4 ADDITIONS APPROVED BY THE DIRECTOR AT GATE 2 OF DOCSET SYNC SYNC_2026-12-24, NOT REVIEWED BY THE QA LEAD; INSTALLED BY DOCSET SYNC. Template `QAM/REGRESSION/REGRESSION_PLAN.md` v0.4 (<EXECUTION-DATE>), new in set v0.4, from `QAM_PLAYBOOK.md` §8 (the regression component) and `QA_PLAYBOOK.md` §19 (Regression Doctrine). Owner: QA Executor drafts in Q1; QA Lead amends and approves it together with `QAM_TEST_PLAN.md`. Read-only for the Engineer.

This plan says what existing behavior this module must not break, and how that will be proven. New functionality must work; existing functionality must remain protected. The application owns its durable automated tests. This QAM owns the regression plan, the coverage mapping, the execution evidence and the certification disposition. Do not copy the application's test suite into this folder: name the suites and point to them.

| Field | Value |
|---|---|
| Plan status | `DRAFT (Q1)` → `AMENDED PER QA LEAD` → `BOUND` (approved with the test plan; SHA-256 recorded in `QAM_APPROVAL.md`) |
| Drafted by / at | `<<QA Executor seat>>` / `<<YYYY-MM-DD HH:MM TZ>>` |
| Candidate the plan was drafted against | `<<full SHA, or PENDING>>` |
| Kind of project | `<<existing application with suites>>` / `<<new project with no existing suite — §9 applies>>` |

## 1. Existing functionality requiring preservation

What worked before this module and must still work after it. Start from the contract's preserved-behavior and protected-path statements; add what recon found.

| # | Existing feature or workflow | Why it must be preserved (contract clause, ruling or recon finding) | Critical workflow? |
|---|---|---|---|
| 1 | `<<…>>` | `<<…>>` | `<<Y / N>>` |

## 2. Impacted systems and dependencies

What this module's changes touch, directly or through a dependency. Include other applications where the change crosses an application boundary.

| Changed area (from the Engineer's change inventory) | Systems, services, data and applications that depend on it | Regression risk |
|---|---|---|
| `<<…>>` | `<<…>>` | `<<…>>` |

Cross-application regression: `<<which other application(s), and which of their workflows are in scope / none — reason>>`.

## 3. Critical workflows

Workflows protected in every module, even where the immediate change appears unrelated.

| # | Critical workflow | Role(s) | How it is checked (automated suite · manual procedure) |
|---|---|---|---|
| 1 | `<<…>>` | `<<…>>` | `<<…>>` |

## 4. Existing automated test suites

Every applicable required existing suite is run. The suites live in the application; this table names them.

| Suite | Owner (application · path) | Command (working dir) | Required for this module? | If not required: justified exclusion |
|---|---|---|---|---|
| `<<…>>` | `<<…>>` | `<<…>>` | `<<Y / N>>` | `<<…>>` |

## 5. Required manual regression checks

| # | Check | Procedure (one action set per row) | Expected result | Who performs it |
|---|---|---|---|---|
| 1 | `<<…>>` | `<<…>>` | `<<…>>` | `<<QA Executor / Director walkthrough>>` |

## 6. Relevant historical defects

Previously confirmed defects whose regression protection must stay in place, and whether a durable test already guards each one.

| Defect (finding ID · module) | What went wrong | Durable regression test (application path) or manual check | Still guarded? |
|---|---|---|---|
| `<<…>>` | `<<…>>` | `<<…>>` | `<<Y / N — reason>>` |

## 7. Test environment and prerequisites

| Item | Value |
|---|---|
| Target and how it is resolved (the same approved QA target as `QAM_ENTRY.md` §4) | `<<…>>` |
| Build mode | `<<production builds from the bound candidate>>` |
| Fixtures, roles and data needed | `<<…>>` |
| Permitted effects (within the module's effects limits) | `<<…>>` |
| Prerequisites only the Director can supply | `<<… / none>>` |

## 8. Execution responsibilities

| Activity | Seat |
|---|---|
| Draft this plan and the matrix | QA Executor (Q1) |
| Approve, amend, bind | QA Lead (with the test plan) |
| Run the required suites and manual checks; record results | QA Executor (Q2; again at Q4 after a repair) |
| Manual checks that need human judgment | Director, inside the Q2 walkthrough |
| Add or repair durable tests in the application | Engineer, under a ruled repair or the module's own scope |
| Final regression disposition | QA Lead (in the certificate) |

## 9. Required coverage and justified exclusions

| Coverage required | Covered by (matrix IDs) | Not covered — reason, owner and where it is disclosed |
|---|---|---|
| `<<…>>` | `<<R-…>>` | `<<… / none>>` |

Unavailable coverage is disclosed here, never left blank. A new project with no existing suite still records its baseline: what exists today, what was checked by hand, and what coverage this module adds.

Baseline for a new project (only if the "Kind of project" field says so): `<<what exists · what was checked · what this module adds>>`.

## 10. Amendments (QA Lead)

| # | Exact edit (before → after) | Supplied by / date | Applied by / date |
|---|---|---|---|
| none | | | |
