# AMENDED-v2 — APPROVED by the Director

> Run `SYNC_2026-12-24_cyber-pharma-field-learnings`. Drafted by Claudy, Sync Engineer seat, 2026-12-25 11:25 Asia/Dhaka. Amends `UPDATE_MAP.md` revision 3 (frozen 2026-12-24 17:39) as already amended by AMENDED-v1.
> **Status: APPROVED by the Director, 2026-12-25 11:37 Asia/Dhaka — FROZEN.** Approved as drafted (draft SHA-256 `de8de8ae89ab5e71190400ad754b7b6182433a55287b0b588dcbbb42b0dbe605`). Only the title, this line and section 8 changed at approval.
> **Authority to draft:** the Director's instruction of 2026-12-25 on the QA Lead's Gate Q cycle 1 adjudication. **Findings:** QA-F01 (AC22), QA-F02 (AC33), QA-F03 (AC35).
> Line numbers are lines at the pushed tip, `6ac461d3b5cf66b9347f52db85c6e2b25f0142c1`. All new wording is ENGINEER-PROPOSED.

## 1. The rows

### Row AM2-F01 — QA-F01 (AC22) — The plan template states the playbook's rule: one grouped session

- **File:** `03_BUILD_METHODOLOGY/_templates/QAM/QAM_TEST_PLAN.md`
- **Line at the pushed tip:** 87
- **Operation:** REPLACE this span; the rest of the line is unchanged
- **Source:** `QAM_PLAYBOOK.md` line 260, "Human checks happen in one grouped session." (Row QAM-20, unchanged). The old span is ENGINEER-PROPOSED text of Row TPL-12 in `C_REGRESSION.md`

Old text:

~~~~
in `<<one session / n sessions>>`, planned for
~~~~

New text:

<<<BEGIN
in one grouped session, planned for
END>>>

### Row AM2-F02a — QA-F02 (AC33) — The step 3 scan has its own authorization, and checks it

- **File:** `03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md`
- **Line at the pushed tip:** 172
- **Operation:** APPEND one sentence at the end of step 3; the existing sentences are unchanged
- **Source:** The Director's reading in his AMENDED-v2 instruction. Step 3 already says "authorize that limited read separately"

Old text:

~~~~
If a privacy scan is required, authorize that limited read separately.
~~~~

New text:

<<<BEGIN
If a privacy scan is required, authorize that limited read separately. That authorization is written by the Director and bound to the file by SHA-256, and the scan program checks it and the file's hash before it reads, and refuses otherwise.
END>>>

### Row AM2-F02b — QA-F02 (AC33) — Step 6 names the step 3 scan as its one exception

- **File:** `03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md`
- **Line at the pushed tip:** 175
- **Operation:** APPEND one sentence at the end of step 6; the existing sentences are unchanged
- **Source:** Same as AM2-F02a: "Step 6 covers every other program"

Old text:

~~~~
The refusal is demonstrated on stand-ins.
~~~~

New text:

<<<BEGIN
The refusal is demonstrated on stand-ins. The scan in step 3 is the one exception: it runs before the release exists and checks its own authorization instead.
END>>>

### Row AM2-F03 — QA-F03 (AC35) — One identity rule for a commit-last run

- **File:** `03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md`
- **Line at the pushed tip:** 227
- **Operation:** APPEND one sentence at the end of the paragraph; the existing sentences are unchanged
- **Source:** The Director's reading in his AMENDED-v2 instruction. The terms are used at lines 235, 236, 248 and 254, which do not change

Old text:

~~~~
Certification still waits for the commit and the check.
~~~~

New text:

<<<BEGIN
Certification still waits for the commit and the check. Under such a ruling, until the commit exists, "bound candidate", "bound commit" and "bound commits" in this playbook and its templates mean the content manifest, and a check against them is a check that the files match the manifest.
END>>>

## 2. What each row makes true

