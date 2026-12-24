# AMENDED-v1 is drafted and needs your approval

Run `SYNC_2026-12-24_cyber-pharma-field-learnings`. Claudy, Sync Engineer seat. 2026-12-24, 18:11.

Your Gate 3 approval is recorded, and the four fixes are drafted as eight small text changes in three files. The frozen map files are untouched, and Phase 4 has not started.

## What I did

- **ZIP:** its checksum matches yours, and all four files inside match the QA Lead's list.
- **Installed:** the specification and the `QA_LEAD` folder are in the run folder.
- **Specification:** only the Gate 3 approval line changed. With that line set back to PENDING, the file still matches the QA Lead's checksum.
- **Draft:** `UPDATE_MAP_AMENDED-v1.md`, in the run folder. Every old text for changes 1 to 7 was found exactly once on its baseline line, and the changes fit with the rows you already approved.

## The exact changes

Changes 1 to 7 are in the template folder, `03_BUILD_METHODOLOGY/_templates/QAM/`. Change 8 is in `03_BUILD_METHODOLOGY/`. The words around each change stay as they are.

### 1. QAM_ENTRY.md, line 33: the QA Executor's row (fix a)

The QA Executor may write the regression files. Source: the owner lines of the three regression templates; Rows TPL-12a, QAM-R1, QAM-R2.

Old text:

~~~~
`FILE_INDEX.json`, the receipts table). **Executor-recorded parts of other seats' files:**
~~~~

New text:

~~~~
`FILE_INDEX.json`, the receipts table), the drafts of `REGRESSION/REGRESSION_PLAN.md` and `REGRESSION/REGRESSION_MATRIX.md`, the Status and Evidence reference cells of `REGRESSION/REGRESSION_MATRIX.md`, `REGRESSION/REGRESSION_RESULTS.md` §1–§9. **Executor-recorded parts of other seats' files:**
~~~~

### 2. QAM_ENTRY.md, line 35: the QA Lead's row (fix a)

The QA Lead amends and approves the plan, records dispositions and writes results section 10. Same source.

Old text:

~~~~
`QAM_CERTIFICATION.md`, §1 of `QAM_RISK_REQUIREMENTS.md`
~~~~

New text:

~~~~
`QAM_CERTIFICATION.md`, amendments and approval of `REGRESSION/REGRESSION_PLAN.md`, the Disposition cells of `REGRESSION/REGRESSION_MATRIX.md`, `REGRESSION/REGRESSION_RESULTS.md` §10, §1 of `QAM_RISK_REQUIREMENTS.md`
~~~~

### 3. QAM_ENTRY.md, line 37: your row (fix b)

Your release is for Q2. Your receipt for the repaired commit stays yours. Source: Rows QAM-17 and TPL-14a to TPL-14i.

Old text:

~~~~
release references in `QAM_APPROVAL.md` §3/§4;
~~~~

New text:

~~~~
the Q2 release reference in `QAM_APPROVAL.md` §3; the commit receipt for the repaired candidate in `QAM_APPROVAL.md` §4;
~~~~

### 4. QAM_ENTRY.md, line 35: the QA Lead's row (fix b)

The other half of the change above: the Q4 dispatch is named as the QA Lead's. Same source.

Old text:

~~~~
`QAM_APPROVAL.md` decisions, dispositions in `FINDINGS.md` §2,
~~~~

New text:

~~~~
`QAM_APPROVAL.md` decisions, including the Q4 dispatch in §4, dispositions in `FINDINGS.md` §2,
~~~~

### 5. QAM_APPROVAL.md, line 3: the owner line (fix b)

Same rule, stated where the record is kept. Source: Rows QAM-17, TPL-14d, TPL-14e.

Old text:

~~~~
**Owners: §1, §2 and the QA Lead columns of §4 — QA Lead only (the decision); §3 and the Director columns of §4 — Director (release references).**
~~~~

New text:

~~~~
**Owners: §1, §2 and the QA Lead columns of §4, including the Q4 dispatch — QA Lead only (the decision); §3 — Director (the Q2 release reference); the repaired-candidate column of §4 — Director (the commit receipt).**
~~~~

### 6. QAM_APPROVAL.md, line 3: a later sentence (fix b)

Without this, the same line would still give you every release. Same source.

Old text:

~~~~
the decision belongs to the QA Lead and the release to the Director.
~~~~

New text:

~~~~
the decision belongs to the QA Lead and the Q2 release to the Director.
~~~~

### 7. QAM_APPROVAL.md, below line 23: one new row (fix c)

Nothing is replaced. The regression plan already says its checksum is recorded here, but there was no field for it. Source: the plan's status row.

Existing line, unchanged:

~~~~
| Plan identity: `QAM_TEST_PLAN.md` SHA-256 after amendments | NOT RECORDED |
~~~~

New row below it:

~~~~
| Regression plan identity: `REGRESSION/REGRESSION_PLAN.md` SHA-256 after amendments | NOT RECORDED |
~~~~

### 8. QA_PLAYBOOK.md, new 1.3 Version History row, after line 1791 (fix d)

Three missing IDs are added. The old text is from the approved row, because this row is not in the live file yet. Source: map sections A and C; Rows QA-05 and QA-03.

Old text:

~~~~
IDs: IN-2026-12-24-016, -019, -072, -082, -094, -099, -106, -111 |
~~~~

New text:

~~~~
IDs: IN-2026-12-24-016, -017, -019, -048, -072, -082, -084, -094, -099, -106, -111 |
~~~~

## The exception you are approving

Map section L says line 37 of `QAM_ENTRY.md` must stay byte-identical, because it holds the credential rule. Change 3 is a one-time exception for the release words only. Everything from "credentials file" to the end of that line stays byte-identical.

## Two additions to notice

Changes 4 and 6 are not spelled out in the QA Lead's table. I added them because fix b would be incomplete without them: one row would not say who dispatches Q4, and one sentence would still say the release is yours. Both are inside fix b and add no new policy.

## Your decision

To approve, reply with this:

```bash
APPROVED. AMENDED-v1 as drafted, all eight changes, including the exception for
QAM_ENTRY.md line 37. Draft checksum 67142578.
Add its entry to map section O and continue under the approved map to Gate 4.
```

After that I add the one entry to the map and start Phase 4: the run branch, the local commits and the checks. Then I stop at Gate 4, before anything is pushed. The QA Executor instructions stay for Cody.

Do you approve AMENDED-v1, all eight changes including the line 37 exception, so I can start Phase 4 and work up to Gate 4?
