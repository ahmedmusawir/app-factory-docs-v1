# Recovery State

> Advisory only. Git, the working tree, `_AUDIT/SYNC_*`, the approved map, the intake snapshot and disk are the authority (factory-docs-update D15a).

**Active run:** `SYNC_2026-12-24_cyber-pharma-field-learnings` — December 2026, Cyber Pharma Field Learnings. Seat: Claudy (Sync Engineer). Machine: Windows clone at `C:\_MY_PROJECTS\app-factory-docs-v1`.

Last action: Gate Q cycle 1 (2026-12-25) found QA-F01, QA-F02 and QA-F03 at `6ac461d`. The Director approved AMENDED-v2; three repair commits made; REPAIR_CONTENT_SHA `f67cb3959eca1e278a25f2255776489752832e06`; records committed; then one push of `docs/sync-cyber-pharma-field-learnings-2026-12-24`. If origin's branch is still at `6ac461d`, the repair push did not happen: check first. CONTENT_SHA stays `796c218f43a8fb50e386dfcd2cf77903a52d89f5`.
Pending: the QA Executor's cycle 2 retest, then the QA Lead's Gate Q verdict. The Engineer makes no commits while QA runs.
Next step: The Director sends Cody the cycle 2 start. After a PASS: the Director's pull request and merge, then the closing sweep on `chore/sync-closeout-…`, and the Engineer's lessons-learned write-up for Jarvis. Do not run `QA_LEAD/QA_EXECUTOR_INSTRUCTIONS.md` or the checker from the Engineer seat. Route LARGE.

- **BASE_SHA (approved):** `bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a` (`main` = `origin/main` on 2026-12-24).
- **Expected dirty set now:** only the ten untracked cargo files in `_INBOX/`; they leave at the closing sweep.
- **Six root session files** (ruling K-19): removed in their own commit, `f23b999`.
- **Git authority (ruling K-14):** the Sync Engineer prepares the branch, stages, commits and publishes the approved branch after Gate 4. The Director alone opens the pull request and merges. Never push to `main`.
- **Python:** `%LOCALAPPDATA%\Programs\Python\Python312\python.exe` (3.12.10). Call it by full path; set `PYTHONDONTWRITEBYTECODE=1`.
- **External reference (read-only, never committed):** `C:\_MY_PROJECTS\FACTORY_SYNC_REFERENCE` — eight ZIPs plus `EXECUTED_MODULES\` (two ZIPs), indexed in `REFERENCE_INDEX.md` Parts A and B.
- **Parked:** XB-2026-12-24-01 … -07 and DRIFT-2026-12-24-01 … -05 (map §J and §G). GAP-01 and GAP-06 are closed; GAP-02 … -05 stand.
- **Previous run:** `SYNC_2026-10-15_doctrine-part2` is closed and merged (its remote branch tree equals `main`).
