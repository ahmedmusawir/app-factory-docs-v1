# Recovery State

> Advisory only. Git, the working tree, `_AUDIT/SYNC_*`, the approved map, the intake snapshot and disk are the authority (factory-docs-update D15a).

**Active run:** `SYNC_2026-12-24_cyber-pharma-field-learnings` — December 2026, Cyber Pharma Field Learnings. Seat: Claudy (Sync Engineer). Machine: Windows clone at `C:\_MY_PROJECTS\app-factory-docs-v1`.

Last action: Gate Q `PASS WITH FOLLOW-UP FINDINGS` (QA Lead, 2026-12-25 15:05) at `f913d46`, content V3_CONTENT_SHA `32481f486efd406113d0e69eeede1d14c8868a81`. Closing sweep done on the run branch by the Director's instruction: QA certificate package, `RUN_SUMMARY.md`, handoff section 9, reports; the ten intake files removed from `_INBOX/`; one records commit and one push of `docs/sync-cyber-pharma-field-learnings-2026-12-24`. If origin's branch is still at `f913d46`, the sweep push did not happen: check first.
Pending: NONE for the Engineer. The Director opens the pull request and merges.
Next step: after the merge, refresh local `main` by pull and delete the merged branch. The next sync takes QA-F04, QA-F05, FU-1 to FU-5 and the parked items. Route was LARGE.

- **BASE_SHA (approved):** `bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a` (`main` = `origin/main` on 2026-12-24).
- **Expected dirty set now:** none. `_INBOX/` holds only `.gitkeep`.
- **Six root session files** (ruling K-19): removed in their own commit, `f23b999`.
- **Git authority (ruling K-14):** the Sync Engineer prepares the branch, stages, commits and publishes the approved branch after Gate 4. The Director alone opens the pull request and merges. Never push to `main`.
- **Python:** `%LOCALAPPDATA%\Programs\Python\Python312\python.exe` (3.12.10). Call it by full path; set `PYTHONDONTWRITEBYTECODE=1`.
- **External reference (read-only, never committed):** `C:\_MY_PROJECTS\FACTORY_SYNC_REFERENCE` — eight ZIPs plus `EXECUTED_MODULES\` (two ZIPs), indexed in `REFERENCE_INDEX.md` Parts A and B.
- **Parked:** XB-2026-12-24-01 … -07 and DRIFT-2026-12-24-01 … -05 (map §J and §G). GAP-01 and GAP-06 are closed; GAP-02 … -05 stand.
- **Previous run:** `SYNC_2026-10-15_doctrine-part2` is closed and merged (its remote branch tree equals `main`).
