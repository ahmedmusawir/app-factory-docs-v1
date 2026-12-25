# SYNC_HANDOFF — cyber-pharma-field-learnings — 2026-12-24

> **Engineering to QA claim package.** A handoff is claims to verify, never proof. Written by Claudy (Sync Engineer) after the last content commit and before Gate 4. It names CONTENT_SHA and never the SHA of the commit that holds this file. The QA Executor records QA_START_SHA from the remote after the push.

## 0. Identity

| Field | Value |
|---|---|
| Run ID | `SYNC_2026-12-24_cyber-pharma-field-learnings` |
| Branch | `docs/sync-cyber-pharma-field-learnings-2026-12-24` (local; not pushed when this was written) |
| BASE_SHA | `bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a` |
| **CONTENT_SHA** | `796c218f43a8fb50e386dfcd2cf77903a52d89f5` |
| Approved artifacts | `UPDATE_MAP.md` revision 3, APPROVED (Gate 2, 2026-12-24 17:39) + `UPDATE_MAP_AMENDED-v1.md`, APPROVED (2026-12-24 19:09) + `UPDATE_MAP_AMENDED-v2.md`, APPROVED (2026-12-25 11:37, the Gate Q cycle 1 repair, section 7) + `UPDATE_MAP_AMENDED-v3.md`, APPROVED (2026-12-25 13:40, Director rulings 1 to 8, section 7); `DOCSET_SYNC_ACCEPTANCE_SPEC.md`, APPROVED (Gate 3, 2026-12-24 18:10). Times are Asia/Dhaka |
| Intake snapshot | `_AUDIT/SYNC_2026-12-24_cyber-pharma-field-learnings/INTAKE_SNAPSHOT/` — ten files, committed in `21b8a05` with the received bytes; not changed since |
| Path | LARGE |

## 1. Candidate files

| Path | Kind | Version live → new | Contributing IDs and rulings | Commit |
|---|---|---|---|---|
| `03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md` | new canonical | — → 1.0 | IN-2026-12-24-005, -006, -084 … -105; K-01, K-02, K-21 | `b815150` |
| `04_REFERENCE_MANUALS/STRIPE_SUBSCRIPTIONS_PLAYBOOK.md` | canonical edit | 1.2 → 1.3 | IN-2026-12-24-027 … -033, -050, -052, -079 | `f193a33` |
| `03_BUILD_METHODOLOGY/DEPLOYMENT_PLAYBOOK.md` | canonical edit | 1.0 → 1.1 | IN-2026-12-24-071 … -073, -075, -082, -083; RUL-16 (K-14), RUL-17 (K-20) | `dae6d2c` |
| `03_BUILD_METHODOLOGY/RRM_PLAYBOOK.md` | canonical edit | 1.0 → 1.1 | IN-2026-12-24-012, -023, -044, -055 … -057, -074, -077, -081, -111; K-04, SA-2 | `a042c73` |
| `03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md` | canonical edit | 1.0 → 1.1 | IN-2026-12-24-007 … -011, -014, -015, -017, -018, -020 … -025, -041 … -055, -058 … -070, -074 … -076, -078 … -081, -083, -087, -091, -093, -101, -110, -111; K-03, K-04, K-05, K-13, K-15, K-18, SA-1, SA-2 | `6ab2c63` |
| `04_REFERENCE_MANUALS/DATABASE_MANUAL.md` | canonical edit | 1.2 → 1.3 | IN-2026-12-24-034 | `e372368` |
| `04_REFERENCE_MANUALS/STATE_MANAGEMENT_MANUAL.md` | canonical edit | 1.3 → 1.4 | IN-2026-12-24-038 | `b40f120` |
| `05_DESIGN_SYSTEM/UI_UX_BUILDING_MANUAL.md` | canonical edit | 1.5 → 1.6 | IN-2026-12-24-039, -040 | `20d43da` |
| `04_REFERENCE_MANUALS/AUTH_MANUAL.md` | canonical edit | 1.5 → 1.6 | IN-2026-12-24-035 … -037, -082; K-16 | `b5a967f` |
| `03_BUILD_METHODOLOGY/QA_PLAYBOOK.md` | canonical edit | 1.2 → 1.3 | IN-2026-12-24-016, -017, -019, -048, -072, -082, -084, -094, -099, -106, -111; SA-2; AMENDED-v1 | `9cb8ff9` |
| `02_PIPELINE_AGENTS/ARCHITECT_PLAYBOOK.md` | canonical edit | 2.3 → 2.4 | IN-2026-12-24-019, -084, -088, -104, -111; SA-2 | `51f906a` |
| `02_PIPELINE_AGENTS/ENGINEER_PLAYBOOK.md` | canonical edit | 1.3 → 1.4 | IN-2026-12-24-011, -013, -056, -067, -071, -086, -089, -111; K-17, SA-2 | `adb8e14` |
| `01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md` | canonical edit | 1.4 → 1.5 | IN-2026-12-24-026, -084, -106; K-02 | `9f9f6de` |
| `03_BUILD_METHODOLOGY/TESTING_PLAYBOOK.md` | canonical edit | 2.2 → 2.3 | IN-2026-12-24-016, -051, -067, -111; SA-2 | `1a011a1` |
| `03_BUILD_METHODOLOGY/_templates/QAM/` (25 files changed, 3 new) | template set | v0.3 → v0.4 | IN-2026-12-24-008, -009, -011, -014, -020, -022, -025, -043, -045, -046, -048, -050, -052, -059, -060, -062, -065, -067, -078, -110, -111; K-18, SA-1, SA-2; AMENDED-v1 | `8db00c1` |
| `_ARCHIVE/` (13 documents) and `_ARCHIVE/QAM_TEMPLATES_v0_3/` (25 files) | archive | — | — | with the document or set each belongs to |
| `_INBOX/.gitkeep` | infra | new | Director approval, 2026-12-24 | `e778428` |
| `MANIFEST.md`, `CHANGELOG.md` | infra | Date only | — | every document commit; derived fields `796c218` |
| six `session_2026-*.md` files at the root | deleted | — | Ruling K-19 | `f23b999` |

