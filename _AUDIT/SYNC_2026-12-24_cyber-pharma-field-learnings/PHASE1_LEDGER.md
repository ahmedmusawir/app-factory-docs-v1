# PHASE 1 LEDGER — SYNC_2026-12-24_cyber-pharma-field-learnings

> **Status:** DRAFT — presented at Gate 1, awaiting Operator approval. Run-state / planning write (family CLAUDE.md D2). Not canonical.
> **Seat:** Claudy (Sync Engineer) · **Run ID:** `2026-12-24` · **Proposed BASE_SHA:** `bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a` (`main` = `origin/main`)
> **Becomes:** UPDATE MAP §A after Gate 1 approval. Dispositions here are PROVISIONAL; final WHERE and HOW are proposed in the UPDATE MAP and approved at Gate 2.

## 0. How to read this ledger

- One row per cargo unit (Part 1), then one row per journal entry (Part 2).
- **ID** is the run-scoped join key `IN-2026-12-24-NNN`. Three digits are used because the run has more than 99 items; the skill template shows two (`<NN>`). This is a mechanical translation, flagged here.
- **Local ID** is the entry's own ID inside its journal (`D-`, `T-`, `QDB-`, `QDC-`, `PDC-`). The journals say their IDs are local and "the sift renumbers". The local ID is kept as an alias for traceability.
- **Journal status** is the journal's own word: STANDING, TECHNICAL, RULED, PRACTISED, PROPOSED, CONFLICT.
- **Cluster** groups entries that state the same lesson or collide on the same passage (Part 3). Clustered entries are merged into one piece of wording at the map, never appended as duplicates.
- **Provisional disposition** vocabulary: `CHANGE` (drives touch-list rows) · `SPLIT` (cross-boundary, parked with an `XB-` ID) · `BLOCKED` (needs an Operator decision before wording can be proposed) · `NO-CHANGE` (proposal) · `DEFERRED`.
- **Authority note (D17).** Every journal entry describes itself as a *candidate*: "Nothing here amends a playbook. The sift and the Director decide." The Operator's launch instruction admits them to this sync. Gate 1 approves scope and class. Gate 2 approves, per entry, whether and how it lands. Claudy adjudicates none of them.

## Part 1 — Cargo units (10 files, all in `_INBOX/`)

SHA-256 computed at intake with `Get-FileHash`. Sizes in bytes.

| ID | File | Bytes | Lines | SHA-256 | Class | Evidence for the class (content-first) | Provisional disposition |
|---|---|---|---|---|---|---|---|
| IN-2026-12-24-001 | `CAMPAIGN_JOURNAL_APBM007A_QA_LAB_2026-12-24.md` | 15,642 | 111 | `3E81BD1DE749C4989868638E04B47D5A143D3A8A6E37D7F01B2CEBE4EDA3C9DA` | 7 — SUPPORTING / NONCANONICAL ASSET | A narrative run record: disposition, seats, chronology, findings, metrics. States "It does not claim that any repository journal or Factory playbook has been edited. Doctrine proposals are in the companion file." | Preserved in `INTAKE_SNAPSHOT/`. No canonical change of its own. Evidence for IN-…-007 to -040. |
| IN-2026-12-24-002 | `QA_CAMPAIGN_JOURNAL_APBM007B.md` | 25,401 | 206 | `FD7F644DA682D4A398AC2F5DA21FAE7319401CBF204F24BC1FE0F7646A55E350` | 7 — SUPPORTING / NONCANONICAL ASSET | Narrative, timeline, findings, mistakes table. §13: "The doctrine candidates drawn from this campaign are in the companion file." | Preserved in `INTAKE_SNAPSHOT/`. Evidence for IN-…-041 to -062. |
| IN-2026-12-24-003 | `QA_CAMPAIGN_JOURNAL_ABM007_FINAL.md` | 28,177 | 221 | `4AA14F2684437F126AD769D3C682CCEF5ECAC5AE14B8F95EFC772D6CB203507D` | 7 — SUPPORTING / NONCANONICAL ASSET | Narrative of `ABM007_FINAL` and `CUSTOMER_FEEDBACK_RWO_01`; nineteen numbered QA Lead mistakes; timelines. "Status: COMPLETE." Points to the companion doctrine journal. | Preserved in `INTAKE_SNAPSHOT/`. Evidence for IN-…-063 to -083. |
| IN-2026-12-24-004 | `QA_CAMPAIGN_JOURNAL_PROTOTYPES_P7.md` | 19,386 | 173 | `E43E3A62CF2EA5F88C33EFD7C32B04E60C3DDC5E7F17BE4A2A21E5F15BE1802A` | 7 — SUPPORTING / NONCANONICAL ASSET | "This is a narrative. Verdicts live in the closure records, which are the authority." Board of twelve prototypes, eighteen mistakes. | Preserved in `INTAKE_SNAPSHOT/`. Evidence for IN-…-084 to -109. |
| IN-2026-12-24-005 | `PROTOTYPING_PLAYBOOK.md` ("Candidate A") | 22,001 | 248 | `56E21AE2A502627943E9F11E9F3F77DEE2E4A3606A09710D7AC2B7BF5D22B07B` | 3 — NEW CANONICAL DOCUMENT (candidate) | Whole document intended as live doctrine: "Proposed home: `03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md`"; "Candidate for DocSet intake. Not doctrine until the Director rules". No Hub counterpart by name (GAP confirmed: no `PROTOTYPING_PLAYBOOK` in any tier) or by content (12 scattered mentions of "prototype" across 7 live docs, no method). | BLOCKED pending decision K-01 (two candidates collide on one canonical name). Then CHANGE: one new canonical document. |
| IN-2026-12-24-006 | `PROTOTYPING_PLAYBOOK (1).md` ("Candidate B") | 11,872 | 57 | `E3CFEA6495C0F2E230FFB9378E7724702DC1F7417FE8986B04AC9D44FB3E327E` | 3 — NEW CANONICAL DOCUMENT (candidate) | Whole document, "Build methodology · v1.0 · 24 December 2026", written for the Architect seat. Same subject and same canonical name as Candidate A; substantively different content (see `PHASE_1_SCOPE_AND_DECISIONS.md` §4). No author or provenance stated in the file. | BLOCKED pending K-01. Then merged into the same single new canonical document as -005. |
| IN-2026-12-24-U1 | `CYBER_PHARMA_P7_APBM007A_DOCTRINE_JOURNAL.md` | 21,512 | 202 | `1F7369ED406BE7C931B656940423F130EBD0361D678B2DEAE116EE49CBDE69F8` | 2 — DOCTRINE JOURNAL / LESSON | "Type: proposed standing-doctrine updates … This is an intake artifact." 20 process entries (D-01…D-20), 14 technical facts (T-01…T-14), each with a suggested home; a crosswalk; one conflict surfaced for the Director. | One row per entry: IN-…-007 to -040. |
| IN-2026-12-24-U2 | `CYPH_APBM007B_QA_DOCTRINE_JOURNAL.md` | 31,046 | 246 | `26F1AF4651C332A99C22E5E2B75370A53F35103325895465D85390F9BAD8369C` | 2 — DOCTRINE JOURNAL / LESSON | "This journal holds only what should change in the Factory's own playbooks." 22 entries (QDB-01…22), each with status, proposed rule, "Touches", evidence. | One row per entry: IN-…-041 to -062. |
| IN-2026-12-24-U3 | `CYPH_ABM007_FINAL_QA_DOCTRINE_JOURNAL.md` | 24,284 | 206 | `9CD01AE5C270024EDF45D523F52672384BCAC15E584E1B60CC34DC82E1915550` | 2 — DOCTRINE JOURNAL / LESSON | Same form. 21 entries (QDC-01…21). | One row per entry: IN-…-063 to -083. |
| IN-2026-12-24-U4 | `CYPH_P7_PROTOTYPES_QA_DOCTRINE_JOURNAL.md` | 22,541 | 224 | `8E22B7B1BF1B9D9415CD24BB8C8808F700C398AB85640CC9CC89B3A128160CEB` | 2 — DOCTRINE JOURNAL / LESSON | Same form. 26 entries (PDC-01…26). Entries PDC-24…26 are marked by the journal itself as "for the module contracts, not the playbooks". | One row per entry: IN-…-084 to -109. |

