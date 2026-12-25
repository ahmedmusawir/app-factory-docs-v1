# Recovery State

> Advisory only. Git, the working tree, `_AUDIT/SYNC_*`, the approved map, the intake snapshot and disk are the authority (factory-docs-update D15a).

**Active run:** `SYNC_2026-12-24_cyber-pharma-field-learnings` — December 2026, Cyber Pharma Field Learnings. Seat: Claudy (Sync Engineer). Machine: Windows clone at `C:\_MY_PROJECTS\app-factory-docs-v1`.

Last action: Gate 4 approved by the Director on 2026-12-25. Record corrections committed (`9962e44`), then the Gate 4 record commit, then the one push of `docs/sync-cyber-pharma-field-learnings-2026-12-24`. CONTENT_SHA `796c218f43a8fb50e386dfcd2cf77903a52d89f5`. If the branch is not on origin, the push did not happen: check before anything else.
Pending: independent QA by the QA Executor (Cody), then Gate Q. The Engineer makes no commits while QA runs.
Next step: The Director launches the QA Executor in a fresh session, with the start message in `QA_LEAD/QA_EXECUTOR_INSTRUCTIONS.md` section 7. Do not run those instructions from the Engineer seat. After QA: bounded repairs if routed, Gate Q, the Director's pull request and merge, then the closing sweep. Route LARGE.

- **BASE_SHA (approved):** `bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a` (`main` = `origin/main` on 2026-12-24).
- **Expected dirty set now:** only the ten untracked cargo files in `_INBOX/`; they leave at the closing sweep.
- **Six root session files** (ruling K-19): removed in their own commit, `f23b999`.
- **Git authority (ruling K-14):** the Sync Engineer prepares the branch, stages, commits and publishes the approved branch after Gate 4. The Director alone opens the pull request and merges. Never push to `main`.
- **Python:** `%LOCALAPPDATA%\Programs\Python\Python312\python.exe` (3.12.10). Call it by full path; set `PYTHONDONTWRITEBYTECODE=1`.
- **External reference (read-only, never committed):** `C:\_MY_PROJECTS\FACTORY_SYNC_REFERENCE` — eight ZIPs plus `EXECUTED_MODULES\` (two ZIPs), indexed in `REFERENCE_INDEX.md` Parts A and B.
- **Parked:** XB-2026-12-24-01 … -07 and DRIFT-2026-12-24-01 … -05 (map §J and §G). GAP-01 and GAP-06 are closed; GAP-02 … -05 stand.
- **Previous run:** `SYNC_2026-10-15_doctrine-part2` is closed and merged (its remote branch tree equals `main`).