## 2. Disposition table

One row for each of the 111 IDs, with the outcome of map section A. Tally: NO CANONICAL CHANGE: 4 · CHANGE, merged into the new document: 2 · CHANGE: 99 · CHANGE + NO-CHANGE: 2 · CHANGE + REJECTED: 1 · SPLIT: 3.

| ID | Class | Disposition | Where it landed, or the ruling |
|---|---|---|---|
| IN-2026-12-24-001 | 7 — SUPPORTING | NO CANONICAL CHANGE — preserved in INTAKE_SNAPSHOT/ | preserved in `INTAKE_SNAPSHOT/`; nothing landed |
| IN-2026-12-24-002 | 7 — SUPPORTING | NO CANONICAL CHANGE — preserved in INTAKE_SNAPSHOT/ | preserved in `INTAKE_SNAPSHOT/`; nothing landed |
| IN-2026-12-24-003 | 7 — SUPPORTING | NO CANONICAL CHANGE — preserved in INTAKE_SNAPSHOT/ | preserved in `INTAKE_SNAPSHOT/`; nothing landed |
| IN-2026-12-24-004 | 7 — SUPPORTING | NO CANONICAL CHANGE — preserved in INTAKE_SNAPSHOT/ | preserved in `INTAKE_SNAPSHOT/`; nothing landed |
| IN-2026-12-24-005 | 3 — NEW CANONICAL DOCUMENT | CHANGE — merged into the new document (rulings K-01, K-02) | PROTOTYPING_PLAYBOOK |
| IN-2026-12-24-006 | 3 — NEW CANONICAL DOCUMENT | CHANGE — merged into the new document (rulings K-01, K-02) | PROTOTYPING_PLAYBOOK |
| IN-2026-12-24-007 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-01) |
| IN-2026-12-24-008 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-15, QAM-15b); QAM template set (TPL-13); confirmed with the template amendment (Gate 2 conditional approval, option a) |
| IN-2026-12-24-009 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-12); QAM template set (TPL-01a) |
| IN-2026-12-24-010 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-13); one evidence line not supported by the records; rule kept |
| IN-2026-12-24-011 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | ENGINEER_PLAYBOOK (ENG-01); QAM_PLAYBOOK (QAM-05); QAM template set (TPL-09a); 10x Lab part parked XB-01 |
| IN-2026-12-24-012 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE + NO-CHANGE | RRM_PLAYBOOK (RRM-01); first paragraph already true at RRM_PLAYBOOK.md:87 (NO-CHANGE proposal); 10x Lab part parked XB-01 |
| IN-2026-12-24-013 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | ENGINEER_PLAYBOOK (ENG-01); rehearsal bounded to disposable, isolated clones (ruling K-17) |
| IN-2026-12-24-014 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-09); QAM template set (TPL-02a, TPL-10a) |
| IN-2026-12-24-015 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-21) |
| IN-2026-12-24-016 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QA_PLAYBOOK (QA-02); TESTING_PLAYBOOK (TEST-01) |
| IN-2026-12-24-017 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-14); QA_PLAYBOOK (QA-05); timing words not landed; see SA-1 |
| IN-2026-12-24-018 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-06) |
| IN-2026-12-24-019 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QA_PLAYBOOK (QA-01); ARCHITECT_PLAYBOOK (ARCH-02); cited incident not in the records; rule proposed on the journal alone |
| IN-2026-12-24-020 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-10); QAM template set (TPL-04a, TPL-05a); 10x Lab part parked XB-01 |
| IN-2026-12-24-021 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-04); cited incident not in the records |
| IN-2026-12-24-022 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE + REJECTED | QAM_PLAYBOOK (QAM-21, QAM-19); QAM template set (TPL-07b); cleanup sequence lands; credential-file relocation REJECTED by the Director (ruling K-13; Row QAM-18 withdrawn) |
| IN-2026-12-24-023 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-23); RRM_PLAYBOOK (RRM-05); its two routes replaced by the Director's narrow cosmetic exception (ruling 16) |
| IN-2026-12-24-024 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-20); purpose lands; mechanism superseded by QDB-14 (evidence in row) |
| IN-2026-12-24-025 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-09); QAM template set (TPL-02b) |
| IN-2026-12-24-026 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | SOFTWARE_FACTORY_PLAYBOOK (SFP-01); wording replaced by the approved text (Gate 2 conditional approval) |
| IN-2026-12-24-027 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | STRIPE_SUBSCRIPTIONS_PLAYBOOK (STRIPE-01); dated field note (K-06) |
| IN-2026-12-24-028 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | STRIPE_SUBSCRIPTIONS_PLAYBOOK (STRIPE-01); dated field note (K-06) |
| IN-2026-12-24-029 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | STRIPE_SUBSCRIPTIONS_PLAYBOOK (STRIPE-01); dated field note (K-06) |
| IN-2026-12-24-030 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | STRIPE_SUBSCRIPTIONS_PLAYBOOK (STRIPE-01); dated field note (K-06) |
| IN-2026-12-24-031 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | STRIPE_SUBSCRIPTIONS_PLAYBOOK (STRIPE-01); dated field note (K-06) |
| IN-2026-12-24-032 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | STRIPE_SUBSCRIPTIONS_PLAYBOOK (STRIPE-01); dated field note (K-06) |
| IN-2026-12-24-033 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | STRIPE_SUBSCRIPTIONS_PLAYBOOK (STRIPE-01); dated field note (K-06) |
| IN-2026-12-24-034 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | DATABASE_MANUAL (DB-01); dated field note (K-06) |
| IN-2026-12-24-035 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | AUTH_MANUAL (AUTH-01); dated field note (K-06) |
| IN-2026-12-24-036 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | AUTH_MANUAL (AUTH-01); dated field note (K-06) |
| IN-2026-12-24-037 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | AUTH_MANUAL (AUTH-01); dated field note; conflicts with a live route example (K-16) |
| IN-2026-12-24-038 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | STATE_MANAGEMENT_MANUAL (STATE-01); dated field note (K-06) |
| IN-2026-12-24-039 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | UI_UX_BUILDING_MANUAL (UIUX-01); dated field note; engineering proof only |
| IN-2026-12-24-040 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | UI_UX_BUILDING_MANUAL (UIUX-01); dated field note; engineering proof only |
| IN-2026-12-24-041 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-16) |
| IN-2026-12-24-042 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-15) |
| IN-2026-12-24-043 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-17); QAM template set (TPL-14a, TPL-14b, TPL-14c, TPL-14d, TPL-14e, TPL-14f, TPL-14g, TPL-14h, TPL-14i); its wording replaced by the Director's standing QA Executor authority (ruling 15); Q4 dispatch reconciled in the templates (open reading 1) |
| IN-2026-12-24-044 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-02, QAM-17); RRM_PLAYBOOK (RRM-02); ruling K-04; narrowed to the recorded form |
| IN-2026-12-24-045 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-09, QAM-10); QAM template set (TPL-03a, TPL-04b) |
| IN-2026-12-24-046 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-07); QAM template set (TPL-01c); ruling K-03 |
| IN-2026-12-24-047 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-07) |
| IN-2026-12-24-048 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-14, QAM-08); QA_PLAYBOOK (QA-05); QAM template set (TPL-03d) |
| IN-2026-12-24-049 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-08) |
| IN-2026-12-24-050 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-08); STRIPE_SUBSCRIPTIONS_PLAYBOOK (STRIPE-02); QAM template set (TPL-03b); 10x Lab part parked XB-01 |
| IN-2026-12-24-051 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-08); TESTING_PLAYBOOK (TEST-01); template field already exists (AC_EVIDENCE_MATRIX.md:11) |
| IN-2026-12-24-052 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-08, QAM-05); STRIPE_SUBSCRIPTIONS_PLAYBOOK (STRIPE-02); QAM template set (TPL-09b) |
| IN-2026-12-24-053 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE + NO-CHANGE | QAM_PLAYBOOK (QAM-03, QAM-04); items 1, 2, 4 land; item 3 NOT landed (contradicted by a recorded Director ruling); 10x Lab part parked XB-01 |
| IN-2026-12-24-054 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-20) |
| IN-2026-12-24-055 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | RRM_PLAYBOOK (RRM-02); QAM_PLAYBOOK (QAM-17) |
| IN-2026-12-24-056 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | RRM_PLAYBOOK (RRM-02); ENGINEER_PLAYBOOK (ENG-02) |
| IN-2026-12-24-057 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | RRM_PLAYBOOK (RRM-02) |
| IN-2026-12-24-058 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-17) |
| IN-2026-12-24-059 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-22); QAM template set (TPL-06) |
| IN-2026-12-24-060 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-09, QAM-21); QAM template set (TPL-07a) |
| IN-2026-12-24-061 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-19) |
| IN-2026-12-24-062 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-24); QAM template set (TPL-05b, TPL-05c, TPL-10b) |
| IN-2026-12-24-063 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-04) |
| IN-2026-12-24-064 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-16) |
| IN-2026-12-24-065 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-06, QAM-12); QAM template set (TPL-01b) |
| IN-2026-12-24-066 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-04); ruling K-05 |
| IN-2026-12-24-067 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | ENGINEER_PLAYBOOK (ENG-01); QAM_PLAYBOOK (QAM-05, QAM-13); TESTING_PLAYBOOK (TEST-01); QAM template set (TPL-08) |
| IN-2026-12-24-068 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-13); lands as the Director-granted exception |
| IN-2026-12-24-069 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-15) |
| IN-2026-12-24-070 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-04); cited incident not in the records |
| IN-2026-12-24-071 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | DEPLOYMENT_PLAYBOOK (DEP-01); ENGINEER_PLAYBOOK (ENG-02) |
| IN-2026-12-24-072 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | DEPLOYMENT_PLAYBOOK (DEP-01); QA_PLAYBOOK (QA-04) |
| IN-2026-12-24-073 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | DEPLOYMENT_PLAYBOOK (DEP-01) |
| IN-2026-12-24-074 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-06); RRM_PLAYBOOK (RRM-01); high-risk: merge and Git governance |
| IN-2026-12-24-075 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-23); DEPLOYMENT_PLAYBOOK (DEP-01); approved with eight mandatory conditions as the alternative procedure (ruling K-15) |
| IN-2026-12-24-076 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-11) |
| IN-2026-12-24-077 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | RRM_PLAYBOOK (RRM-04); 10x Lab part parked XB-01 |
| IN-2026-12-24-078 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-08, QAM-22); QAM template set (TPL-03c) |
| IN-2026-12-24-079 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-08); STRIPE_SUBSCRIPTIONS_PLAYBOOK (STRIPE-02); 10x Lab part parked XB-01 |
| IN-2026-12-24-080 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-14) |
| IN-2026-12-24-081 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-02, QAM-17); RRM_PLAYBOOK (RRM-02); ruling K-04; narrowed to the recorded form |
| IN-2026-12-24-082 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QA_PLAYBOOK (QA-06); AUTH_MANUAL (AUTH-01); DEPLOYMENT_PLAYBOOK (DEP-01); high-risk: auth |
| IN-2026-12-24-083 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-19); DEPLOYMENT_PLAYBOOK (DEP-01) |
| IN-2026-12-24-084 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | PROTOTYPING_PLAYBOOK; SOFTWARE_FACTORY_PLAYBOOK (SFP-02); ARCHITECT_PLAYBOOK (ARCH-01); QA_PLAYBOOK (QA-03); rulings K-01, K-02 |
| IN-2026-12-24-085 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | PROTOTYPING_PLAYBOOK |
| IN-2026-12-24-086 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | PROTOTYPING_PLAYBOOK; ENGINEER_PLAYBOOK (ENG-02); one sentence not carried (conflicts with ENGINEER_PLAYBOOK §15) |
| IN-2026-12-24-087 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | PROTOTYPING_PLAYBOOK; QAM_PLAYBOOK (QAM-08) |
| IN-2026-12-24-088 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | PROTOTYPING_PLAYBOOK; ARCHITECT_PLAYBOOK (ARCH-01) |
| IN-2026-12-24-089 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | PROTOTYPING_PLAYBOOK; ENGINEER_PLAYBOOK (ENG-02) |
| IN-2026-12-24-090 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | PROTOTYPING_PLAYBOOK |
| IN-2026-12-24-091 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | PROTOTYPING_PLAYBOOK; QAM_PLAYBOOK (QAM-04); HANDOFF_PACKAGE_PLAYBOOK: no change (conflicts with that package's design) |
| IN-2026-12-24-092 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | PROTOTYPING_PLAYBOOK |
| IN-2026-12-24-093 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | PROTOTYPING_PLAYBOOK; QAM_PLAYBOOK (QAM-04); ruling K-05 |
| IN-2026-12-24-094 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | PROTOTYPING_PLAYBOOK; QA_PLAYBOOK (QA-06); high-risk: protected data; extension to modules flagged |
| IN-2026-12-24-095 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | PROTOTYPING_PLAYBOOK |
| IN-2026-12-24-096 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | PROTOTYPING_PLAYBOOK |
| IN-2026-12-24-097 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | PROTOTYPING_PLAYBOOK |
| IN-2026-12-24-098 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | PROTOTYPING_PLAYBOOK |
| IN-2026-12-24-099 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | PROTOTYPING_PLAYBOOK; QA_PLAYBOOK (QA-03) |
| IN-2026-12-24-100 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | PROTOTYPING_PLAYBOOK |
| IN-2026-12-24-101 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | PROTOTYPING_PLAYBOOK; QAM_PLAYBOOK (QAM-22) |
| IN-2026-12-24-102 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | PROTOTYPING_PLAYBOOK |
| IN-2026-12-24-103 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | PROTOTYPING_PLAYBOOK |
| IN-2026-12-24-104 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | PROTOTYPING_PLAYBOOK; ARCHITECT_PLAYBOOK (ARCH-01) |
| IN-2026-12-24-105 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | PROTOTYPING_PLAYBOOK |
| IN-2026-12-24-106 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QA_PLAYBOOK (QA-03); SOFTWARE_FACTORY_PLAYBOOK (SFP-03); high-risk: QA verdict authority |
| IN-2026-12-24-107 | 2 — DOCTRINE JOURNAL / LESSON | SPLIT | nothing landed; returned to the project: XB-2026-12-24-03 |
| IN-2026-12-24-108 | 2 — DOCTRINE JOURNAL / LESSON | SPLIT | nothing landed; returned to the project: XB-2026-12-24-03 |
| IN-2026-12-24-109 | 2 — DOCTRINE JOURNAL / LESSON | SPLIT | nothing landed; returned to the project: XB-2026-12-24-03 |
| IN-2026-12-24-110 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-S1, QAM-R6); QAM template set (TPL-11a, TPL-11b); Director ruling SA-1 (approved) |
| IN-2026-12-24-111 | 2 — DOCTRINE JOURNAL / LESSON | CHANGE | QAM_PLAYBOOK (QAM-R1, QAM-R2, QAM-R3, QAM-R4, QAM-R5, QAM-R6); QA_PLAYBOOK (QA-07); TESTING_PLAYBOOK (TEST-02); ENGINEER_PLAYBOOK (ENG-03); ARCHITECT_PLAYBOOK (ARCH-03); RRM_PLAYBOOK (RRM-06); QAM template set (TPL-12a, TPL-12b, TPL-12c, TPL-12d, TPL-12e, TPL-12f, NEW-TPL); Director override SA-2 (not deferred) |

