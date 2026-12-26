# Recovery State

> Advisory only. Git, the working tree, `_AUDIT/SYNC_*`, the approved map, the intake snapshot and disk are the authority (factory-docs-update D15a).

**Active run:** `SYNC_2026-12-26_factory-support-assets` — factory support asset integration (doc-sync recipe, prototyping support assets, benchmarking playbook with the `stark-bench` skill). Seat: Claudy (Sync Engineer). Machine: Windows clone at `C:\_MY_PROJECTS\app-factory-docs-v1`.

Last action: recon done and one consolidated approval request presented on 2026-12-26 at 12:49 (+06:00). The request is `agent_docs/RESPONSES/response_2026-12-26_124900_support-assets-plan.md`. The exact proposed content is in the run folder under `PROPOSED/`, with `ADOPTION_ROWS.md`, `CONFLICT_REGISTER.md` and `PROPOSED_SHA256SUMS.txt`.
Pending: the Director's reply on rulings R-1 to R-9. Nothing is approved. Nothing is committed. No branch exists for this run.
Next step: on approval, record the rulings verbatim in the run folder, take the intake snapshot, freeze the map, then hand the package to the QA Lead for Gate 3. Route is LARGE.

- **BASE_SHA (proposed, not yet approved):** `baae6c97d9217d79070974ea5c57655600d4afeb` (`main` = `origin/main` on 2026-12-26).
- **Expected dirty set now:** `_AUDIT/SYNC_2026-12-26_factory-support-assets/` (untracked), `session_2026-12-26.md` (untracked), `RECOVERY.md` (modified), `agent_docs/RESPONSES/response_2026-12-26_*` and `agent_docs/SESSIONS/response_2026-12-26_*` (untracked). `_INBOX/` holds only `.gitkeep` and is not used by this run.
- **Intake (outside the repo, never committed as packages):** `C:\_MY_PROJECTS\FACTORY_SYNC_REFERENCE\2026-12-26_SUPPORT_ASSETS\` — three files. The benchmark report PDF inside the benchmarking package must not enter this repository: the Hub is public.
- **Git authority (ruling K-14):** the Sync Engineer prepares the branch, stages, commits and publishes the approved branch after Gate 4. The Director alone opens the pull request and merges. Never push to `main`.
- **Python:** `%LOCALAPPDATA%\Programs\Python\Python312\python.exe` (3.12.10). Call it by full path; set `PYTHONDONTWRITEBYTECODE=1`. Clone with `core.longpaths=true` for rehearsals.
- **Previous run:** `SYNC_2026-12-24_cyber-pharma-field-learnings` is merged as PR #14 by rebase. `main` is `baae6c9`; its tree equals the run branch tree (`973898a`). The run branch `docs/sync-cyber-pharma-field-learnings-2026-12-24` (`789a4d5`) still exists locally and on origin; its deletion is ruling R-9 of the pending request.
- **Carried forward, untouched by this run:** QA-F04, QA-F05, FU-1 to FU-5; XB-2026-12-24-01 … -07; DRIFT-2026-12-24-01 … -05; GAP-02 … -04. GAP-2026-12-24-05 is closed by this run if approved.
