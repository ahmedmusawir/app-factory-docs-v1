# QAM_TEST_PLAN — `<<MODULE_ID>>`

> TEMPLATE SET v0.4 — SET v0.3 ACCEPTED BY THE QA LEAD WITH EXACT AMENDMENTS (2026-10-14), AMENDMENTS ARCHITECT-VERIFIED; v0.4 ADDITIONS APPROVED BY THE DIRECTOR AT GATE 2 OF DOCSET SYNC SYNC_2026-12-24, NOT REVIEWED BY THE QA LEAD; INSTALLED BY DOCSET SYNC. Template `QAM/QAM_TEST_PLAN.md` v0.3-draft (2026-10-14), from `QAM_PLAYBOOK_v1_0.md` §8 (drafting), §9 (approval and exact amendments), §10 (execution order), §11 (retest scope), §12 (browser matrix). **Owner: QA Executor drafts independently in Q1; the QA Lead amends and approves.** The approval itself is recorded in `QAM_APPROVAL.md`, a separate file, so this plan's hash is not self-referential. Plan edits never modify the frozen contract (RUL-04). Set v0.4 (2026-12-24) adds three plan-level prompts under §2, a regression pointer in §3, §9 (effects envelope) and §10 (Director walkthrough), and replaces the stop-conditions line in §5.

| Field | Value |
|---|---|
| Plan status | `DRAFT (Q1)` → `AMENDED PER QA LEAD` → `BOUND` (SHA-256 recorded in `QAM_APPROVAL.md`) |
| Drafted by / at | `<<QA Executor seat>>` / `<<YYYY-MM-DD HH:MM TZ>>` |
| Inputs | contract `<<version/hash>>` + rulings `<<IDs>>`; `QAM_RISK_REQUIREMENTS.md` (standing `<<ver>>` + module section); source; `QAM_RECON_REPORT.md` attempt `<<n>>`; Engineer claims (`QAM_MANIFEST.md`, `HANDOFFS/ENGINEERING_HANDOFF.md`) |
| Candidate the plan binds to | `<<CANDIDATE_SHA>>` (from recon §1) |
| Target / environment identity | `<<…>>` |
| Amendment record | §8 (exact edits the QA Lead supplied; diff preserved) |
| One-shot design (mandatory) | This plan is written so that Q2 runs in one shot: every prerequisite is settled in Q1, the tests are in an order that needs no permission between groups, and a failed check is recorded while the remaining safe checks continue. The QA Lead confirms this in `QAM_APPROVAL.md` §2 |

## 1. Scope and applicability

| AC | In scope | Test ID(s) | If not testable: applicability ruling needed from |
|---|---|---|---|
| `<<AC-nnn>>` | `<<Y/N>>` | `<<T-nn>>` | `<<Architect / Director>>` |

Every AC has a test or a separately authorized applicability ruling. Items that cannot yet be tested are listed in §6.

## 2. Tests (risk / dependency order)

| Test ID | AC(s) | Objective | Independently derived expected result (source of the reference) | Procedure (command · working dir / steps) | Negative control | Evidence to capture | Depends on | Human check? |
|---|---|---|---|---|---|---|---|---|
| T-01 | `<<…>>` | `<<…>>` | `<<value — derived from: spec / source / registry / own build>>` | `<<…>>` | `<<…>>` | `evidence/<<area>>/<<file>>` | — | `<<N / Y: what, when>>` |

Where this plan tests a timer, deadline or grace period with a simulated clock, it includes at least one case with no simulated clock, so a test-clock effect can be told from a real defect on the first pass: `<<Test ID(s) / n/a — no simulated clock used>>`.

This plan groups checks by external dependency: `<<group — its external dependency, or none — Test IDs>>`.

Director touches expected, how many and when: `<<…>>`.

## 3. Required board and regression scope

| Suite / check | Command (working dir) | Why required | Evidence |
|---|---|---|---|
| `<<type check / lint / unit / build>>` | `<<…>>` | `<<…>>` | `evidence/board/` |
| Regression suite `<<name>>` | `<<…>>` | `<<nearest regressions to the changed behavior>>` | `evidence/regression/` |