## 3. Claims

Raw output for this section: `PHASE4_SELF_CHECK.txt` and `PHASE4_MANIFEST_SCAN.txt` in this folder. All of it was run by the Engineer at CONTENT_SHA.

- **Lints** — `python lints/run_all.py`: four lints PASS, "37 live docs", exit code 0. New findings: 0. Baseline: 0. They also ran before every commit. [EVIDENCE]
- **Archive fidelity** — 13 document archives and 25 template archives are the same Git blobs as their BASE originals. [EVIDENCE: table below; templates in `PHASE4_SELF_CHECK.txt`]

| Archive | Blob at CONTENT_SHA | Blob of the original at BASE_SHA |
|---|---|---|
| `_ARCHIVE/STRIPE_SUBSCRIPTIONS_PLAYBOOK_v1_2.md` | `e4fff7e2c1831595c1af8368fa31893fb027b6ec` | `e4fff7e2c1831595c1af8368fa31893fb027b6ec` |
| `_ARCHIVE/DEPLOYMENT_PLAYBOOK_v1_0.md` | `97d776f2e7f9f2eefdf5f8b0b6be05c4031a1cb0` | `97d776f2e7f9f2eefdf5f8b0b6be05c4031a1cb0` |
| `_ARCHIVE/RRM_PLAYBOOK_v1_0.md` | `905d749c28ed23e232378077a157c80f79c6004c` | `905d749c28ed23e232378077a157c80f79c6004c` |
| `_ARCHIVE/QAM_PLAYBOOK_v1_0.md` | `a000e74320e4df09502742310a7408b27fdda20a` | `a000e74320e4df09502742310a7408b27fdda20a` |
| `_ARCHIVE/DATABASE_MANUAL_v1_2.md` | `71bc2a36318dad556dd285b1dd4446de6241a278` | `71bc2a36318dad556dd285b1dd4446de6241a278` |
| `_ARCHIVE/STATE_MANAGEMENT_MANUAL_v1_3.md` | `25f081906196e98c6937d5788d75a1c7e688c82e` | `25f081906196e98c6937d5788d75a1c7e688c82e` |
| `_ARCHIVE/UI_UX_BUILDING_MANUAL_v1_5.md` | `591d26a63f5c405e623a66dd41740b78e76b500f` | `591d26a63f5c405e623a66dd41740b78e76b500f` |
| `_ARCHIVE/AUTH_MANUAL_v1_5.md` | `423858f8f21dec47dfdf7c5f568e9b5a06d2fb46` | `423858f8f21dec47dfdf7c5f568e9b5a06d2fb46` |
| `_ARCHIVE/QA_PLAYBOOK_v1_2.md` | `0415ff4e0962dd98c9fd69818d0822b288f84651` | `0415ff4e0962dd98c9fd69818d0822b288f84651` |
| `_ARCHIVE/ARCHITECT_PLAYBOOK_v2_3.md` | `eaa11d624ab5bb470bec8b822fb65b788d9f8c8f` | `eaa11d624ab5bb470bec8b822fb65b788d9f8c8f` |
| `_ARCHIVE/ENGINEER_PLAYBOOK_v1_3.md` | `6053117edade1c100510cdb06c867347d6b4ea9e` | `6053117edade1c100510cdb06c867347d6b4ea9e` |
| `_ARCHIVE/SOFTWARE_FACTORY_PLAYBOOK_v1_4.md` | `fedb1ecb37743c681725651e50e0baee81752215` | `fedb1ecb37743c681725651e50e0baee81752215` |
| `_ARCHIVE/TESTING_PLAYBOOK_v2_2.md` | `7474ff2f4e490870c9e472f75ed2f99bb5b6bcb2` | `7474ff2f4e490870c9e472f75ed2f99bb5b6bcb2` |

