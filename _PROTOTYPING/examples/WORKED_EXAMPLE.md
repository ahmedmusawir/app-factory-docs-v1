# A worked example · PROTO-PDF

**Historical example, 9 December 2026.** Can a pharmacy report preserve the filtered preview's rows, financial signs, totals and unpriced items across page breaks? If the representations disagree, the reporting phase cannot rely on this layout and filtering approach.

## Evidence chain

- Source of scope — Architect's six points, D-P1 and P-1 through P-20 as amended by Addendum 01. Invented records only. No live pharmacy access.
- Candidate — PROTO_PDF_HANDOFF_CANDIDATE_v1_0.zip, SHA-256 58dc305cca89157f6b08c5d16b6fb29a2c4d6b6510458f027a737a1608a69a49.
- Verdict — QA_LEAD_CLOSURE_PROTO_PDF_2026-12-09.md §§1–3 and finding QF-P5. The owner's private project archive holds the source material. This guide includes no original ZIP and claims no Factory repository installation.
- Engineering established a reproducible fixture run. QA replayed the unchanged extraction offline, independently recomputed expectations with decimal arithmetic and inspected the preview and PDF page by page. The closure reports 388 manifest entries, 24 PDFs and 74 identical outcome files.
- The suite caught 22 deliberate faults, including a duplicated page-break row, a missing sign and a missing price shown as zero. A valid PDF alone would have missed these errors.
- The QA Lead accepted storage of the candidate. Its original label stayed unchanged. The Director still owns visual approval. The business owner owns the wording and treatment of unpriced amounts in paid totals.

## Reusable exercise derived from that case

Use a fictional page capacity of two. Supply ordered balances A +12.00, B −3.00, C +5.00, D unresolved and E zero. Count only priced balances in the net. In All, expect five visible IDs exactly once across three pages, four priced, one unresolved and net +14.00. In Negative expect B only and −3.00. In Positive expect A and C and +17.00. Verify the unresolved label survives in All. Leave the count wording on other filters for the business decision.

Force the renderer to repeat B on page two. A check of the original total alone may pass. Compare the entire ordered visible ID list and independently sum the rendered amounts. Record both failures. Make a second faulty export replacing D with zero. The net stays correct, but the unresolved classification check must fail.

## Transfer

Proposed APBM-006 regression PDF-01. At E1 the reporting Architect links the source digest and the business answers. At Q2 the QA Executor repeats the page-break and missing-price tests on the actual product renderer under the approved plan. Storage isolation, accessibility, delivery and product access need their own checks. Do not claim them from this experiment.
