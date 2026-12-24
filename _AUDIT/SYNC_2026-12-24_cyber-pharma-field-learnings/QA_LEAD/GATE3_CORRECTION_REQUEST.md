# Gate 3 correction request — four small fixes to the approved map

> From: Friday, QA Lead. To: the Director, for decision; then Claudy, to word as AMENDED-v1. Run `SYNC_2026-12-24_cyber-pharma-field-learnings`, 2026-12-24.
> Found by reading the approved rows in place on a private copy of the BASE documents. Line numbers are BASE lines. This file states what must become true. The exact words are Claudy's to propose and the Director's to approve.

## Why this cannot wait for Gate Q

The approved map makes regression mandatory in every QAM. It also keeps this rule in `_templates/QAM/QAM_ENTRY.md` §3: the table there is "the single permission table", and `QAM_PLAYBOOK.md` §11 makes any action outside a seat's write lane a `STOP-AUTHORITY`. The three new regression files are not in that table. A QA Executor who follows the set as approved must write the regression results and must also stop because he may not. Landing the map exactly would pass every wording check and still fail AC28 on consistency.

## The four fixes

| # | Place | What it says after the approved rows land | What must be true | Approved source |
|---|---|---|---|---|
| a | `QAM_ENTRY.md` line 33 (QA Executor) and line 35 (QA Lead) | Neither row mentions `REGRESSION/` | QA Executor: drafts of `REGRESSION_PLAN.md` and `REGRESSION_MATRIX.md`, the matrix status and evidence cells, `REGRESSION_RESULTS.md` §1 to §9. QA Lead: plan amendments and approval, matrix dispositions, results §10 | Owner lines of the three files; Rows TPL-12a, QAM-R1, QAM-R2 |
| b | `QAM_ENTRY.md` line 37 (Director) and `QAM_APPROVAL.md` line 3 (owner line) | "release references in `QAM_APPROVAL.md` §3/§4"; "§3 and the Director columns of §4 — Director (release references)" | The Director's release is §3, Q2. The §4 dispatch for Q4 is the QA Lead's. The Director's receipt for the repaired candidate commit stays his | Row QAM-17; Rows TPL-14a to -14i, which corrected nine other places |
| c | `QAM_APPROVAL.md` §2, the field table at lines 21 to 27 | No field for the regression plan. `REGRESSION_PLAN.md` says its SHA-256 is "recorded in `QAM_APPROVAL.md`" | One field for the regression plan's SHA-256 | `REGRESSION_PLAN.md`, plan status row |
| d | `QA_PLAYBOOK.md` 1.3 Version History row | Names 8 of its 11 contributing IDs | Also names -017 and -048 (Row QA-05) and -084 (Row QA-03) | Map §A, §C#10; intake taxonomy |

## Limits

- `QAM_ENTRY.md` line 37 is one of the locked credential lines of map §L#1. AMENDED-v1 has to say so and change only the release words. The credential words stay byte-identical.
- The search for Q4 release wording (S24) did not reach the two lines in (b). AMENDED-v1 lists them in its own text; the frozen `PROPAGATION.tsv` is not edited.
- No policy changes, no new files in the DocSet, no change to counts, versions, archives or labels. All four files are already on the touch list.

## If the Director declines

The map lands as frozen. The four points become a known risk he has accepted, and the best verdict available is PASS WITH KNOWN RISK. The first module that uses template set v0.4 would need a written exception before its QA Executor could record regression results.