- **MANIFEST** — 35 documents on disk, 35 rows, 35 stated in all three places. Every row equals its header. The dependency map and the appendix equal a fresh scan by `TOOLS/manifest_scan.py`. The appendix also gains `DEPLOYMENT_PLAYBOOK` for `ENGINEER_PLAYBOOK`, a mention that was already in the document at BASE and missing from the old scan. [EVIDENCE]
- **CHANGELOG** — 15 new rows: 13 bumped documents, 1 new document, 1 template set; together at the end of the ongoing table; IDs in the last column. No older row changed. [EVIDENCE]
- **Diff scope** — the changed paths equal the approved list: 15 modified canonical and index files, 25 modified templates, 4 new content files, 38 archives, `_INBOX/.gitkeep`, 6 deletions. The rest are run records. [EVIDENCE: part `paths`]
- **Approved wording** — each file was built by `TOOLS/apply_rows.py` from its BASE blob and the approved rows, and each committed blob equals that text. 128 of the 137 text blocks in the wording files and AMENDED-v1 landed. The nine others are the ones the map says do not land: QAM-18 (two), TPL-R3, five credential-file spans, and the first STRIPE-02 block. [EVIDENCE]
- **Preservation** — 101 protected lines, 8 protected folders and 29 untouched tier files checked: no change. In `QAM_ENTRY.md` line 37 only the release words changed. [EVIDENCE: part `preserve`]
- **Propagation** — the 25 searches give 536 hits at CONTENT_SHA. 245 are new or changed lines: 205 are approved row text and 40 are MANIFEST or CHANGELOG lines. None is without a disposition. Every CHANGE hit shows its approved wording. [CLAIM — QA runs its own search]
- **References** — every document and section named in added text exists; no forbidden name, persona name, personal path or unfilled date in added text. [CLAIM — QA verifies]
- **Records** — the frozen map package has its recorded hashes, and `GATE2_FINAL_MAP_IDENTITY.md` has its frozen bytes; `UPDATE_MAP.md` differs from the frozen copy by the one approved amendment entry; the identity of the amendment is in `AMENDED-v1_IDENTITY.md`; the specification differs from the QA Lead's file by its approval line. [EVIDENCE: part `records` for the state on 2026-12-24; the corrections of 2026-12-25 are in section 4, item 4]
- **Commits** — 19 commits from BASE to CONTENT_SHA, in the order of map section N; one per document; no Co-Authored-By trailer; no long dash in a subject. [EVIDENCE: part `commits`]
- **Working tree** — clean at CONTENT_SHA except the ten untracked cargo files in `_INBOX/`, which map section N expects. They leave at the closing sweep. [EVIDENCE]

