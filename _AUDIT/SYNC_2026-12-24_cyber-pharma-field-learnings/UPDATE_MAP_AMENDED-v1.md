# AMENDED-v1 — APPROVED by the Director

> Run `SYNC_2026-12-24_cyber-pharma-field-learnings`. Drafted by Claudy, Sync Engineer seat, 2026-12-24 18:10 Asia/Dhaka. Amends `UPDATE_MAP.md` revision 3 (frozen 2026-12-24 17:39).
> **Status: APPROVED by the Director, 2026-12-24 19:09 Asia/Dhaka — FROZEN.** Approved as drafted (draft SHA-256 `67142578ba992329e61eb3cd7118cd8c4db414775f7cf9f2feddd23402e7d259`). Only the title, this line and section 6 changed at approval.
> **Authority to draft:** the Director's Gate 3 decision. **Request:** `QA_LEAD/GATE3_CORRECTION_REQUEST.md`, fixes a, b, c and d. Graded by AC30.
> Line numbers are BASE lines (`bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a`). All new wording is ENGINEER-PROPOSED.

## 1. The rows

### Row AM1-a1 — Fix a — the QA Executor may write the regression files

- **File:** `03_BUILD_METHODOLOGY/_templates/QAM/QAM_ENTRY.md`
- **BASE line:** 33
- **Operation:** REPLACE this span; the rest of the line is unchanged
- **Source:** Owner lines of the three regression templates; Rows TPL-12a, QAM-R1, QAM-R2. IN-2026-12-24-111

Old text:

~~~~
`FILE_INDEX.json`, the receipts table). **Executor-recorded parts of other seats' files:**
~~~~

New text:

<<<BEGIN
`FILE_INDEX.json`, the receipts table), the drafts of `REGRESSION/REGRESSION_PLAN.md` and `REGRESSION/REGRESSION_MATRIX.md`, the Status and Evidence reference cells of `REGRESSION/REGRESSION_MATRIX.md`, `REGRESSION/REGRESSION_RESULTS.md` §1–§9. **Executor-recorded parts of other seats' files:**
END>>>

### Row AM1-a2 — Fix a — the QA Lead's part of the regression files

- **File:** `03_BUILD_METHODOLOGY/_templates/QAM/QAM_ENTRY.md`
- **BASE line:** 35
- **Operation:** REPLACE this span
- **Source:** Same as a1

Old text:

~~~~
`QAM_CERTIFICATION.md`, §1 of `QAM_RISK_REQUIREMENTS.md`
~~~~

New text:

<<<BEGIN
`QAM_CERTIFICATION.md`, amendments and approval of `REGRESSION/REGRESSION_PLAN.md`, the Disposition cells of `REGRESSION/REGRESSION_MATRIX.md`, `REGRESSION/REGRESSION_RESULTS.md` §10, §1 of `QAM_RISK_REQUIREMENTS.md`
END>>>

### Row AM1-b1 — Fix b — the Director's row: Q2 release, and the repair commit receipt

- **File:** `03_BUILD_METHODOLOGY/_templates/QAM/QAM_ENTRY.md`
- **BASE line:** 37
- **Operation:** REPLACE this span; see the exception in section 2
- **Source:** Row QAM-17; Rows TPL-14a to TPL-14i. IN-2026-12-24-043

Old text:

~~~~
release references in `QAM_APPROVAL.md` §3/§4;
~~~~

New text:

<<<BEGIN
the Q2 release reference in `QAM_APPROVAL.md` §3; the commit receipt for the repaired candidate in `QAM_APPROVAL.md` §4;
END>>>

### Row AM1-b2 — Fix b — the QA Lead's row: the Q4 dispatch

- **File:** `03_BUILD_METHODOLOGY/_templates/QAM/QAM_ENTRY.md`
- **BASE line:** 35
- **Operation:** REPLACE this span (same line as a2, different words)
- **Source:** Row QAM-17; Rows TPL-14a, TPL-14d, TPL-14e, TPL-14i. IN-2026-12-24-043

Old text:

~~~~
`QAM_APPROVAL.md` decisions, dispositions in `FINDINGS.md` §2,
~~~~

New text:

<<<BEGIN
`QAM_APPROVAL.md` decisions, including the Q4 dispatch in §4, dispositions in `FINDINGS.md` §2,
END>>>

### Row AM1-b3 — Fix b — the owner line of the approval record

- **File:** `03_BUILD_METHODOLOGY/_templates/QAM/QAM_APPROVAL.md`
- **BASE line:** 3
- **Operation:** REPLACE this span. Rows TPL-R4 (label) and TPL-R5 (note at the end of the line) also change this line, in other words
- **Source:** Row QAM-17; Rows TPL-14d, TPL-14e. IN-2026-12-24-043

Old text:

