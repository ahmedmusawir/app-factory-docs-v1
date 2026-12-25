# Recovery State

> Advisory only. Git, the working tree, `_AUDIT/SYNC_*`, the approved map, the intake snapshot and disk are the authority (factory-docs-update D15a).

**Active run:** `SYNC_2026-12-24_cyber-pharma-field-learnings` — December 2026, Cyber Pharma Field Learnings. Seat: Claudy (Sync Engineer). Machine: Windows clone at `C:\_MY_PROJECTS\app-factory-docs-v1`.

Last action: The Director's eight rulings of 2026-12-25 (ABM, APBM and QAM adopted; BIM retired; 10x Lab reset; mandatory one-shot engineering and two-shot QAM) were drafted as AMENDED-v3, approved at 13:40, and landed in one shot: approval record `26f2384`, then 20 content commits ending at V3_CONTENT_SHA `32481f486efd406113d0e69eeede1d14c8868a81`, then a records commit, then one push of `docs/sync-cyber-pharma-field-learnings-2026-12-24`. If origin's branch is still at `a42fe06`, the push did not happen: check first. Earlier identities stay as history: CONTENT_SHA `796c218`, REPAIR_CONTENT_SHA `f67cb39`.
Pending: the QA Lead's updated acceptance package, the QA Executor's final cycle on V3_CONTENT_SHA, then the Gate Q verdict. The Engineer makes no commits while QA runs.
Next step: The Director sends Cody the final cycle start. After a PASS: the Director's pull request and merge, then the closing sweep on `chore/sync-closeout-…` (the QA Lead's updated package is committed there), and the Engineer's lessons-learned write-up for Jarvis. Do not run `QA_LEAD/QA_EXECUTOR_INSTRUCTIONS.md` or the checker from the Engineer seat. Route LARGE.

- **BASE_SHA (approved):** `bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a` (`main` = `origin/main` on 2026-12-24).
- **Expected dirty set now:** only the ten untracked cargo files in `_INBOX/`; they leave at the closing sweep.
- **Six root session files** (ruling K-19): removed in their own commit, `f23b999`.
- **Git authority (ruling K-14):** the Sync Engineer prepares the branch, stages, commits and publishes the approved branch after Gate 4. The Director alone opens the pull request and merges. Never push to `main`.
- **Python:** `%LOCALAPPDATA%\Programs\Python\Python312\python.exe` (3.12.10). Call it by full path; set `PYTHONDONTWRITEBYTECODE=1`.
- **External reference (read-only, never committed):** `C:\_MY_PROJECTS\FACTORY_SYNC_REFERENCE` — eight ZIPs plus `EXECUTED_MODULES\` (two ZIPs), indexed in `REFERENCE_INDEX.md` Parts A and B.
- **Parked:** XB-2026-12-24-01 … -07 and DRIFT-2026-12-24-01 … -05 (map §J and §G). GAP-01 and GAP-06 are closed; GAP-02 … -05 stand.
- **Previous run:** `SYNC_2026-10-15_doctrine-part2` is closed and merged (its remote branch tree equals `main`).