## 4. Deviations from the approved map

NONE beyond AMENDED-v1, approved 2026-12-24 19:09, and AMENDED-v2, approved 2026-12-25 11:37. AMENDED-v1 changes `QAM_ENTRY.md`, `QAM_APPROVAL.md` and one Version History row in `QA_PLAYBOOK.md`. AMENDED-v2 is the repair of Gate Q cycle 1, in section 7.

Three execution details, none of them a change to approved text:

1. The map fixes the format and content of the 15 CHANGELOG rows but not their exact words. The Engineer condensed them from the approved Version History rows. The Director sees them at Gate 4.
2. In map section O, the line "- Amendments: none." was replaced by the AMENDED-v1 entry, because keeping both would contradict each other.
3. Commit subjects and CHANGELOG rows name the Director rulings after the intake IDs.
4. Record corrections on 2026-12-25, after this handoff was first committed and before Gate 4. The QA Lead reviewed a package of the candidate before publication (`QA_LEAD/GATE4_PRE_PUBLICATION_REVIEW.md`), and the Director ordered three fixes. All are run records in one commit after CONTENT_SHA; no document, template, index or archive changed.
   - `GATE2_FINAL_MAP_IDENTITY.md` is back at its frozen bytes. The Engineer had added a section "After AMENDED-v1" to it after the freeze. That section is now in the new file `AMENDED-v1_IDENTITY.md`.
   - The approval time of AMENDED-v1 was written as 13:09 in `UPDATE_MAP_AMENDED-v1.md` (lines 4 and 188) and in the map section O entry. It is corrected to 19:09 Asia/Dhaka. The new SHA-256 values of both files are in `AMENDED-v1_IDENTITY.md`.
   - The `QA_LEAD` folder was replaced, unchanged, with the QA Lead's version 2: checker and instructions updated for AMENDED-v1, and the review file added. Source: `SYNC_2026-12-24_GATE4_QA_LEAD_REPLY_a01.zip`, SHA-256 `ba74f9eb47d74ee5b4c210141ddc96a97896e134b21b692cbf652316fe6d5f65`.
   - This handoff was edited by hand for these points. `TOOLS/build_handoff.py` was not run again and does not carry them. `PHASE4_SELF_CHECK.txt` shows the records as they were on 2026-12-24.