The regression row above names the required suite. What this module must protect, how each item is covered and what happened are in `REGRESSION/REGRESSION_PLAN.md`, `REGRESSION/REGRESSION_MATRIX.md` and `REGRESSION/REGRESSION_RESULTS.md`. The plan and the matrix are approved together with this plan.

Fresh-build evidence comes from a QA-controlled build when a claim depends on compilation. Still-valid Q1 instrument evidence may be reused with provenance; setup is repeated when reproducibility, changed inputs or this plan require it.

## 4. Browser / API / data coverage matrix (if applicable)

| Role | Route / workflow | Data / filter state | Viewport | Theme | Checks (rendered behavior, effective theme, keyboard/focus, errors, loading/stale/rejection, access denial) | Test ID |
|---|---|---|---|---|---|---|
| `<<…>>` | `<<…>>` | `<<…>>` | `<<…>>` | `<<…>>` | `<<…>>` | `<<…>>` |

Reductions and why: `<<…>>`. Sign-in strategy: one in-memory authenticated context per role where safe; roles and tenants separated; actual sign-in counts recorded. Credential handling per `QAM_RISK_REQUIREMENTS.md` SR-5.

## 5. Stop conditions for execution

The `STOP-*` table in `QAM_PLAYBOOK` §11 applies. Module-specific triggers, each named as an instance of one of the eight stop types: `<<…>>`. A product FAIL, of any severity, is recorded as a finding and unaffected checks continue.

## 6. Cannot yet be tested

| AC / area | Reason | Enabler | Owner |
|---|---|---|---|
| `<<…>>` | `<<…>>` | `<<…>>` | `<<…>>` |

## 7. Conditional Q4 retest scope (filled only if a repair is ruled; drafted by the Executor after the Director's repair commit exists, approved by the QA Lead in `QAM_APPROVAL.md` §4; executed only in state `RELEASED FOR Q4`)

| Repair ruling ID | Repair diff (paths) | Affected ACs | Full required regression suite | Carried-forward evidence (with original SHA / attempt) | Live validation reserved for the final candidate |
|---|---|---|---|---|---|
| NOT RECORDED | | | | | |

## 8. Amendments (QA Lead)

| # | Exact edit (before → after) | Supplied by / date | Applied by / date | Material? (material new tests or interpretation changes return to the QA Lead) |
|---|---|---|---|---|
| none | | | | |

## 9. Effects envelope (only if the plan has live effects)

The plan estimates each limit from the count of live scenarios, doubles it, and reserves cleanup separately.

| Limit | Count of live scenarios | Estimate | Ceiling proposed (estimate doubled) | Cleanup reserve (separate) |
|---|---|---|---|---|
| `<<limit>>` | `<<n>>` | `<<n>>` | `<<n>>` | `<<n>>` |

Every budget amendment lists every limit in the envelope with used, remaining and needed, including the campaign time window.

## 10. Director walkthrough (mandatory; within Q2, before certification)

Risk-based and bounded by the QA Lead. The checks below need human judgment; repeatable checks stay automated. Expected effort for the Director: `<<minutes>>`, in one grouped session, planned for `<<when in Q2>>`.

| # | Check that needs human judgment | Prepared instruction (one plain action) | Expected result | Fixtures and permitted effects | Sanitized evidence to keep |
|---|---|---|---|---|---|
| W-01 | `<<…>>` | `<<…>>` | `<<…>>` | `<<…>>` | `<<…>>` |

Technical verification alone does not constitute business validation. Automated fixture authentication is not proof of the normal sign-in, email or handoff paths.

*TEMPLATE SET v0.4 — SET v0.3 ACCEPTED BY THE QA LEAD WITH EXACT AMENDMENTS (2026-10-14), AMENDMENTS ARCHITECT-VERIFIED; v0.4 ADDITIONS APPROVED BY THE DIRECTOR AT GATE 2 OF DOCSET SYNC SYNC_2026-12-24, NOT REVIEWED BY THE QA LEAD; INSTALLED BY DOCSET SYNC.*
