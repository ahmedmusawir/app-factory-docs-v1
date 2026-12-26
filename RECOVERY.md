# Recovery State

> Advisory only. Git, the working tree, `_AUDIT/SYNC_*`, the approved map, the intake snapshot and disk are the authority (factory-docs-update D15a).

**Active run:** `SYNC_2026-12-26_factory-support-assets` — factory support asset integration (doc-sync recipe, prototyping support assets, benchmarking playbook with the `stark-bench` skill). Seat: Claudy (Sync Engineer). Machine: Windows clone at `C:\_MY_PROJECTS\app-factory-docs-v1`.

Last action: content landed and the run branch `docs/sync-factory-support-assets-2026-12-26` pushed once, on 2026-12-26 (+06:00), under the Director's one-time exception to the approval and independent QA cycle (`_AUDIT/SYNC_2026-12-26_factory-support-assets/DIRECTOR_RULING_2026-12-26.md`). CONTENT_SHA `9050748ed24240af8408c45ba7478f934c373985`. One records commit follows it. If origin has no such branch, the push did not happen: check first.
Pending: NONE for the Engineer. The Director opens the pull request and merges (rebase-and-merge). This run has no independent QA certification and claims none.
Next step: after the merge, refresh local `main` by pull, compare trees (a rebase changes commit ids), delete the run branch, close the records.

- **BASE_SHA:** `baae6c97d9217d79070974ea5c57655600d4afeb` (`main` = `origin/main` on 2026-12-26).
- **Expected dirty set now:** none.
- **Intake (outside the repo, never committed):** `C:\_MY_PROJECTS\FACTORY_SYNC_REFERENCE\2026-12-26_SUPPORT_ASSETS\`. The benchmark report PDF there must not enter this repository: the Hub is public. `_ENGINEER_PRIVATE\` there holds the unsanitized skill diff and the private-string list for the scan.
- **Git authority (ruling K-14):** the Sync Engineer prepares the branch, stages, commits and publishes the approved branch. The Director alone opens the pull request and merges. Never push to `main`.
- **Python:** `%LOCALAPPDATA%\Programs\Python\Python312\python.exe` (3.12.10). Call it by full path; set `PYTHONDONTWRITEBYTECODE=1`. Clone with `core.longpaths=true` for rehearsals.
- **Standing request (2026-12-26):** every report and package zip is also copied to the Windows Downloads folder.
- **Open after this run:** XB-2026-12-26-01 (skill v0.1 still installed in the Director's Claude account); FU-2026-12-26-01 … -04 (`RUN_SUMMARY.md` section 8). The merged December branch still exists on origin; the local copy is deleted.
- **Carried forward, untouched:** QA-F04, QA-F05, FU-1 to FU-5; XB-2026-12-24-01 … -07; DRIFT-2026-12-24-01 … -05; GAP-02 … -04. GAP-2026-12-24-05 is closed by this run.
- **Previous run:** `SYNC_2026-12-24_cyber-pharma-field-learnings`, merged as PR #14 by rebase.