## 5. Known limitations

- The QA Lead has not reviewed template set v0.4. The label, the README, the QAM header line and the CHANGELOG all say so.
- `QAM_ENTRY.md` and `QAM_APPROVAL.md` each carry a "Set v0.4" note on line 3 that lists the changes of map revision 3. The notes do not mention the AMENDED-v1 changes, because that amendment did not include them.
- `QA_LEAD/SHA256SUMS.txt`, version 3, lists the five other files of that folder. It no longer lists the specification.
- Drift: -01 cleared; -03 repaired by Row DEP-02; -05 cleared by Row TPL-R1; -02 and -04 unchanged. For -02 the map counts six remote branches besides `main`; `git ls-remote` lists eight today. This run did not create or delete any.
- Two IDs are named in a Version History row and in the wording row behind it, but map section A does not list them for that document: -087 (`TESTING_PLAYBOOK`) and -103 (`ARCHITECT_PLAYBOOK`). Commits and CHANGELOG rows follow section A, so they do not name these two there. Both IDs are named in their own documents' commits.
- The repository holds paths up to 188 characters long, from the October run. On Windows, clone it to a short folder or set `core.longpaths` to true.

**Parked items, all non-blocking and not done by this run:**

| ID | Target | Reason | Owner | Blocking? |
|---|---|---|---|---|
| XB-2026-12-24-01 | `10x Lab/ABM_PLAYBOOK_v1_0.md`, `10x Lab/APBM_PLAYBOOK_v1_0.md` | Ruling K-11; live boundary `QAM_PLAYBOOK.md:241` | the 10x Lab track, through the Director | NO |
| XB-2026-12-24-02 | A prompt-engineering manual (not a Hub document) | Named home outside the Hub | the owner of that manual, through the Director | NO |
| XB-2026-12-24-03 | Cyber Pharma project — Architect, later-phase module contracts | Project design findings | the Cyber Pharma project Architect | NO |
| XB-2026-12-24-04 | `_SKILLS/factory-docs-update/` | Skill improvements found in this run (`OPERATOR_RECIPE_NOTES.md`) | the Director (skill revision job) | NO |
| XB-2026-12-24-05 | Root `CLAUDE.md` session-file protocol | Root says session files live at the repository root; practice and the Operator's instruction of 2026-12-24 use `agent_docs/SESSIONS/` | the Director (root protocol) | NO |
| XB-2026-12-24-06 | The QA Lead's standing requirements QAM-SR (`_templates/QAM/QAM_RISK_REQUIREMENTS.md` §1) | Locked; changes need "a new QA Lead adoption record with a new version" (`:18`) | the QA Lead (next adoption record) | NO |
| XB-2026-12-24-07 | The kit's `GET /api/auth/confirm` route example, `AUTH_MANUAL.md:494–540` | Conflicts with field note T-11; kit session architecture is already an open external follow-up from the October run | the Director; the starter kit follow-up already open from October | NO |

## 6. Explicitly unverified

- Whether older sentences in a changed document pull against the added ones, beyond the points settled in the map. The Engineer's checks prove words and places, not meaning.
- `QA_LEAD/gate_q_check.py` was not run, in any version. It belongs to the QA Executor, after the push. The Engineer read parts of version 1, to match the expected record formats, and the differences between versions when installing versions 2 and 3.
- Behaviour of links on a case-sensitive file system.
- The provider facts in the field notes. They are dated notes from one project and were not tested again.

## 7. Repair cycles