The four journal files carry a unit handle (`U1`–`U4`) only so the file itself can be cited; their content is tracked entry by entry.

**Not cargo:** `_INBOX/.gitkeep` (to be created during authorized implementation; excluded from classification by Operator instruction).

**Count check (rows are the authority):** 10 files = 4 class-7 + 2 class-3 + 4 class-2. Entries: 34 + 22 + 21 + 26 = 103. Total IDs minted: 6 + 103 = 109.

## Part 2 — Journal entries (103 rows)

Target names below are the journal's own "Suggested homes" / "Touches" text, with Hub existence checked at BASE_SHA. `✗` marks a named target the Hub does not have (see Part 4 gaps).

### 2.1 APBM-007A doctrine journal (U1) — process entries

| ID | Local | Lesson (short) | Journal status | Journal-named targets | Cluster | Provisional |
|---|---|---|---|---|---|---|
| IN-2026-12-24-007 | D-01 | QA Lead reads the governing playbooks before issuing process instructions; may not add stop types or gates | STANDING | QAM_PLAYBOOK §§6–11; QA_PLAYBOOK | C-02 | CHANGE |
| IN-2026-12-24-008 | D-02 | Q2 and Q4 run to completion; stops are the QAM §11 list, applied to affected work only | STANDING | QAM_PLAYBOOK §§10–11 | C-01 | CHANGE |
| IN-2026-12-24-009 | D-03 | Preflight first; Director-owned failures reported immediately | STANDING | QAM_PLAYBOOK §10; QAM_PREFLIGHT template | C-03 | CHANGE |
| IN-2026-12-24-010 | D-04 | QA tests production builds; every new pin means rebuild and restart | STANDING | QAM_PLAYBOOK §10; ENGINEER_PLAYBOOK; DEPLOYMENT_PLAYBOOK | C-04 | CHANGE |
| IN-2026-12-24-011 | D-05 | Engineering handback includes a production-build happy-path walk | STANDING | ENGINEER_PLAYBOOK; APBM_PLAYBOOK_v1_0 ✗(10x Lab); ENGINEERING_HANDOFF template | C-04 | CHANGE (Hub part) + SPLIT (10x Lab part, XB-01) |
| IN-2026-12-24-012 | D-06 | Repairs stay on the QA branch; one active writer per checkout | STANDING; "confirms RRM §7" | RRM_PLAYBOOK §7; QAM_PLAYBOOK §11; APBM_PLAYBOOK_v1_0 ✗(10x Lab) | C-05 | CHANGE or NO-CHANGE for the part RRM §7 already states (to be proven by quote at Gate 2) + SPLIT (XB-01) |
| IN-2026-12-24-013 | D-07 | The commit kit: literal manifests, verifier, rehearsal | STANDING; "strengthens APBM-003 D-05" | HANDOFF_PACKAGE_PLAYBOOK; ENGINEER_PLAYBOOK; "engineering commit-handoff template" ✗ | C-06 | CHANGE; template is GAP-03 |
| IN-2026-12-24-014 | D-08 | One-time effects are budgeted, cumulative and spent last | STANDING | QAM_PLAYBOOK (effect capsule); QAM_RISK_REQUIREMENTS template | C-07 | CHANGE |
| IN-2026-12-24-015 | D-09 | A failed live artifact is preserved and turned into a recovery proof | STANDING | QAM_PLAYBOOK §14; QA_PLAYBOOK (evidence) | C-12 | CHANGE |
| IN-2026-12-24-016 | D-10 | Evidence layers are labelled; stand-ins must be faithful | STANDING | QA_PLAYBOOK (evidence levels); TESTING_PLAYBOOK | C-08 | CHANGE |
| IN-2026-12-24-017 | D-11 | Director checks: QA Lead walks the Director step by step; Executor verifies read-only | STANDING | QAM_PLAYBOOK (human checks); QA_PLAYBOOK (One-Walk Rule) | C-09 | CHANGE (merge with -048, -080; depends on GAP-01) |
| IN-2026-12-24-018 | D-12 | Readiness gaps found in Q1 are closed in Q1, not turned into Lead gates | STANDING | QAM_PLAYBOOK §§8–9 | C-03 | CHANGE |
| IN-2026-12-24-019 | D-13 | Decisions are asked once, with a recommendation, and do not stall unrelated work | STANDING | QA_PLAYBOOK; ARCHITECT_PLAYBOOK | C-11 | CHANGE |
| IN-2026-12-24-020 | D-14 | Issuer-unique names for amendment and finding series | STANDING | QAM templates (QAM_APPROVAL, FINDINGS); APBM_PLAYBOOK_v1_0 ✗(10x Lab) | C-11 | CHANGE + SPLIT (XB-01) |
| IN-2026-12-24-021 | D-15 | Director-facing prompts are labelled, self-contained and audio-friendly | STANDING | "CYBERIZE PROMPT ENGINEERING MANUAL" ✗; HANDOFF_PACKAGE_PLAYBOOK | C-11 | CHANGE (Hub part) + GAP-02 |
| IN-2026-12-24-022 | D-16 | Private materials live outside repositories; cleanup is required before closeout | STANDING; "strengthens APBM-003 D-06" | QAM_PLAYBOOK §14; QA_PLAYBOOK; RRM_PLAYBOOK §10 | C-12 | CHANGE |
| IN-2026-12-24-023 | D-17 | Post-certification product changes need independent QA or a named Director acceptance | STANDING; "confirms APBM-003 D-03" | QAM_PLAYBOOK (certification); RRM_PLAYBOOK §10 | C-13 | CHANGE |
| IN-2026-12-24-024 | D-18 | Lead dispositions are recorded in the module by the Executor at the next entry | STANDING | QAM_PLAYBOOK (records) | C-11 | CHANGE — SUPERSEDED IN PART by -054 (QDB-14) and -066 (QDC-04); merge, later wording wins |
| IN-2026-12-24-025 | D-19 | Effect accounting is instrumented from the start | STANDING | QAM_RISK_REQUIREMENTS template; QA_PLAYBOOK | C-07 | CHANGE |
| IN-2026-12-24-026 | D-20 | One lab per module | STANDING (project practice) | SOFTWARE_FACTORY_PLAYBOOK ("lab conventions" — no such section at BASE) | C-15 | CHANGE; placement is a Gate 2 mechanical clarification. Generalization flag: "lab" is an operator-workflow term, see K-07 |

