# DRAFT touch-list rows — TESTING_PLAYBOOK
- Path: `03_BUILD_METHODOLOGY/TESTING_PLAYBOOK.md`
- Live header at BASE: `> **Version:** 2.2 · **Date:** 2026-10-18 · **Status:** Active` (line 3)
- Proposed version: 2.2 → 2.3   (pattern seen in its Version History: 1.0 → 2.0 for the one rewrite, then one minor step per sync — 2.0 → 2.1 → 2.2, lines 1627–1630. This change is three pointer sentences, so a minor step.)
- Version History order in this document: newest-last (evidence: 1.0 at line 1627, 2.0 at line 1628, 2.1 at line 1629, 2.2 at line 1630; table header at lines 1625–1626)
- Proposed Version History row (exact text, in the document's own row format; APPEND as the last data row, directly under line 1630):
  `| 2.3 | <EXECUTION-DATE> | Factory DocSet sync (run SYNC_2026-12-24_cyber-pharma-field-learnings): §3.2 gains one short block, "Three related rules stated elsewhere" — one-sentence pointers for provider stand-in fidelity (QA_PLAYBOOK §8), build proof (ENGINEER_PLAYBOOK §17) and independently derived expected values (QAM_PLAYBOOK §8). Pointers only; no existing text changed. Regression across modules: who owns the durable tests and who owns the plan (Director ruling SA-2). IDs: IN-2026-12-24-016 (D-10), IN-2026-12-24-067 (QDC-05), IN-2026-12-24-087 (PDC-04; wording from IN-2026-12-24-051, QDB-11), IN-2026-12-24-111 |`

Lint self-check of the proposed text (by reading): no versioned filename or "<DOC> vX.Y" reference; no retired term; header form unchanged; plain UTF-8 punctuation only.

## Row TEST-01
- Contributing IDs: IN-2026-12-24-016 (D-10, pointer), IN-2026-12-24-067 (QDC-05, pointer), IN-2026-12-24-087 (PDC-04, pointer; the sentence borrows its wording from IN-2026-12-24-051, QDB-11, whose home is `QAM_PLAYBOOK.md` §8)
- Placement: `03_BUILD_METHODOLOGY/TESTING_PLAYBOOK.md`:621 — under heading "## 3.2 Tests that pass for the wrong reason" (heading at line 590); line 621 is the last line of that section, under its sub-heading "### How to detect them proactively" (line 612). The new block lands between line 621 and the next section heading "## 3.3 Source recon catches more than test plan mismatches" (line 623), with one blank line before and after.
- Anchor (exact text at BASE, quoted; the whole of line 621): "If a test needed a paragraph to explain what it doesn't cover, it's probably weak by design."
- Operation: INSERT-AFTER
- Proposed text (exact; everything between the markers lands as written):
<<<BEGIN
### Three related rules stated elsewhere

Three more ways a green result can mislead are ruled in other documents. Each is stated in full in its home.

- **Stand-ins.** A provider stand-in must model the behaviour under test: for example, a Stripe stand-in (Section 4.3) must refuse a repeated idempotency key sent with different parameters, as Stripe does (`QA_PLAYBOOK.md` §8).
- **Build proof.** Green unit tests, typecheck and lint do not prove the build: build proof is the deployment's own build command and the strictest builder available, with both exit codes reported (`ENGINEER_PLAYBOOK.md` §17).
- **Expected amounts.** Any test that asserts an amount records an independently derived expected value before execution, with its inputs (`QAM_PLAYBOOK.md` §8).
END>>>
- Span marking:
  - Sub-heading "### Three related rules stated elsewhere": ENGINEER-PROPOSED (a heading so the block is findable; mirrors the section's existing `###` sub-headings).
  - "Three more ways a green result can mislead are ruled in other documents. Each is stated in full in its home.": ENGINEER-PROPOSED (lead-in; drafting rule 11 requires a sentence before a list).
  - Bold labels "Stand-ins.", "Build proof.", "Calculated values.": ENGINEER-PROPOSED.
  - Bullet 1: "A provider stand-in must model the behaviour under test" is INTAKE-VERBATIM (D-10). "a Stripe stand-in must refuse a repeated idempotency key sent with different parameters, as Stripe does" is INTAKE-VERBATIM (D-10). Joining the two sentences with ": for example," (the intake says ". In particular,"), the bracket "(Section 4.3)" and the pointer bracket are ENGINEER-PROPOSED (two sentences merged into one, to keep the pointer to one sentence).
  - Bullet 2: ENGINEER-PROPOSED (QDC-05 states the rule for Engineering and QA; this sentence turns its account — "tests, typecheck and lint were green while one production builder failed" — into the testing lesson, and reuses the rule's words "the exact build command the deployment uses" and "the strictest builder available" in shortened form).
  - Bullet 3: ENGINEER-PROPOSED (QDB-11's rule is "Any test that asserts an amount records an independently derived expected value before execution, with its inputs."; "an amount" is widened to "a calculated value" on the strength of PDC-04's own note that "the same idea is available to module QA where a calculation is involved").
- Translations flagged (K-07):
  1. "an amount" (QDB-11, a money rule) → "a calculated value" (PDC-04's wider scope). This is a widening; the Operator should confirm it.
  2. "QA's Part A" (QDC-05) is not used here; the full rule and its translation are in the `ENGINEER_PLAYBOOK.md` draft.
  3. "Stripe" is kept as the example. It is a provider name, not Cyber Pharma detail, and this playbook already uses Stripe throughout (for example §4.3, line 1047).
  4. Not landed: D-10's five-layer list and the sentences "No layer stands in for another. Engineering's tests are claims." — their home is `QA_PLAYBOOK.md` §8. Not landed: PDC-04's QA Lead duties (reference, hidden set, wrong-expectation control, planted defects, fixture hashes) — their home is `PROTOTYPING_PLAYBOOK.md`.
  5. Wording kept verbatim but flagged: the intake says "stand-in" and spells "behaviour"; this playbook says "mock" and spells "behavior" (for example line 141).
- Minimal-form note: one block, six lines of prose, at the end of the one section whose subject all three rules share — a result that looks green and is not proof (§3.2; D-10's own evidence is a control that "passed only because its stand-in did not compare parameters"). No existing sentence is touched. The Table of Contents (lines 50–100) lists §3.2 only at the `##` level and needs no change. Each bullet is a pointer of one sentence; the rules themselves live in `QA_PLAYBOOK.md`, `ENGINEER_PLAYBOOK.md` and `QAM_PLAYBOOK.md`.
  - Alternative considered, not proposed: the allocation table says "at the Stripe mock section" for D-10. Putting bullet 1 alone in §4.3 would need a second hunk. Exact alternative anchor if the Operator prefers it: `03_BUILD_METHODOLOGY/TESTING_PLAYBOOK.md`:1061, INSERT-AFTER the paragraph that ends "...the constructor mock works fine — just verbose.", under heading "### Two patterns, one decision" (line 1049) of "## 4.3 Stripe — wrapper-mock vs constructor-mock decision tree" (line 1047). The bracket "(Section 4.3)" in bullet 1 would then be dropped. See Open question 1.

## Existing text on the same subject
| Path:line | Quote | Relation (AGREES / SILENT / CONFLICTS) | Note |
|---|---|---|---|
| `03_BUILD_METHODOLOGY/TESTING_PLAYBOOK.md`:108 | "integration tests mock external services so they can't prove the real integration works" | AGREES | Same direction as D-10 ("No layer stands in for another"). |
| `03_BUILD_METHODOLOGY/TESTING_PLAYBOOK.md`:110–115 | Principle 1.1 table: four layers — Unit, Integration, E2E, Manual | SILENT — vocabulary tension | D-10 (home: `QA_PLAYBOOK.md` §8) names five evidence layers: unit; real database with mocked provider; real provider (sandbox); live browser; deployed. This playbook's "four layers" are kinds of test, not the same list. Nothing here contradicts D-10, but two "layer" vocabularies will exist in the Hub. For the `QA_PLAYBOOK.md` rows to handle; see Open question 4. |
| `03_BUILD_METHODOLOGY/TESTING_PLAYBOOK.md`:125 | "Prefer assertions that are **impossible to satisfy by accident.**" | AGREES | Principle 1.3; the frame for all three pointers. |
| `03_BUILD_METHODOLOGY/TESTING_PLAYBOOK.md`:973 | "a route that builds the wrong URL but returns the correct response by accident (mock returns canned data regardless) would pass — a \"passes for the wrong reason\" trap." | AGREES | A canned mock passing for the wrong reason is exactly D-10's stand-in failure. |
| `03_BUILD_METHODOLOGY/TESTING_PLAYBOOK.md`:1084–1100 | wrapper-mock example: `checkout: { sessions: { create: jest.fn() } }` ... `mockResolvedValue({ url: "https://checkout.stripe.com/test-session" })` | SILENT | The Stripe mocks shown return canned values. Nothing says a mock must model provider behaviour such as refusing a reused idempotency key. This is where a reader could act against D-10. The word "idempotency" does not occur anywhere in this document. |
| `03_BUILD_METHODOLOGY/TESTING_PLAYBOOK.md`:897 | "Synthetic Stripe IDs (`cus_test_*`, `sub_test_*`) work because the gating logic only reads `tier` and `status` from the row — it never calls the Stripe API to verify the subscription ID." | AGREES | States the limit of a stand-in openly; consistent with D-10. |
| `03_BUILD_METHODOLOGY/TESTING_PLAYBOOK.md`:899 | "**Trade-off:** E2E doesn't cover the actual Stripe round-trip. ... Each layer covers what it's good at." | AGREES | Consistent with "No layer stands in for another". |
| `03_BUILD_METHODOLOGY/TESTING_PLAYBOOK.md`:827 | "the Engineer supplies engineering results, the QA Executor derives independent checks, and the QA Lead approves and grades them. Cover ... duplicate and concurrent requests ..." | AGREES | Independent derivation by QA (PDC-04 / QDB-11) and duplicate requests (D-10's idempotency example) are already named as subjects; neither rule is stated. |
| `03_BUILD_METHODOLOGY/TESTING_PLAYBOOK.md`:163 | "Extract the testable logic into a shared lib that BOTH the route and tests import — detection heuristic: a test-file function whose name matches a source function is a strong smell." | SILENT — tension to note | Principle 1.10 is about the code under test (do not test a copy). PDC-04 / QDB-11 are about the expected value (do not compute it with the application's own helper). They do not contradict. But an independent reference calculation in a test file can look like the "shadow implementation" that the heuristic on this line, and the grep on lines 239–240, flag. Open question 3. |
| `03_BUILD_METHODOLOGY/TESTING_PLAYBOOK.md`:183 | "Mapping/resolution ... Known inputs → expected outputs; unknown input → safe default" | SILENT | Says expected outputs are asserted; does not say where the expected value comes from. |
| `03_BUILD_METHODOLOGY/TESTING_PLAYBOOK.md`:837 | "Between deletion batches, `rm -rf .next` before the `tsc` smoke check." | SILENT | A typecheck ritual; says nothing about which build command proves the build. |
| `03_BUILD_METHODOLOGY/TESTING_PLAYBOOK.md`:1260 | "Use exit code as ground truth, not the word \"Error\" in output." | AGREES | Same instinct as QDC-05's "report both exit codes with the command text". |
| `03_BUILD_METHODOLOGY/TESTING_PLAYBOOK.md`:1572–1582 | Quick Reference Card: `npm test`, `npm run test:integration`, `npm run test:e2e` ... | SILENT | No build command is listed among the run commands. Not changed. |
| `03_BUILD_METHODOLOGY/TESTING_PLAYBOOK.md`:345 and :356–357 | `command: "npm run dev",` and "**`reuseExistingServer: true`** — if `npm run dev` is already running, Playwright uses it" | SILENT — tension with D-05 (not one of this document's entries) | The minimum Playwright config runs end-to-end tests against the development server. D-05 (home: `ENGINEER_PLAYBOOK.md`) requires the handback walk "on a production build"; D-04 says "Engineering may run in dev mode. QA always runs production builds". No sentence here says a dev-server run is journey proof, so there is no textual conflict, but a reader could assume it. Open question 2. |
| `03_BUILD_METHODOLOGY/TESTING_PLAYBOOK.md`:418–431 | "assert against **both** the source of truth AND the UI ... The UI proves the user sees the right thing. The persistent state proves the system actually did the right thing." | AGREES | Same shape as D-05's "asserts the final rendered page and the stored state". |

## "prototype" hits in this document
| Path:line | Quote | Disposition (CONSISTENT / pointer proposed in Row n) |
|---|---|---|
| `03_BUILD_METHODOLOGY/TESTING_PLAYBOOK.md`:1105 | "- No need to mock the Stripe constructor or prototype." | CONSISTENT. This is the JavaScript object prototype, not a Factory prototype. No pointer. |
| — | No hit for "proof of concept", "proof-of-concept", "PoC", "spike" or "experiment". | Nothing to disposition. |

## Open questions for the Engineer
1. **One block or two.** Proposed: one block at the end of §3.2 (smallest diff, one hunk). The allocation table names the Stripe mock section for D-10, and that is where a reader writing a Stripe mock would look. The alternative anchor is given in the minimal-form note. Which does the Operator want?
2. **Dev-server end-to-end runs and D-05.** Lines 345 and 356–357 show Playwright started on `npm run dev`. No pointer for D-05 or D-04 is allocated to this document. Should one sentence be added (for example in the same block) saying that a dev-server run is not the production-build walk of `ENGINEER_PLAYBOOK.md`? Not drafted, because no entry names this document for D-05.
3. **Principle 1.10 and independent expected values.** Should bullet 3 carry a clause that an independent reference calculation is not a shadow implementation? That would be new doctrine; not drafted.
4. **Two "layer" vocabularies.** This playbook's four test layers and D-10's five evidence layers. Raised for whoever drafts `QA_PLAYBOOK.md` §8.
5. **Section numbers in the pointers depend on other rows.** `QA_PLAYBOOK.md` §8 is "Evidence Discipline" at BASE (line 310) and `QAM_PLAYBOOK.md` §8 is "Shot 1 — Q1 recon and test plan" at BASE (line 124); the D-10 and QDB-11 texts land there only if their rows are approved. `ENGINEER_PLAYBOOK.md` §17 is where my Row ENG-01 proposes to place QDC-05; if that placement changes, bullet 2's section number changes with it.
6. **Header "Pairs with" line (line 4) is not changed.** It lists neither `QA_PLAYBOOK`, `QAM_PLAYBOOK` nor `ENGINEER_PLAYBOOK` at BASE. The section "Where This Doc Sits" (lines 16–29) is also not changed. Adding the three documents there would be a larger edit and would ripple into MANIFEST; not proposed.
7. **Widening "an amount" to "a calculated value"** (translation 1). If the Operator prefers the narrow QDB-11 wording, bullet 3 becomes: "A test that asserts an amount records an independently derived expected value before execution, with its inputs (`QAM_PLAYBOOK.md` §8)." — INTAKE-VERBATIM (QDB-11) except "Any test" → "A test".

## Engineer review (Claudy) — changes made to the helper draft

- TEST-01, third bullet: the helper had widened QDB-11's "an amount" to "a calculated value". Restored to the intake's words ("Any test that asserts an amount …", `V` QDB-11), with the label changed to match. The wider method for calculations lives in `PROTOTYPING_PLAYBOOK.md` §6.
- Two axes, not a conflict: this playbook has four TEST layers (Principle 1.1); `QA_PLAYBOOK.md` §8 gains five EVIDENCE layers (Row QA-02). The pointer sends the reader there.
- Tension recorded, no change proposed: `TESTING_PLAYBOOK.md:345` runs the browser suite against the development server; intake D-05 asks for one production-build journey walk at engineering handback. Both can hold; the walk is additional.

## Revision after the Director's Gate 2 policy rulings

- **Ruling SA-2 (mandatory regression):** this document gains one pointer row, Row TEST-02, in `C_REGRESSION.md`.
- **Version History row:** the row above now holds the final text, with the regression sentence and IN-2026-12-24-111 merged in.