| Cycle | Findings addressed | REPAIR_CONTENT_SHA | Files touched | Repair summary | Pushed at |
|---|---|---|---|---|---|
| 1 | QA-F01 (AC22), QA-F02 (AC33), QA-F03 (AC35), found at `6ac461d3b5cf66b9347f52db85c6e2b25f0142c1` | `f67cb3959eca1e278a25f2255776489752832e06` | `03_BUILD_METHODOLOGY/_templates/QAM/QAM_TEST_PLAN.md` (`863f275`); `03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md` (`5544f78`); `03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md` (`f67cb39`). All three are on the approved touch list | CHANGES: the four rows of `UPDATE_MAP_AMENDED-v2.md`, approved by the Director on 2026-12-25 at 11:37 Asia/Dhaka. One span replaced in the plan template; one sentence added in each of steps 3 and 6 of `PROTOTYPING_PLAYBOOK.md` section 7.3; one sentence added to the commit-last paragraph of `QAM_PLAYBOOK.md` section 9. Four lines in three files. DIDN'T TOUCH: versions, dates, Version History, CHANGELOG, MANIFEST, archives, headings, map section L passages, every other file. CONCERNS: none known; the lints passed before each commit, and each committed file equals the cycle 1 file with only the approved text changed | 2026-12-25, about 11:44 Asia/Dhaka, directly after the commit that holds this row |

Records around the repair, none of them canonical:

- `4e338a2`, before the repair commits: the approval in `UPDATE_MAP_AMENDED-v2.md`, its one entry in map section O directly below the AMENDED-v1 entry, and `AMENDED-v2_IDENTITY.md` with the new SHA-256 values.
- After REPAIR_CONTENT_SHA: the `QA_LEAD` folder replaced with the QA Lead's version 3, from `SYNC_2026-12-24_GATE_Q_CYCLE2_QA_LEAD_a01.zip`, SHA-256 `cb0e040ce136f1241fbe0d6bb358cf590a779a774a6b4e22ef9a945856ec875d`. Six files installed unchanged. The ZIP also held a compiled file, `__pycache__/gate_q_check.cpython-313.pyc`, not listed in its `SHA256SUMS.txt`; the Director ruled on 2026-12-25 that it stays out of the repository.
- CONTENT_SHA in section 0 is unchanged. For cycle 2 the QA Executor uses REPAIR_CONTENT_SHA, as the QA Lead's instructions say.

### AMENDED-v3 — Director rulings 1 to 8 of 2026-12-25

| Field | Value |
|---|---|
| **V3_CONTENT_SHA** | `32481f486efd406113d0e69eeede1d14c8868a81` |
| Built on | `a42fe0614636fc36edca09069982bb07231cca38`, the pushed tip of repair cycle 1 |
| Approved artifact | `UPDATE_MAP_AMENDED-v3.md`, approved by the Director on 2026-12-25 at 13:40 Asia/Dhaka, as drafted; SHA-256 values in `AMENDED-v3_IDENTITY.md` |
| Commits | `26f2384` approval record (run records only); then 20 commits, `98b3b9e` to `32481f4`, each with "AMENDED-v3" in its subject and each made after the four lints passed. The list, with the files of each commit, is in `AMENDED-v3_LANDING_LOG.txt` |
| Pushed at | 2026-12-25, about 13:48 Asia/Dhaka, directly after the commit that holds this section |

Files, between `a42fe06` and V3_CONTENT_SHA, outside the run folder:

- **Moved, byte for byte (5):** `10x Lab/ABM_PLAYBOOK_v1_0.md` and `10x Lab/APBM_PLAYBOOK_v1_0.md` to `_ARCHIVE/` under the same names; `03_BUILD_METHODOLOGY/BIM_PLAYBOOK.md` to `_ARCHIVE/BIM_PLAYBOOK_v1_1.md`; `03_BUILD_METHODOLOGY/_workflows/BIM_WORKFLOW.md` to `_ARCHIVE/BIM_WORKFLOW_v1_0.md`; `03_BUILD_METHODOLOGY/_assets/workflows/BIM_WORKFLOW.svg` to `_ARCHIVE/BIM_WORKFLOW_v1_0.svg`.
- **Archive copies of outgoing versions (5):** `_ARCHIVE/FEAT_PLAYBOOK_v1_1.md`, `_ARCHIVE/BUG_FIX_PLAYBOOK_v1_1.md`, `_ARCHIVE/FFM_PLAYBOOK_v1_3.md`, `_ARCHIVE/APP_FACTORY_BLUEPRINT_v2_2.md`, `_ARCHIVE/RECON_QUESTIONNAIRE_v0_6.md`.
- **New (5):** `03_BUILD_METHODOLOGY/ABM_PLAYBOOK.md`, `03_BUILD_METHODOLOGY/APBM_PLAYBOOK.md`, `03_BUILD_METHODOLOGY/_workflows/ABM_APBM_WORKFLOW.md`, `03_BUILD_METHODOLOGY/_assets/workflows/ABM_APBM_WORKFLOW.svg`, `10x Lab/.gitkeep`.
- **Changed (25):** `01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md`, `01_CONSTITUTION/APP_FACTORY_BLUEPRINT.md`; `02_PIPELINE_AGENTS/ARCHITECT_PLAYBOOK.md`, `ENGINEER_PLAYBOOK.md`, `RECON_QUESTIONNAIRE.md`; in `03_BUILD_METHODOLOGY/`: `QAM_PLAYBOOK.md`, `RRM_PLAYBOOK.md`, `DEPLOYMENT_PLAYBOOK.md`, `QA_PLAYBOOK.md`, `TESTING_PLAYBOOK.md`, `FEAT_PLAYBOOK.md`, `BUG_FIX_PLAYBOOK.md`, `FFM_PLAYBOOK.md`; in `03_BUILD_METHODOLOGY/_templates/QAM/`: `AGENTS.md`, `CLAUDE.md`, `GOVERNING/README.md`, `PARENT_ENTRY_ROUTING.md`, `QAM_APPROVAL.md`, `QAM_ENTRY.md`, `QAM_PREFLIGHT.md`, `QAM_RISK_REQUIREMENTS.md`, `QAM_TEST_PLAN.md`, `README.md`; `MANIFEST.md`; `CHANGELOG.md`.