### 2.2 APBM-007A doctrine journal (U1) — technical facts

The journal calls these "facts, not process rules", for the reference manuals "with dates and provenance". All are single-project field observations from November 2026. Recommended landing form: dated field notes with provenance, not timeless rules (decision K-06).

| ID | Local | Fact (short) | Journal-named targets | Cluster | Provisional |
|---|---|---|---|---|---|
| IN-2026-12-24-027 | T-01 | Stripe hosted-portal cancel sets `cancel_at`, not `cancel_at_period_end` | STRIPE_SUBSCRIPTIONS_PLAYBOOK | C-17 | CHANGE |
| IN-2026-12-24-028 | T-02 | Stripe idempotency: repeated key with different parameters is refused | STRIPE_SUBSCRIPTIONS_PLAYBOOK | C-17 | CHANGE |
| IN-2026-12-24-029 | T-03 | A missing local reference is not proof of non-payment | STRIPE_SUBSCRIPTIONS_PLAYBOOK; API_AND_SERVICES_MANUAL | C-17 | CHANGE |
| IN-2026-12-24-030 | T-04 | Webhooks and status polls advance provisioning concurrently; per-call lease owner; provenance marker | STRIPE_SUBSCRIPTIONS_PLAYBOOK; API_AND_SERVICES_MANUAL; DATABASE_MANUAL | C-17 | CHANGE |
| IN-2026-12-24-031 | T-05 | Handled-but-unmapped webhook events are never recorded "ignored" with HTTP 200 | STRIPE_SUBSCRIPTIONS_PLAYBOOK; API_AND_SERVICES_MANUAL | C-17 | CHANGE |
| IN-2026-12-24-032 | T-06 | Stripe Checkout: disable Adaptive Pricing for a single-currency quote; verify total; pass own portal configuration | STRIPE_SUBSCRIPTIONS_PLAYBOOK | C-17 | CHANGE |
| IN-2026-12-24-033 | T-07 | Stripe portal disables deleting the only card on an active subscription | STRIPE_SUBSCRIPTIONS_PLAYBOOK | C-17 | CHANGE |
| IN-2026-12-24-034 | T-08 | Supabase default privileges in `public` grant new objects to `anon` and `authenticated` | DATABASE_MANUAL | C-17 | CHANGE |
| IN-2026-12-24-035 | T-09 | Supabase `generateLink` creates users for unknown addresses even with sign-up disabled | AUTH_MANUAL | C-17 | CHANGE |
| IN-2026-12-24-036 | T-10 | Supabase Auth returns 429 to concurrent magic-link requests for one address | AUTH_MANUAL | C-17 | CHANGE |
| IN-2026-12-24-037 | T-11 | Emailed sign-in links: GET must not redeem; exact redirect allowlist; distinct cookie names per app | AUTH_MANUAL | C-17 | CHANGE (overlaps -082 QDC-20) |
| IN-2026-12-24-038 | T-12 | Clear-then-navigate race in React | not named per item (journal lists STRIPE / AUTH / DATABASE / API manuals as the group's homes) | C-17 | CHANGE; home is a Gate 2 mechanical clarification (candidates: STATE_MANAGEMENT_MANUAL, APP_ARCHITECTURE_MANUAL) |
| IN-2026-12-24-039 | T-13 | Menu highlight driven from the route; hover outline; keyboard focus ring | not named per item | C-17 | CHANGE; home is a Gate 2 clarification (candidates: UI_UX_BUILDING_MANUAL, COMPONENT_REGISTRY) |
| IN-2026-12-24-040 | T-14 | Password show/hide: restore selection; `type="button"`, `aria-pressed` | not named per item | C-17 | CHANGE; home is a Gate 2 clarification (candidates: UI_UX_BUILDING_MANUAL, AUTH_MANUAL) |

### 2.3 APBM-007B QA doctrine journal (U2)

| ID | Local | Lesson (short) | Journal status | Journal-named targets | Cluster | Provisional |
|---|---|---|---|---|---|---|
| IN-2026-12-24-041 | QDB-01 | Q2 is one shot; nothing is repaired or held until it is complete | RULED | QAM_PLAYBOOK §§10, 11; "QA Lead standing requirements" ✗ | C-01 | CHANGE (merge with -064; journal: "keep the three questions") |
| IN-2026-12-24-042 | QDB-02 | A mid-run stop package gets an answer to the stop, not an adjudication | PROPOSED | QAM_PLAYBOOK §11; "stop-record template" ✗ | C-01 | CHANGE; template GAP-03 |
| IN-2026-12-24-043 | QDB-03 | Standing authority for the Executor during a retest, with hard lines | RULED (for one retest; reused) | QAM_PLAYBOOK §§10, 11 | C-01 | CHANGE — high-risk (authority); wording approved at Gate 2 |
| IN-2026-12-24-044 | QDB-04 | After Q1 the QA Lead instructs both seats directly (including repair instructions) | RULED | QAM_PLAYBOOK §3; RRM_PLAYBOOK §§2, 9; findings template §3.2 | C-10 | BLOCKED → K-04 (collides with live QAM §11 / RRM §9 authority chain) |
| IN-2026-12-24-045 | QDB-05 | Size the effects budget from the scenario list; walk every limit at every change | PROPOSED | QAM_PLAYBOOK §§8, 9; QAM_TEST_PLAN; QAM_APPROVAL | C-07 | CHANGE (campaign's limit list is an example only) |
| IN-2026-12-24-046 | QDB-06 | The plan says who owns the QA runtime, and why | CONFLICT (journal's own word) | QAM_PLAYBOOK §8; QAM_PREFLIGHT; runtime-mode rule | C-03 | BLOCKED → K-03 |
| IN-2026-12-24-047 | QDB-07 | The QA cast is real from Q1 | PRACTISED | QAM_PLAYBOOK §§8, 12; "test-identities template" ✗ | C-03 | CHANGE; template GAP-03 |
| IN-2026-12-24-048 | QDB-08 | A Director session is a prepared, guided task | RULED | QAM_PLAYBOOK §10; "human-check template" ✗ | C-09 | CHANGE (merge with -017, -080); template GAP-03 |
| IN-2026-12-24-049 | QDB-09 | An optional Director step is announced with a time, or left out | PROPOSED | QAM_PLAYBOOK §10 | C-09 | CHANGE |
| IN-2026-12-24-050 | QDB-10 | Timers and deadlines get a real-time case as well as a test-clock case | PRACTISED / PROPOSED | QAM_PLAYBOOK §8; QAM_TEST_PLAN; STRIPE_SUBSCRIPTIONS_PLAYBOOK; pack authoring ✗(10x Lab) | C-08 | CHANGE + SPLIT (XB-01) |
| IN-2026-12-24-051 | QDB-11 | QA computes expected money values itself, before the test | PRACTISED | QAM_PLAYBOOK §8; AC_EVIDENCE_MATRIX | C-08 | CHANGE (merge with -087 PDC-04) |
| IN-2026-12-24-052 | QDB-12 | Real automatic event delivery is tested in QA; every result names its delivery lane | PRACTISED | QAM_PLAYBOOK §8; STRIPE_SUBSCRIPTIONS_PLAYBOOK; ENGINEERING_HANDOFF template | C-08 | CHANGE (merge with -079 QDC-17) |
| IN-2026-12-24-053 | QDB-13 | Frozen contract files and the rulings log are fingerprinted separately | PROPOSED | "pack manifest template" ✗; `APBM_PLAYBOOK.md` ✗(10x Lab) freeze step; QAM_PLAYBOOK §8 | C-02 | CHANGE (Hub part) + SPLIT (XB-01) |
| IN-2026-12-24-054 | QDB-14 | The QA Lead's decision files enter the repository when they are issued | PROPOSED | QAM_PLAYBOOK §§6, 13; HANDOFF_PACKAGE_PLAYBOOK | C-11 | CHANGE (merge with -066; supersedes part of -024) |
| IN-2026-12-24-055 | QDB-15 | A repair instruction orders a sweep for the same defect | PROPOSED | RRM_PLAYBOOK §9; "bounded-repair instruction template" ✗ | C-05 | CHANGE; template GAP-03 |
| IN-2026-12-24-056 | QDB-16 | Bounds are by area; the Engineer stops and asks at the edge | PRACTISED | RRM_PLAYBOOK §9; ENGINEER_PLAYBOOK | C-05 | CHANGE |
| IN-2026-12-24-057 | QDB-17 | A repair return says how the old code behaved outside the test instrument | PRACTISED | RRM_PLAYBOOK §9; "manifest amendment template" ✗ | C-05 | CHANGE; template GAP-03 |
| IN-2026-12-24-058 | QDB-18 | Repair without touching QA's environment; Executor applies a new migration at retest entry | PRACTISED | RRM_PLAYBOOK §9; QAM_PLAYBOOK §11 | C-05 | CHANGE |
| IN-2026-12-24-059 | QDB-19 | When only non-core defects remain, the Director is given a clear choice; certificate separates risks, limitations, backlog | PRACTISED | QAM_PLAYBOOK §14; QAM_CERTIFICATION | C-13 | CHANGE |
| IN-2026-12-24-060 | QDB-20 | Every provider object QA creates carries the run marker | PROPOSED | QAM_PLAYBOOK §14; QAM_CLEANUP_REPORT | C-07 | CHANGE |
| IN-2026-12-24-061 | QDB-21 | Debug artifacts are private from creation | PROPOSED | QAM_PLAYBOOK §12 | C-12 | CHANGE |
| IN-2026-12-24-062 | QDB-22 | Record which layer found each defect | PROPOSED | QAM_PLAYBOOK §17; FINDINGS template | C-08 | CHANGE |

### 2.4 ABM007_FINAL QA doctrine journal (U3)

| ID | Local | Lesson (short) | Journal status | Journal-named targets | Cluster | Provisional |
|---|---|---|---|---|---|---|
| IN-2026-12-24-063 | QDC-01 | State where each fact was read | PROPOSED | QAM_PLAYBOOK §§8, 9; "QA Lead standing requirements" ✗; "prompt engineering manual" ✗ | C-02 | CHANGE; GAP-02 |
| IN-2026-12-24-064 | QDC-02 | When Q2 is complete: three written questions; Director-authorized exception path | RULED | QAM_PLAYBOOK §§10, 11 | C-01 | CHANGE (merge with -041, -008) |
| IN-2026-12-24-065 | QDC-03 | The entry check proves one real sign-in at the exact addresses | PRACTISED | QAM_PREFLIGHT; QAM_PLAYBOOK §8 check 4 | C-03 | CHANGE |
| IN-2026-12-24-066 | QDC-04 | Orders travel as files with a one-line start | PRACTISED | QAM_PLAYBOOK §6; HANDOFF_PACKAGE_PLAYBOOK | C-11 | CHANGE (merge with -054, -093; see K-05 for the paste-in-full variation) |
| IN-2026-12-24-067 | QDC-05 | Build proof is the release's build command and the strict one | PROPOSED | ENGINEER_PLAYBOOK; TESTING_PLAYBOOK; QAM_MANIFEST | C-04 | CHANGE |
| IN-2026-12-24-068 | QDC-06 | Keep testing through a broken build, and label it (degraded pass) | RULED for one campaign | QAM_PLAYBOOK §10; runtime-mode rule | C-04 | CHANGE — written as an exception to -010 (D-04), Director-authorized |
| IN-2026-12-24-069 | QDC-07 | When the Executor declines a check | PROPOSED | QAM_PLAYBOOK §11 | C-01 | CHANGE |
| IN-2026-12-24-070 | QDC-08 | Re-read any prompt before reusing it | PROPOSED | "QA Lead standing requirements" ✗ | C-02 | CHANGE; placement clarification at Gate 2 |
| IN-2026-12-24-071 | QDC-09 | A setting-gated fix is not delivered by a deploy | PROPOSED ("most valuable finding") | DEPLOYMENT_PLAYBOOK; ENGINEER_PLAYBOOK; "acceptance spec template" ✗ | C-14 | CHANGE; template GAP-03 |
| IN-2026-12-24-072 | QDC-10 | A preparation-only deployment bundle, then a deployed-verification plan | PRACTISED | DEPLOYMENT_PLAYBOOK; QA_PLAYBOOK (Gate D) | C-14 | CHANGE |
| IN-2026-12-24-073 | QDC-11 | Someone records the deploy while it happens | PROPOSED | DEPLOYMENT_PLAYBOOK | C-14 | CHANGE |
| IN-2026-12-24-074 | QDC-12 | Settle the route to main at Q1 | PROPOSED | QAM_PLAYBOOK §§8, 14; RRM_PLAYBOOK §7 | C-05 | CHANGE — high-risk (merge and Git governance) |
| IN-2026-12-24-075 | QDC-13 | Deploy the certified commit; file the records afterwards | RULED | QAM_PLAYBOOK §14 | C-14 | CHANGE |
| IN-2026-12-24-076 | QDC-14 | Certify by content when the Director commits last | PRACTISED (twice) | QAM_PLAYBOOK §§9, 11 | C-13 | CHANGE |
| IN-2026-12-24-077 | QDC-15 | A hold and a bounded work order for customer feedback | RULED | RRM_PLAYBOOK; "the ABM playbook" ✗(10x Lab) | C-05 | CHANGE (Hub part) + SPLIT (XB-01) |
| IN-2026-12-24-078 | QDC-16 | Split the plan by what each check depends on; carry forward in writing | RULED | QAM_PLAYBOOK §§9, 14 | C-08 | CHANGE |
| IN-2026-12-24-079 | QDC-17 | Decide where provider journeys run when the contract is written | PROPOSED ("second campaign in a row") | ABM and APBM pack authoring ✗(10x Lab); STRIPE_SUBSCRIPTIONS_PLAYBOOK | C-08 | CHANGE (Hub part) + SPLIT (XB-01) |
| IN-2026-12-24-080 | QDC-18 | A separate stack for the Director's walkthrough | PRACTISED; "extends DC-001" | "DC-001" ✗(not in intake); "QAM human-check template" ✗ | C-09 | CHANGE (merge with -017, -048); depends on GAP-01 |
| IN-2026-12-24-081 | QDC-19 | After Q1, one coordinator for both seats | RULED | QAM_PLAYBOOK §3; RRM_PLAYBOOK §2 | C-10 | BLOCKED → K-04 (same decision as -044) |
| IN-2026-12-24-082 | QDC-20 | Sign-in secrets in addresses reach logs | PROPOSED | "the authentication manual" (AUTH_MANUAL); QA_PLAYBOOK (privacy); DEPLOYMENT_PLAYBOOK | C-12 | CHANGE — high-risk (auth) |
| IN-2026-12-24-083 | QDC-21 | Scripts that read the real settings file are run by the Director | RULED for one campaign | QAM_PLAYBOOK §12; DEPLOYMENT_PLAYBOOK | C-12 | CHANGE |

### 2.5 Prototype campaign QA doctrine journal (U4)

| ID | Local | Lesson (short) | Journal status | Journal-named targets | Cluster | Provisional |
|---|---|---|---|---|---|---|
| IN-2026-12-24-084 | PDC-01 | Add a Prototyping Playbook; a prototype is not a module (no module identity, QAM, Gate Q or Gate D) | PROPOSED | `03_BUILD_METHODOLOGY/`; SOFTWARE_FACTORY_PLAYBOOK; ARCHITECT_PLAYBOOK; QA_PLAYBOOK | C-16 | BLOCKED → K-01 / K-02; then CHANGE |
| IN-2026-12-24-085 | PDC-02 | The QA Lead's lifecycle for a prototype; preparation is a named stage | PRACTISED; RULED in part | the playbook §4 | C-16 | CHANGE (inside the new document) |
| IN-2026-12-24-086 | PDC-03 | Stage 0: the Engineer challenges the contract before building | PRACTISED | ENGINEER_PLAYBOOK; the playbook §4 | C-16 | CHANGE |
| IN-2026-12-24-087 | PDC-04 | Independent expectations first (reference, hidden set, planted defects) | PRACTISED | the playbook §6; QAM_PLAYBOOK; TESTING_PLAYBOOK | C-08 / C-16 | CHANGE |
| IN-2026-12-24-088 | PDC-05 | Split every prototype into parts by dependency | RULED | the playbook §7.2; ARCHITECT_PLAYBOOK | C-16 | CHANGE |
| IN-2026-12-24-089 | PDC-06 | A fresh Engineer session for each prototype | RULED | the playbook §8; ENGINEER_PLAYBOOK | C-15 / C-16 | CHANGE |
| IN-2026-12-24-090 | PDC-07 | The smallest environment that answers the question | PRACTISED | the playbook §8 | C-16 | CHANGE |
| IN-2026-12-24-091 | PDC-08 | A contract cites only what the reader has been given | PROPOSED ("same family as QDC-01 and QDC-04") | HANDOFF_PACKAGE_PLAYBOOK; "prompt engineering manual" ✗; the playbook §5 | C-02 | CHANGE; GAP-02 |
| IN-2026-12-24-092 | PDC-09 | Say each rule once, and name the fixture that exercises it | PROPOSED | the playbook §5; "acceptance spec template" ✗ | C-16 | CHANGE; template GAP-03 |
| IN-2026-12-24-093 | PDC-10 | Self-contained instructions, as text and as a file | RULED | QAM_PLAYBOOK §6; the playbook §13 | C-11 | CHANGE (see K-05) |
| IN-2026-12-24-094 | PDC-11 | The release gate for a real source file (six steps) | RULED for one file; proposed as standard | the playbook; QA_PLAYBOOK (privacy); "the Director's D-2 ruling" (project record) | C-12 / C-16 | CHANGE — high-risk (protected data) |
| IN-2026-12-24-095 | PDC-12 | Nothing real leaves, and a program proves it | RULED | the playbook §7.4; HANDOFF_PACKAGE_PLAYBOOK | C-12 / C-16 | CHANGE |
| IN-2026-12-24-096 | PDC-13 | Expected results for real data are never shipped | PRACTISED | the playbook §6 | C-16 | CHANGE |
| IN-2026-12-24-097 | PDC-14 | Classify permission by its evidence and by the activity | RULED | the playbook §7.5; "reference manual for outside data sources, if one is written" ✗ | C-16 | CHANGE (inside the new document only) |
| IN-2026-12-24-098 | PDC-15 | A fixed request plan for any collection from a public source | RULED for one run | the playbook | C-16 | CHANGE |
| IN-2026-12-24-099 | PDC-16 | Honest dispositions, and statements that must not blur | RULED | the playbook; QA_PLAYBOOK §11 (verdict vocabulary note) | C-13 / C-16 | CHANGE; vocabulary depends on K-02 |
| IN-2026-12-24-100 | PDC-17 | Reopen by supplement; never edit a closed package | RULED | the playbook §11; HANDOFF_PACKAGE_PLAYBOOK | C-16 | CHANGE |
| IN-2026-12-24-101 | PDC-18 | Every number in a verdict's narrative is a number in one of its tables | PROPOSED | the playbook §10; QAM_PLAYBOOK (certification) | C-13 | CHANGE |
| IN-2026-12-24-102 | PDC-19 | Exploratory numbers are labelled until reproduced | PROPOSED | the playbook §7.6 | C-16 | CHANGE |
| IN-2026-12-24-103 | PDC-20 | Fix prototype numbers at the start | PROPOSED | the playbook §2 | C-16 | CHANGE; reconciled with Candidate B's "permanent name, numbers as aliases" (K-02 item 3) |
| IN-2026-12-24-104 | PDC-21 | Experimental baselines and a decisions register | RULED | the playbook; ARCHITECT_PLAYBOOK; "acceptance spec template" ✗ | C-11 / C-16 | CHANGE |
| IN-2026-12-24-105 | PDC-22 | Consolidate stakeholder questions; drafts stay drafts | RULED | the playbook §12 | C-16 | CHANGE |
| IN-2026-12-24-106 | PDC-23 | AI agreement is not domain correctness; technical closure and business validation are separate | RULED | QA_PLAYBOOK; SOFTWARE_FACTORY_PLAYBOOK | C-13 | CHANGE — high-risk (QA verdict authority); generalize "pharmacy-domain" to "business-domain" (flagged translation) |
| IN-2026-12-24-107 | PDC-24 | Keep every delivery; never overwrite; look up as of a date | PRACTISED | "the Phase 4 contract" (project) | C-18 | SPLIT → project (XB-03). Journal: "for the module contracts, not the playbooks" |
| IN-2026-12-24-108 | PDC-25 | The unit a price is quoted in is one open question, not three | PROPOSED | consolidated business review; Phase 4/5 contracts (project) | C-18 | SPLIT → project (XB-03) |
| IN-2026-12-24-109 | PDC-26 | An identifier missing on the claim is where silent errors come from | PROPOSED | Phase 5 import rules (project) | C-18 | SPLIT → project (XB-03) |

## Part 3 — Overlap clusters (consolidation plan)

Each cluster is landed as ONE merged statement per home, not as appended duplicates. Where two entries differ, the tie-break proposed in decision K-08 applies: the later campaign's wording wins unless the Operator rules otherwise (the 007B journal states this rule for itself; proposed here for the whole batch). Campaign order: 007A (10–16 Nov) → 007B (16–18 Nov) → ABM007_FINAL / RWO-01 (24 Nov–5 Dec) → Prototypes (30 Nov–24 Dec).

| Cluster | Theme | Entries (local IDs) | Note |
|---|---|---|---|
| C-01 | One-shot Q2; stops versus findings | D-02, QDB-01, QDB-02, QDB-03, QDC-02, QDC-07 | The same rule broken and re-learned in three campaigns. QDC-02's three questions are the final form. |
| C-02 | Facts read from source; QA Lead reads the playbook first | D-01, QDC-01, QDC-08, QDB-13, PDC-08 | The journals call this "one error in different clothes". |
| C-03 | Readiness and preflight; runtime ownership; real cast | D-03, D-12, QDB-06, QDB-07, QDC-03 | QDB-06 is a declared CONFLICT (K-03). |
| C-04 | Production builds and build proof | D-04, D-05, QDC-05, QDC-06 | QDC-06 is a Director-authorized exception to D-04. |
| C-05 | Repair protocol and branch flow | D-06, QDB-15, QDB-16, QDB-17, QDB-18, QDC-12, QDC-15 | D-06 partly restates live RRM §7. Live QAM §11 and RRM §9 carry "not a capability proved by that pilot" notes that these campaigns now overtake. |
| C-06 | Commit kit | D-07 | Refers to APBM-003 D-05, which is not in the intake (GAP-04). |
| C-07 | Effects budgets and accounting | D-08, D-19, QDB-05, QDB-20 | |
| C-08 | Evidence layers and test design | D-10, QDB-10, QDB-11, QDB-12, QDB-22, QDC-16, QDC-17, PDC-04 | |
| C-09 | Director human checks and walkthrough | D-11, QDB-08, QDB-09, QDC-18 | All four build on "DC-001", which is not in the intake (GAP-01). |
| C-10 | QA Lead coordinates both seats after Q1 | QDB-04, QDC-19 | Collides with the live authority chain (K-04). |
| C-11 | Decisions, records and instructions | D-13, D-14, D-15, D-18, QDB-14, QDC-04, PDC-10, PDC-21 | D-18 is partly superseded by QDB-14. QDC-04 versus PDC-10 differ on paste-in-full (K-05). |
| C-12 | Privacy, private materials, cleanup, secrets in logs | D-09, D-16, QDB-21, QDC-20, QDC-21, PDC-11, PDC-12 | |
| C-13 | Certification and verdict honesty | D-17, QDB-19, QDC-14, PDC-16, PDC-18, PDC-23 | |
| C-14 | Deployment | QDC-09, QDC-10, QDC-11, QDC-13 | |
| C-15 | Lab and session conventions | D-20, PDC-06 | |
| C-16 | The Prototyping Playbook | PDC-01…07, 09, 11…17, 19…22, plus Candidates A and B | One new canonical document. |
| C-17 | Technical reference facts | T-01…T-14 | Dated field notes (K-06). |
| C-18 | Project-only design findings | PDC-24, PDC-25, PDC-26 | Returned to the project. |

**Supersessions found inside the intake** (recorded explicitly, per the 007A journal's request that the sift "record the supersession explicitly"):

1. APBM-003 D-04 (disposable QA branch) is superseded by RRM §7 and 007A D-06. APBM-003's journal is not in the intake (GAP-04); the supersession is recorded, nothing from D-04 lands.
2. 007A D-18 (Executor transcribes at the next entry) is narrowed by 007B QDB-14 (decision files enter the repository when issued, by fingerprint) and ABM007 QDC-04.
3. 007A D-11 (one grouped session near the end of Q2 or Q4) is refined by 007B QDB-08 (prepared, guided task), by "DC-001" (walkthrough inside Q2), and by ABM007 QDC-18 (separate walk stack).
4. 007B QDB-01 is extended by ABM007 QDC-02 (three questions; exception path).
5. 007B QDB-04 is restated by ABM007 QDC-19.
6. 007B QDB-12 is extended by ABM007 QDC-17.
7. ABM007 QDC-04 (file plus one-line start) is extended by Prototypes PDC-10 (also pasted in full).

## Part 4 — Gaps, parked items, drift

### Gaps (`GAP-`): cited material the intake or the Hub does not hold

| ID | What is cited | Cited by | Where I looked | Effect | Recommended handling |
|---|---|---|---|---|---|
| GAP-2026-12-24-01 | "DC-001" (the Director's walkthrough inside Q2, mandatory before a certificate) and "DC-002" (regression strategy; "REG-001" open). Said to live in "the Architect's campaign journal". | QDB-08, QDC-18, D-11; ABM007 journals §4 and §7 ("central playbook sync for DC-001 and DC-002 — still open at closure") | `_INBOX/` (absent); Hub tiers, MANIFEST, CHANGELOG, `_SKILLS/` (zero hits for `DC-001`, `DC-002`, `REG-001`); all eight extracted reference packages (zero hits — the ABM007_FINAL pack is dated 23 Nov, one day before the ruling) | Three intake entries extend a rule whose own text is not in the batch. Without it the walkthrough rule would be reconstructed from second-hand description (forbidden, D13). | Operator supplies the Architect's journal text for DC-001 / DC-002, or rules that the walkthrough rule lands only as far as the QA journals state it, with DC-002 deferred. |
| GAP-2026-12-24-02 | "CYBERIZE PROMPT ENGINEERING MANUAL" / "the prompt engineering manual" | D-15, QDC-01, PDC-08 | Hub tiers, MANIFEST, `_OTHERS/`, `10x Lab/` — not present | Named home does not exist in the Hub. | Land the prompt rules in the Hub homes the entries also name (HANDOFF_PACKAGE_PLAYBOOK, QAM_PLAYBOOK §6). Park the manual itself as XB-02. No dangling reference. |
| GAP-2026-12-24-03 | Templates the entries name that the Hub does not have: test-identities, human-check, stop-record, bounded-repair instruction, acceptance-spec, pack manifest, manifest amendment, engineering commit-handoff | QDB-02, -07, -08, -15, -17; QDC-09, -18; PDC-09, -21; D-07; QDB-13 | `03_BUILD_METHODOLOGY/_templates/QAM/` holds 25 files; none of these eight | The 007A journal asks that the commit kit and preflight list go "into templates, not only prose". Eight would be NEW template files. | Gate 2 decision per template: add as a new template, fold into an existing template, or state in playbook prose only. Provisional recommendation: extend existing templates first; add a new file only where no existing template can carry it. |
| GAP-2026-12-24-04 | APBM-003 doctrine journal entries D-03, D-04, D-05, D-06 | 007A D-06, D-07, D-16, D-17 and its crosswalk | `_INBOX/` (absent); Hub (never synced — the Hub's last sync predates it). A copy exists inside reference package APBM-007A (`GOVERNING/DOCSET_DOCTRINE_JOURNAL_APBM003_2026-11-09.md`), which is read-only supporting evidence, not approved intake. | 007A entries "strengthen" or "confirm" entries the Hub never received. A second predecessor is in the same position: an Architect-side 007B campaign doctrine journal v0.3 (entries CJ-001…CJ-031) exists only inside reference package ABM007_FINAL (`SOURCES/`). | Recommended: do NOT pull the APBM-003 journal or the Architect's 007B journal into scope from the reference packages. The 007A entries restate what they need in full; land those. Record APBM-003 as an unprocessed predecessor (parked, non-blocking). Operator may instead add it to `_INBOX/`. |
| GAP-2026-12-24-05 | Candidate B's companion files: `templates/CONTRACT.md`, `templates/CLOSURE.md`, `templates/REGISTER.csv`, `WORKED_EXAMPLE.md` | Candidate B §3, §7 and closing line | `_INBOX/` (absent); Hub (absent) | Four references would dangle (Hub law D15). | Land the playbook without those references unless the files are supplied before Gate 2. If supplied, they ride in as templates / a worked example (SFP §1.5 pairs playbooks with worked examples). |
| GAP-2026-12-24-06 | Local lint baseline | Skill §2 discovery | `python`, `python3`, `py` on this machine resolve only to the Microsoft Store alias | The four lints could not run. Baseline is unproven locally. INFERENCE: 0 findings (prior run's independent closeout check recorded exit 0 / PASS at a commit with the same canonical content). | Python 3.12 must be available before Gate 2. See decision K-09. |

### Cross-boundary items (`XB-`), all non-blocking

| ID | Target | Reason | Entries affected |
|---|---|---|---|
| XB-2026-12-24-01 | `10x Lab/ABM_PLAYBOOK_v1_0.md`, `10x Lab/APBM_PLAYBOOK_v1_0.md` | Operator instruction: 10x Lab materials remain standalone unless an explicit scope decision authorizes a change. Also outside the five-tier live scope and not in MANIFEST. EVIDENCE of a standing boundary in live doctrine at BASE: `03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md:241` — "ABM, APBM (module types defined on the separate 10X track) … their methodology is not Factory DocSet doctrine (Director boundary, 2026-10-14)"; `_templates/QAM/README.md:110` lists "ABM/APBM or TRM methodology (RUL-07)" as excluded. Consequence for wording: a lesson learned on an ABM/APBM run lands in the Hub only where it is a QA, repair, handoff, deployment or reference rule stated in module-neutral terms; pack-authoring method (E1/E2 stages, freeze step, amendment ledger) is parked here. | 10x Lab portions of D-05, D-06, D-14, QDB-10, QDB-13, QDC-15, QDC-17; version gap "APBM playbook cites QA playbook v1.1, snapshot is v1.2" |
| XB-2026-12-24-02 | A prompt-engineering manual (not a Hub document) | Named home is outside the Hub. | D-15, QDC-01, PDC-08 (manual portion only) |
| XB-2026-12-24-03 | Cyber Pharma project — Architect, Phase 4 / Phase 5 module contracts | Project design findings; the journal itself says not for the playbooks. | PDC-24, PDC-25, PDC-26 |
| XB-2026-12-24-04 | `_SKILLS/factory-docs-update/` (this skill family) | Skill improvements found during the run. Not modified in this campaign by Operator instruction and by D21. | See `OPERATOR_RECIPE_NOTES.md` §"Skill improvement candidates" |
| XB-2026-12-24-05 | Root `CLAUDE.md` / session-file protocol | Root protocol says session files live at the repo root; six tracked root session files are deleted on disk and one later session file sits in `agent_docs/SESSIONS/`. Root instructions are outside this family's scope (also parked by the October run, EXTERNAL_FOLLOWUPS). | none — housekeeping |

### Baseline drift (`DRIFT-`)

| ID | Value | Evidence at BASE_SHA | Handling |
|---|---|---|---|
| — | MANIFEST live-doc count | MANIFEST L6, L14: "34"; disk: 34 files matching `0?_*/*.md` | No drift. The new Prototyping Playbook will make it 35 — a CAUSED change, recomputed from disk in scope. |
| DRIFT-2026-12-24-01 | `RECOVERY.md` content | Describes the October run on a Linux worktree (`/home/moose/...`), "Independent QA pending" — contradicted by git: the October branch tree equals `main` tree `9d555ac`, closeout verification ACCEPTED. | Advisory file. Rewritten as this run's run-state at Gate 1 (permitted run-state write). Recorded here so the overwrite is visible. |
| DRIFT-2026-12-24-02 | Stale remote branch `origin/docs/sync-doctrine-part2-2026-10-15` (and five older review / test branches) | `git ls-remote --heads origin`; tree equality with `main` | Not this run's to delete. Reported to the Operator. |

## Part 5 — Unexplained working-tree state (D22)

At session start, before any action by this session, `git status --porcelain` showed:

```
 D session_2026-07-07.md
 D session_2026-07-08.md
 D session_2026-07-12.md
 D session_2026-08-05.md
 D session_2026-08-10.md
 D session_2026-09-26.md
?? _INBOX/
```

The six files are tracked at BASE_SHA (last touched by commit `9c17939`) and missing from disk. The clone's folders carry a creation time of 11:11 on 2026-12-24. Not caused by this session. Not touched. Operator ruling required — decision K-10.
