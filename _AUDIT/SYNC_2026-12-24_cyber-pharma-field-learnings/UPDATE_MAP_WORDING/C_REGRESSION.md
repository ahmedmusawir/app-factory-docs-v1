# Touch-list rows — mandatory regression (ruling SA-2) and the walkthrough record (ruling SA-1)

> Part of the UPDATE MAP for `SYNC_2026-12-24_cyber-pharma-field-learnings` (map §C). Authored by Claudy after the Gate 2 policy rulings (`GATE2_POLICY_RULINGS_2026-12-24.md`). Placements verified against `bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a`.
> **Marking:** `R` = DIRECTOR-RULED (the Director's own words from the ruling) · `REF` = REFERENCE-VERBATIM (the Architect's DC-002 wording, admitted by ruling SA-2) · `E` = ENGINEER-PROPOSED (approve or strike).
> **Intake ID:** IN-2026-12-24-111 (regression; minted by ruling SA-2). Walkthrough rows carry IN-2026-12-24-110 (ruling SA-1).

## 0. Final structure and rationale (ruling SA-2: "Present the final proposed structure and rationale")

**What exists today (verified at BASE, as the ruling requires).**

| Existing piece | Where | What it provides |
|---|---|---|
| Regression Doctrine | `QA_PLAYBOOK.md` §19 (heading L1147; rules L1151–L1162) | Ten rules: defects earn protection, full required regression before Gate Q, flaky tests are defects, assertions never weakened, pre-existing failures proven and separated |
| Gate Q check | `QA_PLAYBOOK.md:710` | "Full required regression suite passes." |
| QA plan template | `QA_PLAYBOOK.md:1238` | "## 8. Regression Scope — Existing behaviors that must remain green." |
| Test layers and the manual smoke "Regression Spot-Check" | `TESTING_PLAYBOOK.md` Principle 1.1 (L106); L541 | The four test layers; a spot-check block in the manual smoke test |
| Plan rule | `QAM_PLAYBOOK.md:141` | Each plan must "Specify … regression scope" |
| Retest rule | `QAM_PLAYBOOK.md:188` | "Retest covers the repair diff, affected ACs and the full required regression suite." |
| Standing requirement SR-11 (locked) | `_templates/QAM/QAM_RISK_REQUIREMENTS.md:32` | "Regression scope: required regression suite named by the plan; carried-forward evidence shows its applicability and original SHA/attempt" |
| One row in the test plan | `_templates/QAM/QAM_TEST_PLAN.md:28–33` | "## 3. Required board and regression scope" with a single "Regression suite" row |
| Evidence lane | `_templates/QAM/evidence/README.md:14` | `evidence/regression/<attempt>/` |

**Finding.** The doctrine exists and is sound. What is missing is a place where a module writes down what it must protect, how each protected item is covered, and what happened. Today that is one table row and an evidence folder. No existing artifact is equivalent to a plan, a coverage matrix or a results record.

**Proposed structure — the Director's, adopted as proposed:**

```
QAM/
    REGRESSION/
        REGRESSION_PLAN.md       drafted by the QA Executor in Q1; approved by the QA Lead with the test plan
        REGRESSION_MATRIX.md     one row per protected feature or workflow; status filled in Q2 and Q4
        REGRESSION_RESULTS.md    what ran, on which candidate, with what outcome; final disposition by the QA Lead
```

**Why three files in their own folder, and not an extension of existing files.** They mirror the set's existing rhythm — plan (`QAM_TEST_PLAN.md`), matrix (`AC_EVIDENCE_MATRIX.md`), report (`QAM_EXECUTION_REPORT.md`) — so no new habit is needed. Regression is about behavior the module did NOT set out to change, so it does not fit a matrix keyed by this module's acceptance criteria. A separate folder lets the next module start from the last one's matrix, which is how coverage compounds.

**What is extended, not duplicated.**