- **QA-F01:** the playbook and the plan template state one rule, one grouped session. The playbook is not changed.
- **QA-F02:** the six steps can be done in order. The step 3 scan reads under its own authorization, written by the Director and bound to the file by SHA-256. Step 6 covers every other program.
- **QA-F03:** under a ruling that the Director commits last, "bound candidate" and "bound commit" mean the content manifest until the commit exists. For every other run the terms keep their meaning, because the new sentence applies only "under such a ruling".

## 3. Two choices in the wording, for the Director to see

1. **Sentences are added, not reworded, in rows AM2-F02a, AM2-F02b and AM2-F03.** The sentences already there came from the intake or from approved rows, and they stay as they are. A shorter form of AM2-F02b exists: put the one word "other" into step 6, "Every other program that reads the source". It changes a sentence taken word for word from the intake, so it is not proposed.
2. **Row AM2-F03 says "in this playbook and its templates".** `QAM_PREFLIGHT.md` lines 17 and 18 and `REGRESSION/REGRESSION_PLAN.md` line 67 use the same terms. With these three words the one sentence covers them too, and no template changes for QA-F03. The missing fields for a commit-last run in `QAM_PREFLIGHT.md` and `QAM_ENTRY.md` stay with the QA Lead's adoption review, as the adjudication says.

## 4. What does not change

- No version, date, Version History row, CHANGELOG row, MANIFEST field, archive or label. No new file in the DocSet. No heading added or renumbered.
- No protected passage of map section L. The nearest protected lines, `QAM_PLAYBOOK.md` lines 188, 198 and 222, are not touched.
- All three files are already on the touch list: `PROTOTYPING_PLAYBOOK.md`, `QAM_PLAYBOOK.md`, and `QAM_TEST_PLAN.md` in template set v0.4.
- The frozen map files are not edited. Where a row here differs from `UPDATE_MAP_WORDING/C_REGRESSION.md`, `UPDATE_MAP_WORDING/C_QAM_PLAYBOOK.md` or `PROPOSED_CONTENT/03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md`, this amendment governs.

## 5. Search record

- "n sessions" and "grouped session" across the live documents at the pushed tip: the only place that offers more than one session is `QAM_TEST_PLAN.md` line 87. `QA_PLAYBOOK.md` line 986 says "the grouped session" and agrees.
- "bound candidate", "bound commit" and "content manifest" in `QAM_PLAYBOOK.md`: lines 227, 235, 236, 248 and 254. In the template set: `QAM_PREFLIGHT.md` lines 17 and 18, `REGRESSION/REGRESSION_MATRIX.md` line 13 and `REGRESSION/REGRESSION_PLAN.md` line 67. All are covered by the sentence in Row AM2-F03.
- "reads the source" and "release file" in `PROTOTYPING_PLAYBOOK.md` section 7.3: steps 3 and 6 only.

The frozen `PROPAGATION.tsv` is not edited; this section is the record.

## 6. How it lands, after approval only

Three repair commits on the run branch, one per document, each after the lints pass: `docs(PROTOTYPING_PLAYBOOK): v1.0 - repair QA-F02`, `docs(QAM_PLAYBOOK): v1.1 - repair QA-F03`, `docs(QAM-TEMPLATES): set v0.4 - repair QA-F01`. The last of them is REPAIR_CONTENT_SHA, recorded in `SYNC_HANDOFF.md` section 7. Then one push of the same branch, and the QA Executor retests.

## 7. Entry for map section O, to be written only after approval

It goes directly below the AMENDED-v1 entry. Nothing else in the map changes.

~~~~
- `AMENDED-v2 — <date/time> — Gate Q cycle 1 repairs QA-F01, QA-F02 and QA-F03: one grouped session in the plan template; a separate SHA-256-bound authorization for the step 3 privacy scan, named as the one exception to step 6; under a commit-last ruling the bound candidate is the content manifest until the commit exists. Exact text: UPDATE_MAP_AMENDED-v2.md — re-approved at Gate 2`
~~~~

## 8. Approval

- **Director:** "DIRECTOR DECISION: AMENDED-v2 APPROVED, all four rows as drafted" — 2026-12-25 11:37 Asia/Dhaka, with the draft SHA-256 named. "Both wording choices are confirmed: sentences added, none reworded, and "in this playbook and its templates" stays."