~~~~
**Owners: §1, §2 and the QA Lead columns of §4 — QA Lead only (the decision); §3 and the Director columns of §4 — Director (release references).**
~~~~

New text:

<<<BEGIN
**Owners: §1, §2 and the QA Lead columns of §4, including the Q4 dispatch — QA Lead only (the decision); §3 — Director (the Q2 release reference); the repaired-candidate column of §4 — Director (the commit receipt).**
END>>>

### Row AM1-b4 — Fix b — the ownership sentence later in the same line

- **File:** `03_BUILD_METHODOLOGY/_templates/QAM/QAM_APPROVAL.md`
- **BASE line:** 3
- **Operation:** REPLACE this span
- **Source:** Same as b3. Left alone, it would still give every release to the Director

Old text:

~~~~
the decision belongs to the QA Lead and the release to the Director.
~~~~

New text:

<<<BEGIN
the decision belongs to the QA Lead and the Q2 release to the Director.
END>>>

### Row AM1-c — Fix c — a field for the regression plan's SHA-256

- **File:** `03_BUILD_METHODOLOGY/_templates/QAM/QAM_APPROVAL.md`
- **BASE line:** 23
- **Operation:** INSERT-AFTER: one new table row directly below this line; line 23 itself is unchanged
- **Source:** `REGRESSION_PLAN.md`, "Plan status" row: "SHA-256 recorded in `QAM_APPROVAL.md`". IN-2026-12-24-111

Line it goes below (unchanged):

~~~~
| Plan identity: `QAM_TEST_PLAN.md` SHA-256 after amendments | NOT RECORDED |
~~~~

New text:

<<<BEGIN
| Regression plan identity: `REGRESSION/REGRESSION_PLAN.md` SHA-256 after amendments | NOT RECORDED |
END>>>

### Row AM1-d — Fix d — the QA_PLAYBOOK 1.3 Version History row names all eleven IDs

- **File:** `03_BUILD_METHODOLOGY/QA_PLAYBOOK.md`
- **BASE line:** 1791
- **Operation:** REPLACE this span in the approved new row, which lands after BASE line 1791. The BASE file itself has no such text; the old text is that of the approved row in `C_QA_PLAYBOOK.md`
- **Source:** Map §A and §C row 10: -017 and -048 through Row QA-05, -084 through Row QA-03

Old text:

~~~~
IDs: IN-2026-12-24-016, -019, -072, -082, -094, -099, -106, -111 |
~~~~

New text:

<<<BEGIN
IDs: IN-2026-12-24-016, -017, -019, -048, -072, -082, -084, -094, -099, -106, -111 |
END>>>

## 2. Exception to map section L

Map §L, first row, requires `QAM_ENTRY.md:37` to be "byte-identical to BASE apart from the set label". Row AM1-b1 is the one exception. It changes the release words at the start of the line only. Everything from "credentials file" to the end of the line stays byte-identical to BASE:

~~~~
credentials file `<<QA_CREDENTIAL_FILE, normally .env.qa.local>>`; all Git actions (commit, branch creation, merge, push); risk decisions; its own `QAM_STATE.md` entries | — (does not have to perform repeatable UI checks) |
~~~~

The other lines named in that §L row are not touched by this amendment.

## 3. Search record

Search S24 looked for Q4 release wording and did not reach `QAM_ENTRY.md:37` or `QAM_APPROVAL.md:3`, because neither says "Director release" or "Q4". Both are CHANGE, driven by Rows AM1-b1, AM1-b3 and AM1-b4. The frozen `PROPAGATION.tsv` is not edited; this section is the record. The template set was read again for "release" beside "Director". The two remaining general mentions are the title of `QAM_APPROVAL.md` (line 1) and its owner cell in `README.md` (line 40). Neither assigns the Q4 dispatch to the Director, so neither is changed.

## 4. What does not change

No policy, new DocSet file, document count, version, archive or label. All three files are already on the touch list and ride their planned commits. The frozen map files are not edited: where Row AM1-d and the approved row in `C_QA_PLAYBOOK.md` differ, AM1-d governs.

## 5. Entry for map section O, to be written only after approval

~~~~
- `AMENDED-v1 — <date/time> — Gate 3 corrections a to d requested by the QA Lead: regression write permissions, Q2/Q4 release ownership, a field for the regression plan's SHA-256, three IDs in the QA_PLAYBOOK 1.3 row; one exception to §L row 1 (QAM_ENTRY.md:37, release words only). Exact text: UPDATE_MAP_AMENDED-v1.md — re-approved at Gate 2`
~~~~

## 6. Approval

- **Director:** "APPROVED" — 2026-12-24 19:09 Asia/Dhaka. His answer to the question: "Do you approve AMENDED-v1, all eight changes including the line 37 exception, so I can start Phase 4 and work up to Gate 4?"
