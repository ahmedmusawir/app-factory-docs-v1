# RUN SUMMARY — cyber-pharma-field-learnings — 2026-12-24

> Closing record of the LARGE synchronization run `SYNC_2026-12-24_cyber-pharma-field-learnings`. Written by Claudy (Sync Engineer) at the closing sweep, 2026-12-25. Details live in `SYNC_HANDOFF.md`, `GATE_Q_REPORT.md` and `QA_MATRIX.md`; this file points to them and does not repeat them.

## Identity

| Field | Value |
|---|---|
| Branch | `docs/sync-cyber-pharma-field-learnings-2026-12-24` |
| BASE_SHA | `bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a` |
| CONTENT_SHA (Gate 4) | `796c218f43a8fb50e386dfcd2cf77903a52d89f5` |
| REPAIR_CONTENT_SHA (cycle 1 repair, AMENDED-v2) | `f67cb3959eca1e278a25f2255776489752832e06` |
| **V3_CONTENT_SHA (final content, AMENDED-v3)** | `32481f486efd406113d0e69eeede1d14c8868a81` |
| Tip certified at Gate Q | `f913d4659125654d214ce93c553a896fedccc2b8` |
| Pushed tip after the sweep | The commit that holds this file; a commit cannot name itself. Read it from the remote branch |
| Pull request | Opened and merged by the Director after this commit. Its number is not known here |
| Gate Q verdict | `PASS WITH FOLLOW-UP FINDINGS`, QA Lead, 2026-12-25 15:05 Asia/Dhaka; 71 of 71 criteria |
| QA cycles | 1 (three failures), 2 (repair, proven inside cycle 3), 3 (pass) |

## Dispositions

- 111 ledger IDs, `IN-2026-12-24-001` to `-111`. The per-ID table is `SYNC_HANDOFF.md` section 2, equal to map section A (Gate Q, AC1).
- 104 IDs drive a change: **ENCODED** in the pull request the Director opens from this branch.
- `-001` to `-004`: **NO-CHANGE** (approved at Gate 2, 2026-12-24).
- `-107` to `-109`: **RETURNED** to the project (approved at Gate 2, 2026-12-24).
- The Director's rulings 1 to 8 of 2026-12-25: **ENCODED** under AMENDED-v3.
- `INTAKE_SNAPSHOT/` is unchanged since Gate 1 and carries no stamp.

## Documents

- **New:** `PROTOTYPING_PLAYBOOK` 1.0, `ABM_PLAYBOOK` 1.1, `APBM_PLAYBOOK` 1.1.
- **Retired:** `BIM_PLAYBOOK`, final version 1.1 in `_ARCHIVE/`.
- **Bumped:** `SOFTWARE_FACTORY_PLAYBOOK` 1.5, `APP_FACTORY_BLUEPRINT` 2.3, `ARCHITECT_PLAYBOOK` 2.4, `ENGINEER_PLAYBOOK` 1.4, `RECON_QUESTIONNAIRE` 0.7, `QAM_PLAYBOOK` 1.1, `RRM_PLAYBOOK` 1.1, `DEPLOYMENT_PLAYBOOK` 1.1, `QA_PLAYBOOK` 1.3, `TESTING_PLAYBOOK` 2.3, `FEAT_PLAYBOOK` 1.2, `BUG_FIX_PLAYBOOK` 1.2, `FFM_PLAYBOOK` 1.4, `STRIPE_SUBSCRIPTIONS_PLAYBOOK` 1.3, `DATABASE_MANUAL` 1.3, `STATE_MANAGEMENT_MANUAL` 1.4, `UI_UX_BUILDING_MANUAL` 1.6, `AUTH_MANUAL` 1.6.
- **Templates:** QAM template set v0.4, landed and certified as landed; not yet reviewed by the QA Lead for adoption (XB-2026-12-24-06).
- **Assets:** one workflow reference and its diagram renamed to `ABM_APBM_WORKFLOW`, version 1.1.
- **Index:** MANIFEST 36 documents; the lints count 38 live docs.
- **10x Lab:** `.gitkeep` only.

## Overrides and Director rulings on procedure

- K-19: six historical root session files removed in a named housekeeping commit.
- K-14: the Sync Engineer's Git work in the Hub; never carried to application repositories.
- Gate 4 approved on condition of three record fixes, made in one records-only commit before the first push.
- Three pushes of the run branch before this sweep, each ordered by the Director: Gate 4, the cycle 1 repair, AMENDED-v3.
- The `__pycache__` file in the cycle 2 QA Lead package was left out by ruling.
- **This sweep runs before the merge, on the run branch**, by the Director's instruction of 2026-12-25 and as the Gate Q certificate expects. The skill's Phase 9 puts it after the merge on a separate branch. Recorded here as an override, not as a change to the skill.

## Sweep

- `_INBOX/`: the ten intake files removed from the working folder. Each was compared first with its committed copy in `INTAKE_SNAPSHOT/` and was equal by Git object. They were never tracked. `.gitkeep` stays.
- QA records committed unchanged from `SYNC_2026-12-24_GATE_Q_CERTIFICATE_a01.zip`, SHA-256 `863b53f64b3b644f8478f2b06dfb63d81acb21f6299553a98cdb9ad2ebe630a1`: `GATE_Q_REPORT.md`, `QA_MATRIX.md`, `QA_EVIDENCE/`, `QA_LEAD/CYCLE3/`, `GATE_Q_PACKAGE_SHA256SUMS.txt`. 40 files; nothing already present was replaced.
- External reference ZIPs in `C:\_MY_PROJECTS\FACTORY_SYNC_REFERENCE`: untouched, never committed. The temporary extractions outside the repository are removed after the push.
- No doctrine release tag was cut. That decision is the Director's, after the merge.

## Left for after the merge

- Refresh local `main` by pull, and delete the merged branch locally and on the remote. The Director's call.
- Eight old remote branches (DRIFT-2026-12-24-02) are unchanged by this run.

## Carried to the next sync

- **Follow-up findings from Gate Q:** QA-F04, QA-F05, FU-1 to FU-5 (`GATE_Q_REPORT.md`).
- **Parked:** XB-2026-12-24-01 to -07; DRIFT-2026-12-24-01 to -05; GAP-02 to -05.
- **Skill candidates:** S-1 to S-27 in `OPERATOR_RECIPE_NOTES.md`. None was applied to the skill in this run.
- **For `examples/`:** `TOOLS/amend_v3.py` with `land_v3.py` as a worked pattern for an amendment that is built, rehearsed and landed by script.
