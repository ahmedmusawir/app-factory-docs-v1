# Touch-list rows — RRM_PLAYBOOK

> Part of the UPDATE MAP for `SYNC_2026-12-24_cyber-pharma-field-learnings` (map §C). Authored by Claudy. Placements verified against `bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a`.
> **Marking:** `V` = INTAKE-VERBATIM · `E` = ENGINEER-PROPOSED (approve or strike).

- **Path:** `03_BUILD_METHODOLOGY/RRM_PLAYBOOK.md` · **← count (MANIFEST):** 2
- **Live header at BASE (L4):** `> **Version:** 1.0 · **Date:** 2026-10-18 · **Status:** Active`
- **Proposed version:** 1.0 → 1.1
- **Version History order:** single row at L144; new row appended below (newest-last)
- **Proposed Version History row** (`E`):

```
| 1.1 | <EXECUTION-DATE> | Field lessons from the first product repair rounds (November–December 2026), landed by DocSet Sync `SYNC_2026-12-24_cyber-pharma-field-learnings` after Director approval at Gate 2. Additions, no renumbering: §7 single-writer practice on the QA branch (read-only Executor, byte-copy proof) and the route to `main`; §9 contents of a bounded repair instruction (bounds by area, stop and ask at the edge, sweep for the same defect, behaviour outside the test instrument), the optional direct QA Lead routing, a field note on the repair loop, and the hold and bounded work order for customer feedback; §10 pointer to the post-certification rule. §8 pointer to the regression component (Director ruling SA-2). [IN-2026-12-24-012, -023, -044, -055, -056, -057, -074, -077, -081, IN-2026-12-24-111] |
```

---

## Row RRM-01 — §7: one active writer, in practice; the route to main

- **Contributing IDs:** IN-2026-12-24-012 (D-06), IN-2026-12-24-074 (QDC-12, pointer)
- **Placement:** L87, under `## 7. Engineering and Branch Flow` (heading L83)
- **Anchor (exact, end of L87):** "Product, execution, evidence and closeout identities are preserved separately."
- **Operation:** INSERT-AFTER (one paragraph)

<<<BEGIN
While the Engineer writes, the Executor is paused or strictly read-only: database and provider reads, answers in the terminal, no file writes. The Engineer byte-copies the Executor's uncommitted files to a private backup and proves them unchanged after the repair. The route to `main` is read from each repository's own branch rules and recorded at Q1 (`QAM_PLAYBOOK.md` §8); where a protected `main` accepts changes only by pull request, the merge creates a new commit and the proof is equal tree fingerprints with the certified commit.
END>>>

- **Span marking:** sentences 1–2 `V` (D-06, second paragraph) with "(DB and provider reads, answers in the terminal, no file writes)" opened into a clause. Sentence 3 `E` (pointer for QDC-12; "the proof is equal tree fingerprints with the certified commit" is `V`).
- **NO-CHANGE proposal for the rest of D-06:** D-06's first paragraph — "Once a candidate enters `qa/<module>`, every repair, retest, certification and closeout continues on that branch. No switch back to the engineering branch and no fast-forward dance." — is already true at `RRM_PLAYBOOK.md:87`: "**Repairs are not transferred back to the engineering branch and the QA branch is not abandoned as the normal workflow.**" The journal itself says D-06 "confirms RRM §7". No text is added for it. Valid only on Gate 2 approval.
- **Supersession recorded (K-08):** the 007A journal asks the sift to record that APBM-003's entry D-04 (a disposable QA branch, not merged wholesale) is superseded by RRM §7 and Director ruling RUL-02. APBM-003's journal is not approved intake; nothing from it lands. The supersession rests on an explicit Director ruling (RUL-02, cited at L87), not on recency. Executed records reviewed as supplemental evidence show earlier modules did discard QA branches before RUL-02; the live rule already governs.
- **10x Lab portion parked:** "`APBM_PLAYBOOK_v1_0.md` §4" (XB-2026-12-24-01).
- **Minimal-form note:** one paragraph; L87 is not edited.

