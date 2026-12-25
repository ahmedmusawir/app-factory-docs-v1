# AMENDED-v2 draft: four small wording changes for the three findings

Run `SYNC_2026-12-24_cyber-pharma-field-learnings`. Claudy, Sync Engineer seat. 2026-12-25, 11:25.

The draft is written and nothing else has changed. I edited no canonical file, made no commit and pushed nothing.

- **File:** `_AUDIT/SYNC_2026-12-24_cyber-pharma-field-learnings/UPDATE_MAP_AMENDED-v2.md`, uncommitted.
- **Draft SHA-256:** `de8de8ae89ab5e71190400ad754b7b6182433a55287b0b588dcbbb42b0dbe605`
- **Line numbers** are at the pushed tip, `6ac461d`.

It has four rows in three files. One row replaces a few words. The other three each add one sentence and leave the existing sentences as they are.

## Row AM2-F01, for QA-F01 (AC22)

`03_BUILD_METHODOLOGY/_templates/QAM/QAM_TEST_PLAN.md`, line 87. Replace this span.

Old text:

~~~~
in `<<one session / n sessions>>`, planned for
~~~~

New text:

~~~~
in one grouped session, planned for
~~~~

The playbook's rule at line 260 stands and is not changed.

## Row AM2-F02a, for QA-F02 (AC33)

`03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md`, line 172, step 3. Add one sentence at the end.

Old text:

~~~~
If a privacy scan is required, authorize that limited read separately.
~~~~

New text:

~~~~
If a privacy scan is required, authorize that limited read separately. That authorization is written by the Director and bound to the file by SHA-256, and the scan program checks it and the file's hash before it reads, and refuses otherwise.
~~~~

## Row AM2-F02b, for QA-F02 (AC33)

Same file, line 175, step 6. Add one sentence at the end.

Old text:

~~~~
The refusal is demonstrated on stand-ins.
~~~~

New text:

~~~~
The refusal is demonstrated on stand-ins. The scan in step 3 is the one exception: it runs before the release exists and checks its own authorization instead.
~~~~

## Row AM2-F03, for QA-F03 (AC35)

`03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md`, line 227. Add one sentence at the end of the paragraph "Certify by content when the Director commits last".

Old text:

~~~~
Certification still waits for the commit and the check.
~~~~

New text:

~~~~
Certification still waits for the commit and the check. Under such a ruling, until the commit exists, "bound candidate", "bound commit" and "bound commits" in this playbook and its templates mean the content manifest, and a check against them is a check that the files match the manifest.
~~~~

Lines 235, 236, 248 and 254 use those terms and do not change. The default for every other run is unchanged, because the sentence applies only "under such a ruling".

## Two choices I made, for you to confirm or change

1. **I added sentences and reworded none.** The sentences already in steps 3 and 6 came word for word from the intake. A shorter fix for step 6 exists: add the one word "other", so it reads "Every other program that reads the source". It would change an intake sentence, so I did not propose it. Say so if you prefer it.
2. **Row AM2-F03 says "in this playbook and its templates".** Two templates use the same terms: `QAM_PREFLIGHT.md` at lines 17 and 18, and `REGRESSION_PLAN.md` at line 67. With those three words, the one sentence covers them, and no template changes for this finding. If you want the rule kept to the playbook only, I remove the three words.

## Within your limits

- **Files:** all three are already on the touch list.
- **Unchanged:** versions, dates, Version History, CHANGELOG, MANIFEST, archives, headings and labels.
- **Section L:** no protected passage is touched.
- **Frozen files:** the map's wording files are not edited. The amendment says it governs where they differ.

## After you approve

1. I record your approval in the amendment and add its one entry to map section O, below the AMENDED-v1 entry.
2. I make three repair commits, one per document, with the lints run before each.
3. I record the repair in handoff section 7 and push the same branch once.
4. Cody retests with the QA Lead's checker version 3.

One note for the QA Lead: checker version 2 expects exactly one amendment entry in section O. The AMENDED-v2 entry will be a second line starting "- `AMENDED-v2 — ", so version 3 needs to allow for it. The exact entry is in section 7 of the draft.

Do you approve AMENDED-v2, all four rows as drafted, so I can record the approval, make the three repair commits and push the branch `docs/sync-cyber-pharma-field-learnings-2026-12-24`?
