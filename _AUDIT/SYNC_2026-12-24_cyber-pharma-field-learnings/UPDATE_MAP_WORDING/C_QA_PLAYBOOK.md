# Touch-list rows — QA_PLAYBOOK

> Part of the UPDATE MAP for `SYNC_2026-12-24_cyber-pharma-field-learnings` (map §C). Authored by Claudy. Placements verified against `bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a`.
> **Marking:** `V` = INTAKE-VERBATIM · `E` = ENGINEER-PROPOSED (approve or strike).

- **Path:** `03_BUILD_METHODOLOGY/QA_PLAYBOOK.md` · **← count (MANIFEST):** 6
- **Live header at BASE (L3):** `> **Version:** 1.2 · **Date:** 2026-10-18 · **Status:** Active — field-tested (ADK Harness BIM/FIX verification)`
- **Proposed version:** 1.2 → 1.3 (Status text unchanged)
- **Version History order:** newest-last (rows 0.1, 1.0, 1.1, 1.2 at L1788–L1791); new row appended after L1791
- **Proposed Version History row** (`E`):

```
| 1.3 | <EXECUTION-DATE> | Factory DocSet sync `SYNC_2026-12-24_cyber-pharma-field-learnings` (Director approval at Gate 2): field lessons from the first module and prototype runs on a production project. §4 a gating decision is asked once, with a recommendation; §8 evidence layers and faithful stand-ins; §11 technical closure is not business validation, and prototype dispositions are a separate set; §13 pointer to the deployment bundle and deployed-verification plan; §15 pointer to the prepared Director session; §29 secrets carried in link addresses, and the release gate for a real source file; §19 the regression component of every QAM (Director ruling SA-2). IDs: IN-2026-12-24-016, -019, -072, -082, -094, -099, -106, -111 |
```

**Seat words in this document.** `QA_PLAYBOOK.md` §4 names the approving seat "Operator / Final Approver" (L173) and elsewhere says "Director" (for example L214, "after Director release"). Following drafting rule 4, rows placed in §4, §11, §13 and §15 say "Operator", the word those sections use. The intake says "Director". No seat is renamed. Flagged for the Operator: say "use Director throughout these rows" at Gate 2 if preferred.

---

## Row QA-01 — §4: a gating decision is asked once, with a recommendation

- **Contributing IDs:** IN-2026-12-24-019 (D-13)
- **Placement:** L229, under `# 4. Authority` (heading L171), end of section, before the `---` at L231
- **Anchor (exact, L229):** "**The Operator owns the release decision.**"
- **Operation:** INSERT-AFTER (one paragraph)

<<<BEGIN
**Decisions are asked once.** When an Operator decision gates part of the work, the seat asks once: the options, in plain words; a recommendation; what each option costs; what proceeds meanwhile. Unrelated work continues. The seat does not re-ask in every message.
END>>>

- **Span marking:** lead-in `E` (from D-13's title). Body `V` (D-13) recast from a list into one sentence, with "Director" → "Operator".
- **Translations flagged:** seat word, as above.
- **Minimal-form note:** one paragraph. D-13's second named home, `ARCHITECT_PLAYBOOK.md`, gets a one-sentence pointer (that document's rows).

## Row QA-02 — §8: evidence layers and faithful stand-ins

- **Contributing IDs:** IN-2026-12-24-016 (D-10)
- **Placement:** L357, under `# 8. Evidence Discipline` (heading L310), after the last item of the "Rules" list, before the `---` at L359
- **Anchor (exact, L357):** "- Never infer root cause when the evidence only proves a symptom."
- **Operation:** INSERT-AFTER (new sub-heading and one paragraph)

<<<BEGIN
### Evidence layers

Every result names its layer: unit; real database with mocked provider; real provider (sandbox); live browser; deployed. No layer stands in for another. Engineering's tests are claims. A provider stand-in must model the behaviour under test. For example, a payment-provider stand-in must refuse a repeated idempotency key sent with different parameters, as the provider does.
END>>>

- **Span marking:** sub-heading `E`. Sentences 1–4 `V` (D-10), the list recast as one sentence. Sentence 5 `V` (D-10) with one translation.
- **Translations flagged (K-07):** "a Stripe stand-in must refuse … as Stripe does" → "a payment-provider stand-in must refuse … as the provider does". The provider-specific fact (T-02) lands in `STRIPE_SUBSCRIPTIONS_PLAYBOOK.md`.
- **Relation to live text:** the five evidence CLASSES (EVIDENCE / INFERENCE / CLAIM / GAP / QUESTION, L312–L346) are unchanged; "layers" is a second, separate axis. `RRM_PLAYBOOK.md:95` ("Tests must reach the boundary claimed") AGREES.
- **Minimal-form note:** one sub-section at the end of §8.