## Row RRM-02 — §9: what a bounded repair instruction carries

- **Contributing IDs:** IN-2026-12-24-056 (QDB-16), IN-2026-12-24-055 (QDB-15), IN-2026-12-24-057 (QDB-17), IN-2026-12-24-044 and -081 (QDB-04, QDC-19 — pointer)
- **Placement:** L105, under `## 9. Repair / Retest Loop (conditional)` (heading L101)
- **Anchor (exact, end of L105):** "Required final live validation runs against the final candidate after outstanding failures are resolved and the QA Lead authorizes it."
- **Operation:** INSERT-AFTER (two paragraphs)

<<<BEGIN
A bounded repair instruction carries: allowed areas, forbidden areas, "if a correct fix needs anything outside, stop and say what and why", required checks, and a required return of every file changed. Bounds may be written by area and behaviour where the author cannot name files. The Engineer's stop offers options with a recommendation. When a repair fixes a pattern in one component, the instruction orders the Engineer to search the whole product for the same pattern and says what to do with each hit: fix those in a named class, list the rest unchanged. Where a defect was found through a test instrument — a simulated clock, a delayed script, a forged event — the repair return states what the unrepaired code does without it.

Where the Director has activated direct QA Lead routing for the module (`QAM_PLAYBOOK.md` §3), the QA Lead issues the bounded repair instruction, after Q2 is complete; the rest of the loop is unchanged.
END>>>

