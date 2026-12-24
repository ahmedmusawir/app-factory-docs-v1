# Recovery State

> Advisory only. Git, the working tree, `_AUDIT/SYNC_*`, the approved map, the intake snapshot and disk are the authority (factory-docs-update D15a).

**Active run:** `SYNC_2026-12-24_cyber-pharma-field-learnings` — December 2026, Cyber Pharma Field Learnings. Seat: Claudy (Sync Engineer). Machine: Windows clone at `C:\_MY_PROJECTS\app-factory-docs-v1`.

Last action: AMENDED-v1 APPROVED by the Director (2026-12-24 19:09) and entered in map section O. Phase 4 started on branch `docs/sync-cyber-pharma-field-learnings-2026-12-24`, created from BASE_SHA.
Pending: finish the local commits of map section N, steps 1 to 6. Read `git log bdeaecf..HEAD` to see which are done; `TOOLS/land.py` takes a first and last step. Then Gate 4.
Next step: STOP at Gate 4. No push before the Director approves publication. `QA_LEAD/QA_EXECUTOR_INSTRUCTIONS.md` is Cody's, after the push. Route LARGE.

- **BASE_SHA (approved):** `bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a` (`main` = `origin/main` on 2026-12-24).
- **Expected dirty set before the checkpoint commit:** `RECOVERY.md`, `session_2026-12-24.md`, `agent_docs/RESPONSES/response_2026-12-24_*`, `agent_docs/SESSIONS/response_2026-12-24_*` (Operator instruction 2026-12-24: reports are also dropped here), `_AUDIT/SYNC_2026-12-24_cyber-pharma-field-learnings/**`, `_INBOX/**`.
- **Six deleted root session files (ruling K-19: intentional, do not restore):** `session_2026-07-07`, `-07-08`, `-07-12`, `-08-05`, `-08-10`, `-09-26`. They go in ONE separate housekeeping commit holding only those six deletions, on the run branch, inside the publication workflow (map §N step 1a). Never mixed into another commit.
- **Git authority (ruling K-14):** the Sync Engineer prepares the branch, stages, commits and publishes the approved branch after Gate 4. The Director alone opens the pull request and merges. Never push to `main`.
- **Python:** `%LOCALAPPDATA%\Programs\Python\Python312\python.exe` (3.12.10). Call it by full path; set `PYTHONDONTWRITEBYTECODE=1`.
- **External reference (read-only, never committed):** `C:\_MY_PROJECTS\FACTORY_SYNC_REFERENCE` — eight ZIPs plus `EXECUTED_MODULES\` (two ZIPs), indexed in `REFERENCE_INDEX.md` Parts A and B.
- **Parked:** XB-2026-12-24-01 … -07 and DRIFT-2026-12-24-01 … -05 (map §J and §G). GAP-01 and GAP-06 are closed; GAP-02 … -05 stand.
- **Previous run:** `SYNC_2026-10-15_doctrine-part2` is closed and merged (its remote branch tree equals `main`).
