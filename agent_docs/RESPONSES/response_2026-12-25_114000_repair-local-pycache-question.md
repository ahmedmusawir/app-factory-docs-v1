# Repair committed locally; one question before the push

Run `SYNC_2026-12-24_cyber-pharma-field-learnings`. Claudy, Sync Engineer seat. 2026-12-25, 11:40.

Steps 1 to 4 are done, exactly as written. I stopped at step 5 because of one file in the ZIP. Nothing is pushed.

## The question

The ZIP's `QA_LEAD` folder contains a sixth file that the others don't account for:

`QA_LEAD/__pycache__/gate_q_check.cpython-313.pyc`

- **What it is:** a compiled copy of the checker. Python wrote it when the QA Lead ran the checker on its own machine.
- **Why I stopped:** step 5 says to replace the folder with the ZIP's folder, unchanged. That would commit this file to the public repository.
- **Why it looks like an accident:** it is not in the ZIP's own `SHA256SUMS.txt`, so nothing verifies it. It is a binary nobody can review, it holds a folder path from the QA Lead's machine, and the repository has no other compiled files.
- **Does Cody need it:** no. His instructions run the checker from the `.py` file, and Python ignores this file when a script is run that way.

**My recommendation:** install the five listed files and the checksum file, and leave the `__pycache__` folder out. The five files and their checksums stay byte for byte as the QA Lead sent them.

## What is done

1. **ZIP verified.** SHA-256 `cb0e040c…875d` matches, and all five inner checksums pass.
2. **Approval recorded** in `UPDATE_MAP_AMENDED-v2.md`. It holds exactly four new-text blocks, in the AMENDED-v1 format. Approved SHA-256: `8d87d7d148d5d5e00f964efb756c681f6789dd25a9d88f48949e2d5b22dde9d9`.
3. **Map entry added** in section O, on the line directly below the AMENDED-v1 entry. Nothing else in the map changed: with both entries taken out, the file still has its frozen hash. These two steps are in commit `4e338a2`, with a small `AMENDED-v2_IDENTITY.md` that records the new hashes.
4. **Three repair commits**, lints passing before each:
   - `863f275` `docs(QAM-TEMPLATES): repair QA-F01 - one grouped session in the walkthrough plan [AMENDED-v2]`
   - `5544f78` `docs(PROTOTYPING_PLAYBOOK): repair QA-F02 - separate authorization for the step 3 privacy scan [AMENDED-v2]`
   - `f67cb39` `docs(QAM_PLAYBOOK): repair QA-F03 - one identity rule for a commit-last run [AMENDED-v2]`

**REPAIR_CONTENT_SHA:** `f67cb3959eca1e278a25f2255776489752832e06`

Each committed file equals the pushed file with only the approved text changed: four lines in three files. No version, date, Version History, CHANGELOG, MANIFEST or archive changed.

## What is left

Step 5: install the QA Lead's folder, fill handoff section 7, and commit those records. Step 6: confirm only run records follow the repair, then push once. Step 7: report the pushed tip.

Should I leave the `__pycache__` folder out, install the QA Lead's other six files unchanged, and then finish steps 5 to 7, including the one push of `docs/sync-cyber-pharma-field-learnings-2026-12-24`?