## Row QA-03 — §11: technical closure is not business validation; prototype dispositions

- **Contributing IDs:** IN-2026-12-24-106 (PDC-23), IN-2026-12-24-099 (PDC-16, pointer)
- **Placement:** L663, under `# 11. Verdict Model` (heading L626), after the BLOCKED definition, before the `---` at L665
- **Anchor (exact, L663):** "QA cannot issue a verdict because required evidence, access, setup, data, credentials, decisions, or environments are unavailable."
- **Operation:** INSERT-AFTER (two paragraphs)

<<<BEGIN
**Technical closure is not business validation.** Agreement between AI seats does not establish business-domain correctness. The Operator's visual approval does not establish calculation correctness. Disagreements are not settled by majority. Technical closure and business validation are separate statuses.

**Prototype results are not verdicts.** A prototype is verified against its contract and closes with the separate disposition set in `PROTOTYPING_PLAYBOOK.md`. A prototype disposition is never a Gate Q verdict, and PARTIAL is not a verdict in this model.
END>>>

- **Span marking:** paragraph 1: lead-in `E`; sentences 1–3 `V`-derived (PDC-23 "What happened": "agreement between AI seats does not establish pharmacy-domain correctness, that his visual approval does not establish calculation correctness, and that disagreements are not settled by majority"; the entry's rule: "Record these three sentences in the Factory's QA doctrine") — `E` for turning reported speech into three sentences; sentence 4 `V` (PDC-23). Paragraph 2 `E` (implements PDC-16's "a note that prototype dispositions are a separate set" and ruling K-02, "Lightweight contract-based prototype verification without full QAM certification"; "PARTIAL is never a QAM verdict" is Candidate B's sentence).
- **Translations flagged (K-07):** "pharmacy-domain correctness" → "business-domain correctness"; "his visual approval" → "The Operator's visual approval".
- **High-risk note:** this touches QA verdict authority. It adds no verdict and removes none; the five verdicts at L630–L663 are unchanged.
- **Minimal-form note:** two short paragraphs after the last verdict definition.

## Row QA-04 — §13: pointer to the deployment bundle and the deployed-verification plan

- **Contributing IDs:** IN-2026-12-24-072 (QDC-10, pointer)
- **Placement:** L769, under `# 13. Gate D — Deployed-Environment Verification` (heading L757), end of `## Purpose`, before the `---` at L771
- **Anchor (exact, L769):** "Gate D verifies the actual deployed revision."
- **Operation:** INSERT-AFTER (one paragraph)

<<<BEGIN
A release that includes a database change or a new setting gets a preparation-only deployment bundle and, on top of it, a deployed-verification plan that opens with the decisions only the Operator can make (`DEPLOYMENT_PLAYBOOK.md` §5.5).
END>>>

- **Span marking:** `E` (pointer; the full rule is Row DEP-01).
- **Minimal-form note:** one sentence. Steps D1–D9 are not edited.

## Row QA-05 — §15: pointer to the prepared Director session

- **Contributing IDs:** IN-2026-12-24-017 (D-11, pointer), IN-2026-12-24-048 (QDB-08, pointer)
- **Placement:** L972, under `# 15. Manual QA Protocol — One Test at a Time` (heading L944), end of section, before the `---` at L974
- **Anchor (exact, L972):** "This protocol is the default for accessibility and evidence quality."
- **Operation:** INSERT-AFTER (one paragraph)

<<<BEGIN
For a module with a QAM, the grouped session is prepared in advance and run as `QAM_PLAYBOOK.md` §10 describes: an instruction sheet from the Q1 plan, one plain action at a time, and a read-only check by the QA Executor after each step.
END>>>

- **Span marking:** `E` (pointer).
- **Named anchor that does not exist:** D-11 names "QA_PLAYBOOK.md (One-Walk Rule)". No "One-Walk" text exists in this document or anywhere in the live scope (grep at BASE: zero hits). Supplemental evidence shows "One-Walk" was a practice in earlier project modules that was never landed in the Hub. The nearest real anchor is §15. The term "One-Walk" is NOT introduced.
- **Minimal-form note:** one sentence.

## Row QA-06 — §29: secrets carried in link addresses; the release gate for a real source file

- **Contributing IDs:** IN-2026-12-24-082 (QDC-20, QA part), IN-2026-12-24-094 (PDC-11, pointer)
- **Placement:** L1488, under `# 29. Security, Privacy, and Evidence Handling` (heading L1473), after the last item of the first list
- **Anchor (exact, L1488):** "- treat unexpected cross-tenant access as Critical until disproven."
- **Operation:** INSERT-AFTER (two paragraphs)

<<<BEGIN
For any link that carries a secret: QA counts occurrences in every log the request passes through, in both run modes, using a sink that stores no secret. The release record names each place it can land. Before real customer data, the hosting platform's logs and anything connected to them are checked.

Where a module or a prototype must analyse a real source file, the release gate in `PROTOTYPING_PLAYBOOK.md` applies: no real source is analysed before its written release, and no value from it leaves the private workspace.
END>>>

- **Span marking:** paragraph 1 `V` (QDC-20). Paragraph 2 `E` (pointer for PDC-11, whose rule reads "The six steps of the playbook's section 7.3, in order, for any real source in any prototype or module").
- **High-risk note:** PDC-11's status is "RULED for one file … Proposed as the standard". Paragraph 2 extends the release gate from prototypes to modules, as the entry proposes. Protected-data handling is a high-risk domain; flagged for explicit approval. Strike paragraph 2 to keep the gate prototype-only.
- **Relation to live text:** agrees with L1475–L1488 ("synthetic or de-identified test data by default", "never paste secrets into reports"). The existing paragraph "For Cyber Pharma specifically:" (L1490–L1498) is live project-specific text; it is not touched (not authorized by the intake).
- **Minimal-form note:** two paragraphs after the general list, before the project-specific block.

---

## Entries considered for this document and NOT given text here

| Entry | Why |
|---|---|
| D-01 (IN-…-007) | Stated once in `QAM_PLAYBOOK.md` §3 (Row QAM-01). `QA_PLAYBOOK.md:207` already says the QA Lead "owns the reusable QA playbook and standing risk requirements". |
| D-09 (IN-…-015) | Stated once in `QAM_PLAYBOOK.md` §14 (Row QAM-21). |
| D-16 (IN-…-022) | Stated once in `QAM_PLAYBOOK.md` §12 and §14. `QA_PLAYBOOK.md` §14 (Final Environment Reset) is cited by QAM §14 and stays as it is. |
| D-19 (IN-…-025) | Stated once in `QAM_PLAYBOOK.md` §8 (Row QAM-09). |
| PDC-01 (IN-…-084) "a note that prototype closures are not certificates" | Carried by Row QA-03 paragraph 2. |

## Existing live text checked against the incoming entries

| Path:line | Quote | Relation | Note |
|---|---|---|---|
| `QA_PLAYBOOK.md:8` | "independently verifies BIM, FIX, FEAT, FFM, prototype, deployment, and release work" | CONSISTENT | Prototype verification stays independent; ruling K-02 sets its weight |
| `QA_PLAYBOOK.md:181` | "may override a QA recommendation only with written acknowledgment" | AGREES | Basis for route (B) in Row QAM-23 |
| `QA_PLAYBOOK.md:352` | "Never convert CLAIM into PASS." | AGREES | D-10 "Engineering's tests are claims" |
| `QA_PLAYBOOK.md:649–655` | "PASS WITH KNOWN RISK … Requires explicit Operator acceptance when the risk is meaningful." | AGREES | QDB-19 (Row QAM-22) |
| `QA_PLAYBOOK.md:1151–1166` | Regression Doctrine: "every confirmed defect earns regression protection when practical" | SILENT on a maintained regression pack | Bears on the missing "DC-002"; see map §Q |

## Revision after the Director's Gate 2 policy rulings

- Ruling SA-2 (mandatory regression): this document gains one pointer row, in `C_REGRESSION.md`. Its proposed Version History row above now names it and carries IN-2026-12-24-111.

## Status under the Director's Gate 2 conditional approval with the Architect's review reply, 2026-12-24 (`GATE2_CONDITIONAL_APPROVAL_2026-12-24.md`)

- QA-03, QA-06 (both paragraphs) and QA-07 — CONFIRMED without change.