- **Span marking:** paragraph 1 sentence 1 `V` (QDB-16); sentence 2 `E` (states QDB-16's title, "Bounds are by area", beside the live "allowed files"); sentence 3 `V` (QDB-16); sentence 4 `V` (QDB-15) with one translation; sentence 5 `V` (QDB-17). Paragraph 2 `E` (pointer; ruling K-04).
- **Translations flagged (K-07):** QDB-15 "search both applications" → "search the whole product".
- **Relation to live text:** live L105 says an instruction "names the affected findings/ACs, allowed files, prohibited changes and required engineering checks". The new text adds to it and does not replace it. Live L103 (the chain "Architect/Director resolve scope or contract questions and issue a bounded repair instruction") is NOT edited (ruling K-04).
- **Named homes that do not exist:** "the bounded-repair instruction template", "the manifest amendment template" (GAP-2026-12-24-03).
- **Minimal-form note:** two paragraphs.

## Row RRM-03 — §9: field note on the repair loop

- **Contributing IDs:** none of its own — consequence of Rows RRM-02 and QAM-17 (same sentence, same reason)
- **Placement:** L107, under §9
- **Anchor (exact, L107, whole paragraph):** "The RRM-001…004 campaign did not exercise a product repair round; this loop carries forward the governing doctrine and is not a capability proved by that pilot."
- **Operation:** INSERT-AFTER (one sentence, same paragraph)

<<<BEGIN
 Later modules did exercise it: product repair and retest rounds ran under this loop in November and December 2026, and the additions above come from those runs.
END>>>

- **Span marking:** `E`. A statement of fact resting on the intake journals and on the executed project records reviewed as supplemental evidence. Strike to leave L107 as it is.
- **Minimal-form note:** L107's own sentence stays; the executed RRM records corroborate it (four certificates, zero product repair rounds).

## Row RRM-04 — §9: customer feedback between certification and deployment

- **Contributing IDs:** IN-2026-12-24-077 (QDC-15)
- **Placement:** directly after Row RRM-03's sentence (end of §9, before heading `## 10.` at L109)
- **Operation:** INSERT-AFTER (new sub-heading and one paragraph)

<<<BEGIN
### Customer feedback between certification and deployment

Feedback from a customer tester between certification and deployment triggers a hold, a triage of every item with a cause traced in source, and a Director ruling on scope. No item is deferred by a planning document. The accepted items run as one bounded work order that reuses the module's QA line and QAM, with the same gates.
END>>>

- **Span marking:** sub-heading `E`. Sentences 1–2 `V` (QDC-15). Sentence 3 `V`-derived (QDC-15: "The work order reuses the module's QA line and QAM"; "one bounded work order … with the same gates" from its "What happened") — `E` for the recast.
- **Translations flagged:** the 10x Lab portion ("the ABM playbook, as its own track decides") is parked (XB-2026-12-24-01).
- **Relation to live text:** §2 (L21–L26) names two planned review checkpoints (RUL-05). This row does not add a third checkpoint: a customer-feedback work order is unplanned and is not itself an RRM. Placed under the repair loop for that reason. Flagged for the Operator.
- **Minimal-form note:** one short sub-section.

## Row RRM-05 — §10: pointer to the post-certification routes

- **Contributing IDs:** IN-2026-12-24-023 (D-17, pointer), IN-2026-12-24-022 (D-16, pointer)
- **Placement:** L113, under `## 10. Certification, Cleanup, Closeout and Merge` (heading L109)
- **Anchor (exact, end of L113):** "a product change found at cleanup returns through QA, never buried in cleanup or closeout."
- **Operation:** INSERT-AFTER (one sentence, same paragraph)

<<<BEGIN
 A product change wanted after certification follows `QAM_PLAYBOOK.md` §14: functional changes return through QA, and only the narrow cosmetic exception there may follow a certificate without a full retest. The same section lists the cleanup order.
END>>>

- **Span marking:** `E` (pointer).
- **Minimal-form note:** one sentence. The full rules are stated once, in `QAM_PLAYBOOK.md` §14 (Rows QAM-21, QAM-23).

---

## Entries considered for this document and NOT given text here

| Entry | Why |
|---|---|
| QDB-18 (IN-…-058) | Stated once in `QAM_PLAYBOOK.md` §11 (Row QAM-17); RRM §9 already points to QAM §11 at L103. |
| QDC-12 (IN-…-074) | Stated in full in `QAM_PLAYBOOK.md` §8 (Row QAM-06); pointer in Row RRM-01. |

## Existing live text checked against the incoming entries

| Path:line | Quote | Relation | Note |
|---|---|---|---|
| `RRM_PLAYBOOK.md:87` | "Repairs are not transferred back to the engineering branch and the QA branch is not abandoned as the normal workflow." | AGREES with D-06 | NO-CHANGE proposal in Row RRM-01 |
| `RRM_PLAYBOOK.md:87` | "one active writer when sessions share a worktree" | AGREES; extended | Row RRM-01 |
| `RRM_PLAYBOOK.md:103` | "Architect/Director resolve scope or contract questions and issue a bounded repair instruction" | PRESERVED | Ruling K-04 |
| `RRM_PLAYBOOK.md:105` | "A repair instruction names the affected findings/ACs, allowed files, prohibited changes and required engineering checks." | AGREES; extended | Row RRM-02 |
| `RRM_PLAYBOOK.md:107` | "did not exercise a product repair round" | TRUE of that campaign | Row RRM-03 |
| `RRM_PLAYBOOK.md:113` | "a product change found at cleanup returns through QA" | See Row QAM-23 relation note | Row RRM-05 |
| `RRM_PLAYBOOK.md:136` | "Promote only supported lessons through the DocSet Sync process" | AGREES | This run |

## Revision after the Director's Gate 2 policy rulings

- **Ruling SA-2 (mandatory regression):** this document gains one pointer row, Row RRM-06, in `C_REGRESSION.md`.
- **Version History row:** the row above now holds the final text, with the regression sentence and IN-2026-12-24-111 merged in.

## Reconciliation under the Gate 2 conditional approval (2026-12-24)

- **RRM-05 — CORRECTED.** Revision 2 left this pointer saying "one of the two recorded routes", although ruling 16 had replaced those routes in Row QAM-23. The block now points to the rule as ruled. Marking `E`.