- The test plan's existing regression row stays and gains one pointer sentence (Row TPL-12b).
- Evidence stays in the existing `evidence/regression/<attempt>/` lane. No new evidence folder.
- SR-11 is untouched: "required regression suite named by the plan" is exactly what the regression plan's §4 does.
- `QA_PLAYBOOK.md` §19 remains the doctrine. `QAM_PLAYBOOK.md` operationalizes it. No Regression Playbook is created.
- The application's test suite is named and pointed to, never copied into the QAM.

**Reconciliation with DC-002** (ruling: "If DC-002 contains additional requirements, reconcile them explicitly").

| DC-002 sentence (Architect's proposed wording) | Covered by the ruling? | Where it lands |
|---|---|---|
| "Every code-bearing module QAM shall identify applicable persistent core regression, change-specific regression and the required human walkthrough." | Yes — plan §3 (critical workflows = core), §2 (impacted = change-specific); walkthrough by SA-1 | Row QAM-R2; Row QAM-S1 |
| "Q1 shall map changes and dependency risks to coverage and record gaps, justified evidence reuse and exclusions for QA Lead approval." | Yes, except "justified evidence reuse" — ADDITIONAL | Row QAM-R2, one sentence marked `REF` |
| "Q2 shall execute the approved coverage against the bound candidate and target, preserving failures and separate human evidence." | Yes | Row QAM-R3 |
| "Accepted defects shall receive an appropriate regression check or a documented reason for manual coverage." | Yes ("whenever practical"); DC-002 adds "or a documented reason" — ADDITIONAL | Row QAM-R4, marked `REF` |
| "Required flaky or blocked tests shall not silently become passing evidence." | Partly ("never silently remove or skip failing tests") — ADDITIONAL for flaky and blocked | Row QAM-R2, principle list, marked `REF` |
| "Durable test assets, fixtures, credentials, provider effects and ownership shall be governed explicitly." | ADDITIONAL | Row QAM-R2, one sentence marked `REF` |
| "Gate Q and deployed Gate D remain distinct." | Already live (`QAM_PLAYBOOK.md:222`) | no text |
| QA Lead's strategy of 24 November (tiers, a target register, timing goals) | Product strategy, with provisional estimates the source itself calls "not measured results" | NOT landed (ruling K-07) |
| Module ruling AM-17: "reusable passing scripts listed for keeping before cleanup" | ADDITIONAL | Row QAM-R2 last sentence; `REGRESSION_RESULTS.md` §9 |

---

## Part 1 — QAM_PLAYBOOK rows

### Row QAM-R1 — §5: the regression component in the package table

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** `03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md` L76, under `## 5. Package structure and ownership` (heading L59)
- **Anchor (exact, L76):** "| `QAM/QAM_EXECUTION_REPORT.md` and `AC_EVIDENCE_MATRIX.md` | Executor measurements and per-AC evidence |"
- **Operation:** APPEND-TABLE-ROW (one row directly below L76)

<<<BEGIN
| `QAM/REGRESSION/REGRESSION_PLAN.md`, `REGRESSION_MATRIX.md` and `REGRESSION_RESULTS.md` | The regression component: Executor drafts the plan and matrix in Q1, QA Lead approves them with the test plan, Executor records results in Q2 and Q4 |
END>>>

- **Span marking:** `E` (states the structure the Director proposed).

### Row QAM-R2 — §8: the regression component

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** L141 area, under `## 8. Shot 1 — Q1 recon and test plan` (heading L124) — directly after the "effects envelope" sub-section of Row QAM-09 and before live L143 ("Return one Q1 ZIP …"). If Row QAM-09 is struck, directly after Row QAM-08's list; if both are struck, after L141.
- **Anchor (exact, end of L141):** "Identify what cannot yet be tested."
- **Operation:** INSERT-AFTER (new sub-heading, three paragraphs, a list, one paragraph)

<<<BEGIN
### The regression component

Regression verification is mandatory within every QAM. Every QAM contains a dedicated regression component, `QAM/REGRESSION/`, with three files: `REGRESSION_PLAN.md`, `REGRESSION_MATRIX.md` and `REGRESSION_RESULTS.md`. It puts the Regression Doctrine of `QA_PLAYBOOK.md` §19 and the test layers of `TESTING_PLAYBOOK.md` into practice; it does not restate them.

The application owns its durable automated tests. The QAM owns the regression plan, coverage mapping, execution evidence and certification disposition. Do not duplicate the application's entire automated test suite inside each QAM. Regression coverage must compound as the application grows across successive modules.

In Q1 the Executor drafts the regression plan and matrix with the test plan, and the QA Lead approves them together. The plan defines the existing functionality requiring preservation, the impacted systems and dependencies, the critical workflows, the existing automated test suites, the required manual regression checks, the relevant historical defects, the test environment and prerequisites, the execution responsibilities, and the required coverage with justified exclusions. The matrix gives traceable coverage: a regression identifier, the existing feature or workflow, its risk and impact, the test method, the expected result, the associated automated test or manual procedure, an evidence reference, and a status and disposition. Evidence reused from an earlier run is justified in the plan, with its original candidate.

These principles are mandatory:

- New functionality must work.
- Existing functionality must remain protected.
- Run all applicable required existing test suites.
- Protect critical workflows even where the immediate change appears unrelated.
- Include cross-application regression where relevant.
- Preserve regression protection for previously confirmed defects whenever practical.
- Add durable regression tests for newly discovered defects whenever practical.
- Never weaken assertions merely to obtain a pass.
- Never silently remove or skip failing tests.
- Required flaky or blocked tests shall not silently become passing evidence.
- Separate proven pre-existing failures from newly introduced regressions.
- Unavailable coverage must be disclosed.
- An empty regression matrix is not evidence of successful regression testing.
- A new project with no existing suite must still document its baseline and applicable coverage.

Durable test assets, fixtures, credentials, provider effects and ownership shall be governed explicitly. Reusable passing QA scripts are listed for keeping before cleanup, so the next module can start from them.
END>>>

- **Span marking:** sub-heading `E`. Paragraph 1: sentence 1 `R` ("Regression verification is mandatory within every future QAM", with "future" dropped because the playbook already says which modules it governs, L16); sentence 2 `R` ("Every QAM must contain a dedicated regression component" + the proposed structure) recast — `E`; sentence 3 `E` (implements "Use the existing QA_PLAYBOOK regression doctrine and TESTING_PLAYBOOK as the governing foundation" and "The QAM_PLAYBOOK must operationalize that doctrine"). Paragraph 2 `R`, four sentences verbatim. Paragraph 3: sentence 1 `E` (who and when, following live §8–§9); sentences 2–3 `R` (the ruling's "Must define" and "Must provide" lists, recast as sentences); sentence 4 `REF`-derived (DC-002 "justified evidence reuse") — `E`. Lead-in "These principles are mandatory:" `R` ("MANDATORY REGRESSION PRINCIPLES"). List: thirteen items `R` verbatim; item 10 ("Required flaky or blocked tests …") `REF` verbatim (DC-002). Last paragraph: sentence 1 `REF` verbatim (DC-002); sentence 2 `REF`-derived (module ruling AM-17: "reusable passing scripts listed for keeping before cleanup") — `E`.
- **Relation to live text:** agrees with `QAM_PLAYBOOK.md:141` ("Specify … regression scope"), `:188` and `QA_PLAYBOOK.md` §19. It adds an obligation: a module without the three files is no longer a conforming pack (Row QAM-R6).
- **Not carried:** the product-level strategy of 24 November (tiers, target register, timing goals).

### Row QAM-R3 — §10: Q2 executes the regression plan

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** L163, under `## 10. Shot 2 — Q2 continuous QA` (heading L155)
- **Anchor (exact, end of L163):** "No self-certification."
- **Operation:** INSERT-AFTER (one paragraph)

<<<BEGIN
Q2 executes the approved regression coverage against the bound candidate and target, preserving failures and separate human evidence, and records the outcome in `REGRESSION/REGRESSION_RESULTS.md`: the verified candidate identity, the execution environment, the results with pass, fail, blocked and skipped counts, manual verification outcomes, pre-existing failures with supporting proof, newly introduced regressions, and the evidence locations.
END>>>

- **Span marking:** "Q2 shall execute the approved coverage against the bound candidate and target, preserving failures and separate human evidence" `REF` (DC-002) with "shall execute" → "executes"; the list after the colon `R` (the ruling's "Must record" list).

### Row QAM-R4 — §11: regression at retest

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** L188, under `## 11. Stops, findings and repairs` — directly after the block of Row QAM-17 (operation A). If that row is struck, directly after L188.
- **Anchor (exact, end of L188):** "Preserve all prior attempts."
- **Operation:** INSERT-AFTER (one paragraph)

<<<BEGIN
A retest reruns the required regression and appends its repairs and retest outcomes to `REGRESSION/REGRESSION_RESULTS.md`. Accepted defects shall receive an appropriate regression check or a documented reason for manual coverage; the durable test belongs to the application, and the matrix gains the row that names it.
END>>>

- **Span marking:** sentence 1 `E` (joins live L188, "the full required regression suite", to the results file; "repairs and retest outcomes" is `R`). Sentence 2 first clause `REF` verbatim (DC-002); second clause `R`-derived ("The application owns its durable automated tests") — `E`.

### Row QAM-R5 — §14: regression and the certificate

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** L222, under `## 14. Cleanup, certification and closeout` — directly after the block of Row QAM-22. If that row is struck, directly after L222.
- **Anchor (exact, end of L222):** "Product Gate Q, pilot-process evaluation, cleanup acceptance and Gate D remain separate claims."
- **Operation:** INSERT-AFTER (one paragraph)

<<<BEGIN
Required regression must be completed before Gate Q. New unresolved regressions affecting required behavior block certification. The certificate states the final regression disposition from `REGRESSION/REGRESSION_RESULTS.md`.
END>>>

- **Span marking:** sentences 1–2 `R` verbatim. Sentence 3 `R`-derived ("Final regression disposition"; "The QAM owns … certification disposition") — `E`.
- **Relation to live text:** agrees with `QA_PLAYBOOK.md:1155` ("full required regression runs before Gate Q") and `:659` (FAIL: "a regression is introduced"). The five verdicts are unchanged.

### Row QAM-R6 — §18: a conforming pack carries both

- **Contributing IDs:** IN-2026-12-24-111, IN-2026-12-24-110
- **Placement:** L255, under `## 18. Definition of a conforming module pack` (heading L253)
- **Anchor (exact, end of L255):** "and the Director never has to assemble an ad hoc QA package."
- **Operation:** INSERT-AFTER (one sentence, same paragraph)

<<<BEGIN
 A conforming pack also carries the regression component (`QAM/REGRESSION/`, §8) and a planned human walkthrough within Q2 (§10).
END>>>

- **Span marking:** `E` (consequence of rulings SA-1 and SA-2 for the definition).

---

## Part 2 — pointers in other canonical documents (ruling: "appropriate cross-references and consistency across QAM, QA, Testing, Engineering, Architecture, Handoff and other genuinely impacted doctrine")

### Row QA-07 — QA_PLAYBOOK §19: the regression component

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** `03_BUILD_METHODOLOGY/QA_PLAYBOOK.md` L1166, under `# 19. Regression Doctrine` (heading L1147), end of section, before the `---` at L1168
- **Anchor (exact, L1166):** "Not merely larger."
- **Operation:** INSERT-AFTER (one paragraph)

<<<BEGIN
Every module's QAM carries a dedicated regression component — a plan, a coverage matrix and results (`QAM_PLAYBOOK.md` §8). The application owns its durable automated tests. The QAM owns the regression plan, coverage mapping, execution evidence and certification disposition. An empty regression matrix is not evidence of successful regression testing. A new project with no existing suite must still document its baseline and applicable coverage. New unresolved regressions affecting required behavior block certification.
END>>>

- **Span marking:** sentence 1 `E` (pointer). Sentences 2–6 `R` verbatim.
- **Relation to live text:** the ten existing rules (L1151–L1162) are unchanged; none is repeated.

### Row TEST-02 — TESTING_PLAYBOOK: who owns what

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** `03_BUILD_METHODOLOGY/TESTING_PLAYBOOK.md` L621, end of `## 3.2 Tests that pass for the wrong reason` — directly after the block of Row TEST-01. If that row is struck, directly after L621.
- **Anchor (exact, L621):** "If a test needed a paragraph to explain what it doesn't cover, it's probably weak by design."
- **Operation:** INSERT-AFTER (one paragraph)

<<<BEGIN
**Regression across modules.** The application owns its durable automated tests; they live with the code and grow with it. Each module's QAM owns the regression plan, the coverage mapping and the execution evidence, and names these suites without copying them (`QAM_PLAYBOOK.md` §8). A defect found in QA earns a durable test here whenever practical.
END>>>

- **Span marking:** lead-in `E`. Sentence 1 first clause `R`; "they live with the code and grow with it" `E`. Sentence 2 `R`-derived — `E`. Sentence 3 `R`-derived ("Add durable regression tests for newly discovered defects whenever practical") — `E`.

### Row ENG-03 — ENGINEER_PLAYBOOK §17: the Engineer's part

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** `02_PIPELINE_AGENTS/ENGINEER_PLAYBOOK.md` L1385, under `## 17. Handoff Protocol to Operations` (heading L1381) — directly after the block of Row ENG-02. If that row is struck, after Row ENG-01; if both are struck, after L1385.
- **Operation:** INSERT-AFTER (one paragraph)

<<<BEGIN
**Regression.** The engineering handoff names the existing automated suites and the command that runs each one, so QA can build the module's regression plan (`QAM_PLAYBOOK.md` §8). When the Engineer repairs a defect, the repair adds a durable regression test to the application whenever practical, and never weakens an assertion merely to obtain a pass.
END>>>

- **Span marking:** lead-in `E`. Sentence 1 `E` (the Engineer's input to "Existing automated test suites"). Sentence 2 `R`-derived (two principles) — `E`.

### Row ARCH-03 — ARCHITECT_PLAYBOOK: the contract names what must be preserved

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** `02_PIPELINE_AGENTS/ARCHITECT_PLAYBOOK.md` L56, under `### Core Responsibilities` (heading L46) — directly after the paragraph of Row ARCH-02. If that row is struck, after Row ARCH-01; if both, after L56.
- **Operation:** INSERT-AFTER (one paragraph)

<<<BEGIN
A module contract names the existing functionality that must be preserved, so the module's regression plan can map it (`QAM_PLAYBOOK.md` §8).
END>>>

- **Span marking:** `E` (the Architect's input to "Existing functionality requiring preservation").

### Row RRM-06 — RRM_PLAYBOOK §8: where a repair module's regression lives

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** `03_BUILD_METHODOLOGY/RRM_PLAYBOOK.md` L97, under `## 8. QA Handoff and Verification (the QAM interface)` (heading L91)
- **Anchor (exact, end of L97):** "A closed reviewer session does not invalidate the report or require resuming the same model instance."
- **Operation:** INSERT-AFTER (one sentence, same paragraph)

<<<BEGIN
 The module's regression plan, coverage matrix and results live in `QAM/REGRESSION/` (`QAM_PLAYBOOK.md` §8).
END>>>

- **Span marking:** `E` (pointer). L97 already says "Required regression establishes that protected existing behavior still works."

### Documents checked for regression and NOT changed

| Document | Regression text at BASE | Why no change |
|---|---|---|
| `02_PIPELINE_AGENTS/HANDOFF_PACKAGE_PLAYBOOK.md` | none | Its subject is the design-to-engineering package; regression is not part of it. The ruling's "Handoff" is served by the engineering handoff template (Row TPL-12e). |
| `03_BUILD_METHODOLOGY/BIM_PLAYBOOK.md` (4 mentions), `BUG_FIX_PLAYBOOK.md` (14), `FEAT_PLAYBOOK.md` (2), `FRONTEND_BUILD_PHASE_PLAYBOOK.md` (1) | baseline-first regression; "full required regression suite passed" | Consistent. Every module type instantiates the QAM (`QAM_PLAYBOOK.md:14`), so the component reaches them through it. Stated once. |
| `01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md` (1), `APP_FACTORY_BLUEPRINT.md` (1) | general mentions | Consistent; a constitutional document is not touched without need (D14). |
| `_templates/QAM/QAM_RISK_REQUIREMENTS.md:32` (SR-11) | locked standing requirement | Consistent as written; locked. |
| `_templates/QAM/QAM_ENTRY.md` | read order L56 | The regression files are reached from `QAM_TEST_PLAN.md` §3 (Row TPL-12b); the dispatch table needs no new state. |

---

## Part 3 — template set rows (part of template set v0.4; ruling K-18: "Include the additional regression requirements … within the same coordinated template revision")

**Three NEW template files** — full text in `PROPOSED_CONTENT/03_BUILD_METHODOLOGY/_templates/QAM/REGRESSION/`:

| New file | Lands at |
|---|---|
| `REGRESSION_PLAN.md` | `03_BUILD_METHODOLOGY/_templates/QAM/REGRESSION/REGRESSION_PLAN.md` |
| `REGRESSION_MATRIX.md` | `03_BUILD_METHODOLOGY/_templates/QAM/REGRESSION/REGRESSION_MATRIX.md` |
| `REGRESSION_RESULTS.md` | `03_BUILD_METHODOLOGY/_templates/QAM/REGRESSION/REGRESSION_RESULTS.md` |

Set v0.3 has 25 files. Set v0.4 has 28. New files have no archive (nothing is superseded); the 25 files of v0.3 are archived as a set before any is changed.

### Row TPL-12a — `README.md`: the files table

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** `03_BUILD_METHODOLOGY/_templates/QAM/README.md` L41, under `## 2. The files, their owners and when they are written` (heading L25)
- **Anchor (exact, start of L41):** "| `QAM_EXECUTION_REPORT.md` · `AC_EVIDENCE_MATRIX.md` | QA Executor | Q2 (and Q4 retest) | §10 |"
- **Operation:** APPEND-TABLE-ROW (two rows directly below L41)

<<<BEGIN
| `REGRESSION/REGRESSION_PLAN.md` · `REGRESSION/REGRESSION_MATRIX.md` | QA Executor drafts; QA Lead amends and approves with the test plan | Q1 → approval; matrix status in Q2 and Q4 | §8 |
| `REGRESSION/REGRESSION_RESULTS.md` | QA Executor records; QA Lead records the final regression disposition | Q2 (and Q4 retest) | §10, §11, §14 |
END>>>

- **Span marking:** `E`.

### Row TPL-12b — `QAM_TEST_PLAN.md` §3: pointer from the existing regression row

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** `03_BUILD_METHODOLOGY/_templates/QAM/QAM_TEST_PLAN.md` L33, under `## 3. Required board and regression scope` (heading L28)
- **Anchor (exact, L33):** "| Regression suite `<<name>>` | `<<…>>` | `<<nearest regressions to the changed behavior>>` | `evidence/regression/` |"
- **Operation:** INSERT-AFTER (a blank line, then one paragraph, before live L35)

<<<BEGIN

The regression row above names the required suite. What this module must protect, how each item is covered and what happened are in `REGRESSION/REGRESSION_PLAN.md`, `REGRESSION/REGRESSION_MATRIX.md` and `REGRESSION/REGRESSION_RESULTS.md`. The plan and the matrix are approved together with this plan.
END>>>

- **Span marking:** `E`. The existing row is not edited (extend, do not duplicate).

### Row TPL-12c — `QAM_EXECUTION_REPORT.md` §8: regression line

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** `03_BUILD_METHODOLOGY/_templates/QAM/QAM_EXECUTION_REPORT.md` L76, last row of the table under `## 8. Metrics (playbook §17; measured separately)` (heading L65) — below the rows of TPL-10a and TPL-10b if they land
- **Operation:** APPEND-TABLE-ROW

<<<BEGIN
| Regression — counts and outcome are in `REGRESSION/REGRESSION_RESULTS.md` (matrix rows: pass · fail · blocked · skipped · not run) | NOT RECORDED |
END>>>

- **Span marking:** `E`.

### Row TPL-12d — `QAM_CERTIFICATION.md` §2: final regression disposition

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** `03_BUILD_METHODOLOGY/_templates/QAM/QAM_CERTIFICATION.md` L33, under `## 2. Basis` (heading L25) — below the block of Row TPL-06 if it lands
- **Anchor (exact, start of L33):** "Known risk accepted (if `PASS WITH KNOWN RISK`): NOT RECORDED"
- **Operation:** INSERT-AFTER (one line)

<<<BEGIN
Final regression disposition (from `REGRESSION/REGRESSION_RESULTS.md` §10): NOT RECORDED. New unresolved regressions affecting required behavior block certification.
END>>>

- **Span marking:** sentence 1 `E`; sentence 2 `R` verbatim.

### Row TPL-12e — `HANDOFFS/ENGINEERING_HANDOFF.md` §2: the existing suites

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** `03_BUILD_METHODOLOGY/_templates/QAM/HANDOFFS/ENGINEERING_HANDOFF.md` L19, under `## 2. Commands (exact, with working directory)` (heading L15) — after the closing code fence at L19
- **Operation:** INSERT-AFTER (a blank line, then one paragraph and a table)

<<<BEGIN

Existing automated suites, for the module's regression plan (CLAIM — QA runs them itself):

| Suite | Command (working dir) | Result at handoff (CLAIM) | Durable tests added or changed by this module |
|---|---|---|---|
| `<<…>>` | `<<…>>` | `<<…>>` | `<<paths / none>>` |
END>>>

- **Span marking:** `E`.

### Row TPL-12f — `QAM_PACKAGING.md` §3: inclusion list

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** `03_BUILD_METHODOLOGY/_templates/QAM/QAM_PACKAGING.md` L30, in the table under `## 3. Inclusion list (explicit; per phase)` (heading L15)
- **Anchor (exact, L30):** "| `QAM_EXECUTION_REPORT.md`, `AC_EVIDENCE_MATRIX.md`, `FINDINGS.md` | — | ✔ | partial, as safe |"
- **Operation:** APPEND-TABLE-ROW (one row directly below L30)

<<<BEGIN
| `REGRESSION/REGRESSION_PLAN.md`, `REGRESSION/REGRESSION_MATRIX.md` (drafts in Q1; bound in Q2); `REGRESSION/REGRESSION_RESULTS.md` (Q2 / Q4) | ✔ plan and matrix | ✔ | partial, as safe |
END>>>

- **Span marking:** `E`.

### Row TPL-11a — `QAM_TEST_PLAN.md`: the Director walkthrough plan (ruling SA-1)

- **Contributing IDs:** IN-2026-12-24-110
- **Placement:** `03_BUILD_METHODOLOGY/_templates/QAM/QAM_TEST_PLAN.md` L65, after the last row of the table under `## 8. Amendments (QA Lead)` (heading L61) — below the new §9 of Row TPL-03a if it lands; the section number follows (§10 with TPL-03a, §9 without)
- **Operation:** INSERT-AFTER (a blank line, then the block)

<<<BEGIN

## 10. Director walkthrough (mandatory; within Q2, before certification)

Risk-based and bounded by the QA Lead. The checks below need human judgment; repeatable checks stay automated. Expected effort for the Director: `<<minutes>>`, in `<<one session / n sessions>>`, planned for `<<when in Q2>>`.

| # | Check that needs human judgment | Prepared instruction (one plain action) | Expected result | Fixtures and permitted effects | Sanitized evidence to keep |
|---|---|---|---|---|---|
| W-01 | `<<…>>` | `<<…>>` | `<<…>>` | `<<…>>` | `<<…>>` |

Technical verification alone does not constitute business validation. Automated fixture authentication is not proof of the normal sign-in, email or handoff paths.
END>>>

- **Span marking:** heading and lead paragraph `E` (from DC-001: "risk-based", "The QA Lead shall bound the Director's effort, select checks requiring human judgment, and define actions, expected results, fixtures, permitted effects and sanitized evidence"). Table columns `R`/`REF` (ruling SA-1: "QA-prepared walkthrough instructions", "Expected results"; DC-001 list). Last paragraph: sentence 1 `R` verbatim; sentence 2 `REF` (DC-001) with "shall not be represented as" → "is not".

### Row TPL-11b — `QAM_EXECUTION_REPORT.md` §5: the walkthrough record (ruling SA-1)

- **Contributing IDs:** IN-2026-12-24-110
- **Placement:** `03_BUILD_METHODOLOGY/_templates/QAM/QAM_EXECUTION_REPORT.md` L47, under `## 5. Human checks and Director touches (declared beforehand; counted)` (heading L41)
- **Anchor (exact, L47):** "Actual sign-in counts per role: NOT RECORDED."
- **Operation:** INSERT-AFTER (a blank line, then the block)

<<<BEGIN

Director walkthrough record (plan §10). A required check left incomplete stays BLOCKED or PENDING; it is never shown as passed.

| # | Expected result | Director's actual observation (his words; screenshot reference) | Executor's read-only verification (MATCH / MISMATCH) | Finding ID and proposed class | Repair and retest routing |
|---|---|---|---|---|---|
| W-01 | `<<from the plan>>` | NOT RECORDED | NOT RUN | | |

Director's recorded disposition of the walkthrough (source, date): NOT RECORDED.
END>>>

- **Span marking:** lead sentence `REF`-derived (DC-001: "Required human checks left incomplete shall remain BLOCKED or PENDING and shall not be represented as passed") — `E` for the recast. Table columns `R` (ruling SA-1: "Expected results", "Actual Director observations", "Findings classification", "Repair and retest routing"); the Executor column from Row QAM-14. Last line `R` ("Recorded Director disposition").

### Consequences for the set-level rows in `C_QAM_TEMPLATES.md`

- **TPL-R4 (the label):** Variant B is final, as ruling K-18 requires ("Director approval must not be represented as independent QA Lead acceptance. Do not claim QA Lead review until that review actually occurs."). Exact text: `TEMPLATE SET v0.4 — SET v0.3 ACCEPTED BY THE QA LEAD WITH EXACT AMENDMENTS (2026-10-14), AMENDMENTS ARCHITECT-VERIFIED; v0.4 ADDITIONS APPROVED BY THE DIRECTOR AT GATE 2 OF DOCSET SYNC SYNC_2026-12-24, NOT REVIEWED BY THE QA LEAD; INSTALLED BY DOCSET SYNC.` Variants A and C are withdrawn.
- **TPL-R2 (the README's v0.4 line):** the final text is in Row TPL-R2 of `C_QAM_TEMPLATES.md`.
- **TPL-R5 (per-file notes):** the final text for every file is in Row TPL-R5 of `C_QAM_TEMPLATES.md`.
- **§1.2 of `C_QAM_TEMPLATES.md` (credential file outside repositories):** WITHDRAWN. Ruling K-13 rejected the relocation. The five spans and Row QAM-18 do not land, and the locked SR-5 stands as written.

---

## Status under the Director's Gate 2 conditional approval with the Architect's review reply, 2026-12-24 (`GATE2_CONDITIONAL_APPROVAL_2026-12-24.md`)

- **CONFIRMED without change:** every row in this file (QAM-R1 … R6, QA-07, TEST-02, ENG-03, ARCH-03, RRM-06, TPL-12a … f, TPL-11a, TPL-11b) and the three templates. "Mandatory regression is approved for every QAM. Preserve all three regression templates and all approved regression principles. Required incomplete regression prevents Gate Q." The last sentence is already carried by Row QAM-R5: "Required regression must be completed before Gate Q."
- **One consequential correction:** Row TPL-R2's README line now names thirteen changed files, because Rows TPL-14a, TPL-14b and TPL-14i change `QAM_ENTRY.md` and `QAM_STATE.md`. The final text is in Row TPL-R2 of `C_QAM_TEMPLATES.md`.