CHANGES: every operation and row of `UPDATE_MAP_AMENDED-v3.md`, nothing more. DIDN'T TOUCH: the sync skill, the lints, the CI workflow, `_INBOX/.gitkeep`, the `QA_LEAD` folder (left as it is on the branch, on the Director's instruction; the QA Lead's updated package reaches the QA Executor through the Director and is committed at the closing sweep), the frozen map files other than the one section O entry, and every tier file not listed above.

Claims for the QA Executor to verify, none of them proof:

- The tree at V3_CONTENT_SHA equals, path for path and byte for byte, the tree `TOOLS/amend_v3.py` builds from `a42fe06` and the approved data: 163 paths in the five tier folders, `10x Lab`, `_ARCHIVE`, `MANIFEST.md` and `CHANGELOG.md`.
- The four built documents at V3_CONTENT_SHA have the same Git objects as the four files under `AMENDED-v3_PROPOSED/`, which equal the files in the draft ZIP sent to the QA Lead.
- The five moves show as 100 percent renames; the five archive copies have the Git objects of their sources at `a42fe06`.
- At V3_CONTENT_SHA the four lints pass across 38 live docs, and `TOOLS/manifest_scan.py` reports 36 documents with all derived fields equal to the scan.
- `10x Lab` holds only `.gitkeep`. No commit carries a Co-Authored-By line. No subject holds a long dash.
- Between the approval record `26f2384` and V3_CONTENT_SHA, no path outside the tier folders, `10x Lab`, `_ARCHIVE`, `MANIFEST.md` and `CHANGELOG.md` changed.

One note on the commit layout: the moves commit `98b3b9e` holds all five moves and all five archive copies, as section 10 step 2 of the amendment says. The later subjects that end "archived" refer to those copies. Between `98b3b9e` and the commits that follow it, some links and the MANIFEST row for the BIM playbook point at files already moved; the lints do not check links and passed at every commit, and the state is whole again at V3_CONTENT_SHA.

CONTENT_SHA in section 0 and REPAIR_CONTENT_SHA above are unchanged as history. The candidate for the final QA cycle is V3_CONTENT_SHA.

## 8. Gate 4 record

- **Gate 4 APPROVED by the Director on 2026-12-25, about 10:15 Asia/Dhaka**, including the 15 CHANGELOG rows, on one condition: the QA Lead's three record fixes first, in one records-only commit. His words: "DIRECTOR DECISION: Gate 4 APPROVED, including the 15 CHANGELOG rows, on condition that steps 1 to 5 are done first, in one records-only commit."
- Condition met: records-only commit `9962e44`, `chore(sync): pre-publication record corrections [2026-12-24]`. After it, `git diff --name-only 796c218 HEAD` lists only run records, and the four lints pass.
- Push confirmed by the Director on 2026-12-25, about 10:27 Asia/Dhaka: "you have my approval to push".
- This record is committed as `chore(sync): gate 4 approval record [2026-12-24]`, before the push. The one push of `docs/sync-cyber-pharma-field-learnings-2026-12-24` follows this commit. The push time is not written here, because this file is committed first; the QA Executor reads it from the remote.
- CONTENT_SHA is unchanged: `796c218f43a8fb50e386dfcd2cf77903a52d89f5`. QA_START_SHA is the QA Executor's to record.

## 9. Closing entry

- **Gate Q:** `PASS WITH FOLLOW-UP FINDINGS`, issued by the QA Lead on 2026-12-25 at 15:05 Asia/Dhaka at tip `f913d4659125654d214ce93c553a896fedccc2b8`, content `32481f486efd406113d0e69eeede1d14c8868a81`. 71 of 71 criteria pass. The verdict and its evidence are the QA Lead's: `GATE_Q_REPORT.md`, `QA_MATRIX.md`, `QA_EVIDENCE/`, `QA_LEAD/CYCLE3/`.
- **Closing sweep:** ordered by the Director on 2026-12-25, records only, on this branch, before the merge. One commit after `f913d46`. It adds the QA Lead's certificate package unchanged (40 files from `SYNC_2026-12-24_GATE_Q_CERTIFICATE_a01.zip`, SHA-256 `863b53f64b3b644f8478f2b06dfb63d81acb21f6299553a98cdb9ad2ebe630a1`; nothing already present was replaced), `RUN_SUMMARY.md`, this entry, additions to `OPERATOR_RECIPE_NOTES.md`, the Engineer's reports, `RECOVERY.md` and the session file.
- **Unchanged since V3_CONTENT_SHA:** every document, template, MANIFEST, CHANGELOG, archive and the 10x Lab. `git diff --name-only 32481f4 HEAD` lists only run records.
- **`_INBOX/`:** the ten untracked intake files were removed from the working folder after each was found equal to its committed copy in `INTAKE_SNAPSHOT/`. `.gitkeep` stays.
- **Not done by the Engineer:** the pull request and the merge. The Director does both.
- **Carried forward:** QA-F04, QA-F05 and FU-1 to FU-5 as future intake; the parked items listed in `RUN_SUMMARY.md`.
