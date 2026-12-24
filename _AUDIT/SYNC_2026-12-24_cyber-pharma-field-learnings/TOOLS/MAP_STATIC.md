# UPDATE MAP — cyber-pharma-field-learnings — 2026-12-24

> **The approved execution source of truth for this synchronization run** once the Operator approves it at Gate 2. Authored by Claudy (Engineer seat). Consumed by Sol (spec derivation), Cody (verification) and Claudy (execution, EXACTLY as approved). Lives at `_AUDIT/SYNC_2026-12-24_cyber-pharma-field-learnings/UPDATE_MAP.md`.
>
> **This map is a set of files, frozen together at Gate 2:** this file; `UPDATE_MAP_WORDING/` (one file per touched document — exact placement and exact wording); `PROPOSED_CONTENT/` (the full text of the new document); `INTAKE_ENTRIES.json` (every journal entry verbatim); `PROPAGATION.tsv` and `SEARCH_QUERIES.json` (every search hit and its disposition); `GATE1_APPROVAL_AND_RULINGS_2026-12-24.md` (the Operator's rulings). The skill template asks for all of this in one file; with 109 intake IDs that file would be unreadable aloud, so it is split and this file indexes it. The split is a mechanical translation, flagged here.
>
> **Computed, not typed:** sections A, C, the search tables and every count in N and P are generated from the row files by `build_map.py`. The rows are the authority for every count.
>
> Evidence labels: EVIDENCE (path:line / SHA / command output) · INFERENCE · CLAIM (a journal or a person says so) · GAP · QUESTION.

## 0. Run header

| Field | Value |
|---|---|
| Run ID | `SYNC_2026-12-24_cyber-pharma-field-learnings` (short run ID in IDs and commit messages: `2026-12-24`) |
| Run branch | `docs/sync-cyber-pharma-field-learnings-2026-12-24` — to be created FROM BASE_SHA at Phase 4. It does not exist yet. |
| BASE_SHA | `bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a` — EVIDENCE: `git rev-parse HEAD` on `main` = `git rev-parse origin/main` after `git fetch origin` on 2026-12-24; 0 ahead, 0 behind. The launch prompt names no other base. Every placement in this map was verified against it. |
| Merge target | `main` (production sync) |
| Execution route | Local git at a Hub clone (standing ruling 2026-08-05; reaffirmed by Director ruling K-14, 2026-12-24: the designated Sync Engineer performs the Hub's Git operations; publication after Gate 4; the Director alone opens the pull request and merges) |
| **Path** | **LARGE** — Operator escalation ("Route this campaign LARGE. Independent QA is required.") and evidence (§P) |
| QA arrangement | Independent QA lane (Sol / Cody); spec at `_AUDIT/SYNC_2026-12-24_cyber-pharma-field-learnings/DOCSET_SYNC_ACCEPTANCE_SPEC.md` |
| Status | **FINAL CANDIDATE (revision 3) — holds the Director's Gate 2 policy rulings and the exact amendments of the Director's Gate 2 conditional approval (`GATE2_CONDITIONAL_APPROVAL_2026-12-24.md`). NOT FROZEN: awaiting the Director's approval of this exact revision (identity: `GATE2_FINAL_MAP_IDENTITY.md`).** Frozen when the Gate 2 line in §O is written. |
| Intake snapshot | `_AUDIT/SYNC_2026-12-24_cyber-pharma-field-learnings/INTAKE_SNAPSHOT/` — ten files copied from `_INBOX/` at 2026-12-24 14:04; SHA-256 of all ten equals `PHASE1_LEDGER.md` Part 1. Immutable. |
| Lint baseline (pre-existing) | **0 findings.** EVIDENCE: `python -B lints/run_all.py` at BASE_SHA with Python 3.12.10 → four lints PASS, "36 live docs", exit 0 (`GATE1_APPROVAL_AND_RULINGS_2026-12-24.md` §3). |
| Live-doc count on disk / MANIFEST rows / MANIFEST stated (at BASE_SHA) | 34 / 34 / 34 — no baseline drift in the count |
| Landing date | The date Phase 4 executes. Every bumped header, MANIFEST row and CHANGELOG row carries that one date. Written `<EXECUTION-DATE>` throughout the map. |
| Supplemental evidence | Ten reference archives, read-only, never committed: `REFERENCE_INDEX.md` Part A (eight as-issued packs) and Part B (two archives of executed records). |

## A. Intake ledger

Final dispositions. Classes and IDs were approved at Gate 1. Two items were admitted afterwards by Director rulings SA-1 and SA-2 (IN-2026-12-24-110 and -111). **Tally of the 103 journal entries and those two items, counted from the rows below:** {{A_TALLY}}.

{{A_TABLE}}

"CHANGE + NO-CHANGE" and "CHANGE + REJECTED" mark an entry of which one part lands and one part does not; the Note column says which. A NO-CHANGE part is a proposal that becomes valid only when the Operator approves this map (D17). The REJECTED part is the Director's ruling K-13.

## B. Per-ID sections

**Approved intent, verbatim.** For every one of the 103 entries, the entry's own text — title, status, rule, named homes, evidence, overlap notes and the complete raw entry — is in `INTAKE_ENTRIES.json`, produced by a script from the immutable snapshot and not hand-edited. It is the verbatim record this section requires and is not retyped here.

**Must-become-true invariants.** For each entry with disposition CHANGE: the proposed text of every row listed for it in §A is present in the named document at the named placement, exactly as written between the markers in the wording file, and nothing else in that document changes except its header line and its Version History row.

**Likely affected files, and what the search found.** The journals' own "Touches" lists were checked against the live documents. Where a named home is the wrong document or does not exist, the real home is recorded in `MAP_ALLOCATION_AND_DRAFTING_RULES.md` §2.

**Clusters.** Overlapping entries land as one merged statement per home (ledger Part 3). Each merge, and each supersession tested against ruling K-08, is recorded in the row that carries it.

### Propagation search (D19)

- **Terms and command shape:** {{N_QUERIES}} case-insensitive regular expressions, one line at a time, in `SEARCH_QUERIES.json`.
- **Scope:** every `.md`, `.json`, `.txt` and `.svg` file under `01_CONSTITUTION 02_PIPELINE_AGENTS 03_BUILD_METHODOLOGY 04_REFERENCE_MANUALS 05_DESIGN_SYSTEM` (including `_templates/` and `_workflows/`), plus `MANIFEST.md` and `CHANGELOG.md`. Awareness scope, read-only: `_SKILLS/`, `_OTHERS/`, `10x Lab/`.
- **Hits:** every hit is a row in `PROPAGATION.tsv` with its path, line, enclosing heading, quoted text, disposition, the row it drives and a note. **The rows are the count:** {{N_HITS}} rows, of which {{N_HITS_LIVE}} in the live scope. Zero rows are undispositioned.
- **Re-run:** the same expressions over the same scope at the candidate (`propagation.py` logic); Cody re-runs them for AC-C.

{{PS_TABLE}}

**Every CHANGE hit** ({{N_HITS_CHANGE}}, counted from the rows):

{{CH_TABLE}}

**Why so few CHANGE hits.** This run adds text; it replaces almost nothing. The live statements found by the searches agree with the incoming entries, or are deliberately left standing (rulings K-04, K-08, K-13 and K-15). Where a live statement is narrowed or modified in effect without being edited, its row in `PROPAGATION.tsv` says so, and the same point is put to the Operator in §K.

**CONFLICT / open questions:** §K.

## C. Touch list (execute in this order — lightest ← first)

Execution order: {{ORDER}}.

{{C_TABLE}}

**Reading the table.** Each row of a wording file gives: the contributing IDs; the file and line at BASE_SHA; the heading it sits under; the exact anchor text; the operation (INSERT-AFTER, INSERT-BEFORE, APPEND-TO-LIST, APPEND-TABLE-ROW or REPLACE with the old text quoted); the exact text between `<<<BEGIN` and `END>>>`; and, span by span, whether the words are INTAKE-VERBATIM or ENGINEER-PROPOSED. Each file also gives the new header line and the exact Version History row. **Phase 4 applies those rows exactly.**

**Rows that exist in a wording file but do NOT land:** Row QAM-18 (credential file outside repositories — REJECTED, ruling K-13), the five conditional spans in `C_QAM_TEMPLATES.md` §1.2 (same ruling), Row TPL-R3, and the whole of `ALT_NOT_PROPOSED_HANDOFF_PACKAGE_PLAYBOOK.md`. They are kept as the record of what was considered.

**Where the rows are.** Rows named `QAM-R…`, `QA-07`, `TEST-02`, `ENG-03`, `ARCH-03`, `RRM-06`, `TPL-11…` and `TPL-12…` are in `C_REGRESSION.md` (rulings SA-1, SA-2). Row `QAM-S1` is in `Q_SCOPE_AMENDMENT_01.md`. Row `QAM-00` is in the revision log at the end of `C_QAM_PLAYBOOK.md`. Row `DEP-02` is near the end of `C_DEPLOYMENT_PLAYBOOK.md`. Row `QAM-15b` is at the end of `C_QAM_PLAYBOOK.md`; Rows `TPL-13` and `TPL-14a … i` are at the end of `C_QAM_TEMPLATES.md`. All other rows are in the wording file named in the table. Each wording file ends with a "Revision after the Director's Gate 2 policy rulings" section; where that section gives a revised Version History row, it replaces the one at the top of the file.

**Rows that carry no intake ID of their own:** {{ORPHAN_ROWS}}. RRM-03 is the field-note sentence after the "pilot did not exercise a repair round" statement; DEP-02 implements Director ruling K-14 (RUL-16); QAM-00 is the template-set header line.

### The QAM template set (not a canonical document; ruling K-18 — approved in principle)

`03_BUILD_METHODOLOGY/_templates/QAM/` — set v0.3, 25 files. **Proposed: set v0.4, 28 files.**

| Reconciled figure | Value | How it is checked |
|---|---|---|
| Files in set v0.3 at BASE | 25 | `git ls-tree -r --name-only <BASE> 03_BUILD_METHODOLOGY/_templates/QAM` |
| New files in v0.4 | 3 — `REGRESSION/REGRESSION_PLAN.md`, `REGRESSION/REGRESSION_MATRIX.md`, `REGRESSION/REGRESSION_RESULTS.md` (full text in `PROPOSED_CONTENT/`) | present at the candidate, equal to the proposed text with the date filled in |
| Files in set v0.4 | 28 | count at the candidate |
| Existing files that gain or change content | 14 — `QAM_ENTRY.md`, `QAM_STATE.md`, `QAM_PREFLIGHT.md`, `QAM_RISK_REQUIREMENTS.md` (§2 only), `QAM_TEST_PLAN.md`, `QAM_APPROVAL.md`, `FINDINGS.md`, `QAM_CERTIFICATION.md`, `QAM_CLEANUP_REPORT.md`, `QAM_MANIFEST.md`, `QAM_EXECUTION_REPORT.md`, `QAM_PACKAGING.md`, `HANDOFFS/ENGINEERING_HANDOFF.md`, and `README.md` (set-level rows and the files table) | rows below |
| Existing files changed by the label only | 11 | the label span and nothing else differs from BASE |
| Label occurrences reworded | 47, in all 25 existing files | count of the old string at the candidate = 0 |
| Archive of the superseded set | `_ARCHIVE/QAM_TEMPLATES_v0_3/` — 25 files, same relative paths | Git-object method, file by file |
| Rows | {{N_TPL_ROWS}} entries: {{TPL_ROWS}} (`NEW-TPL` stands for the three new files) | `C_QAM_TEMPLATES.md`, `C_REGRESSION.md` Part 3 |

**The label (ruling K-18: "Ensure accurate authority and review labels. Director approval must not be represented as independent QA Lead acceptance. Do not claim QA Lead review until that review actually occurs."):** `TEMPLATE SET v0.4 — SET v0.3 ACCEPTED BY THE QA LEAD WITH EXACT AMENDMENTS (2026-10-14), AMENDMENTS ARCHITECT-VERIFIED; v0.4 ADDITIONS APPROVED BY THE DIRECTOR AT GATE 2 OF DOCSET SYNC SYNC_2026-12-24, NOT REVIEWED BY THE QA LEAD; INSTALLED BY DOCSET SYNC.` The README's v0.4 line says the same and is to be updated when the QA Lead's review happens.

**What is not touched in the set:** the locked standing requirements QAM-SR v1.0 (`QAM_RISK_REQUIREMENTS.md` §1), including SR-5 (credential file — retained by ruling K-13), SR-10 (human checks) and SR-11 (regression scope). The new playbook rules are stricter than SR-10 and more detailed than SR-11 and contradict neither; bringing the standing requirements up to them is the QA Lead's next adoption record (XB-2026-12-24-06).

**Regression structure and rationale (ruling SA-2):** `C_REGRESSION.md` §0 — what exists today, why three files in their own folder, what is extended instead of duplicated, and the line-by-line reconciliation with DC-002.

**Row QAM-00** (the "Template set" header line of `QAM_PLAYBOOK.md`, L8) lands with the set.

### Documents checked and NOT on the touch list

| Document | Entry that named it | Why no change (evidence) |
|---|---|---|
| `02_PIPELINE_AGENTS/HANDOFF_PACKAGE_PLAYBOOK.md` | D-07, D-15, QDB-14, QDC-04, PDC-08, PDC-12, PDC-17 | Its subject is the four-file design-to-engineering package (`:23` "What This Playbook Is"). PDC-08's rule would contradict its design, which names documents outside the package (`:202`, `:227–228`, `:384–385`). The rules land in `QAM_PLAYBOOK.md` §6, §13, `ENGINEER_PLAYBOOK.md` §17 and the new playbook. |
| `04_REFERENCE_MANUALS/API_AND_SERVICES_MANUAL.md` | T-01 … T-14 (group home) | The facts are provider-specific and are stated once in the provider's manual. |
| `03_BUILD_METHODOLOGY/_templates/QAM/AC_EVIDENCE_MATRIX.md` | QDB-11 | The field already exists: `:11` "Independently derived reference". |
| `03_BUILD_METHODOLOGY/_workflows/*.md` and `_assets/workflows/*.svg` | QDB-04, QDC-19 | Ruling K-04 preserves the default routing; the workflow references show the default. |
| `01_CONSTITUTION/APP_FACTORY_BLUEPRINT.md`, `FFM_PLAYBOOK.md`, `BUG_FIX_PLAYBOOK.md`, `DESIGNER_PLAYBOOK.md` | (existing "prototype" mentions) | Ordinary sense of the word; search S06, all CONSISTENT. |
| `10x Lab/*` | D-05, D-06, D-14, QDB-10, QDB-13, QDC-15, QDC-17 | Ruling K-11. Parked: XB-2026-12-24-01. |

## D. New canonical files

| File | Owning tier + why | Header (single-line) | MANIFEST row + Pairs-with | CHANGELOG row | IDs |
|---|---|---|---|---|---|
| `03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md` | Tier 3 — both candidates name it; the subject is a build method | `> **Version:** 1.0 · **Date:** <EXECUTION-DATE> · **Status:** Active` | Row and Pairs-with in `UPDATE_MAP_WORDING/D_PROTOTYPING_PLAYBOOK.md` §1 | §G | IN-2026-12-24-005, -006, -084 … -105 |

**New template files (not canonical documents; no header law, no MANIFEST row of their own; part of template set v0.4):**

| File | Purpose | IDs |
|---|---|---|
| `03_BUILD_METHODOLOGY/_templates/QAM/REGRESSION/REGRESSION_PLAN.md` | What the module must not break, and how that will be proven | IN-2026-12-24-111 |
| `03_BUILD_METHODOLOGY/_templates/QAM/REGRESSION/REGRESSION_MATRIX.md` | One traceable row per protected feature or workflow | IN-2026-12-24-111 |
| `03_BUILD_METHODOLOGY/_templates/QAM/REGRESSION/REGRESSION_RESULTS.md` | What ran, on which candidate, with what outcome | IN-2026-12-24-111 |

Full text: `PROPOSED_CONTENT/03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md`. The six reconciled contradictions, shown side by side as ruling K-02 requires, the K-07 translations, and everything not carried from each candidate: `D_PROTOTYPING_PLAYBOOK.md`. Sentence-level source of every unit: `D_PROTOTYPING_PLAYBOOK_SOURCES_GENERATED.md`.

Also new, and not a canonical document: **`_INBOX/.gitkeep`** — an empty file, approved for publication by the Operator on 2026-12-24, so that the cargo bay exists after a fresh clone. It is not cargo and survives the sweep.

## E. Stale / superseded material

| Path | Action | Evidence | Authority |
|---|---|---|---|
| `session_2026-07-07.md`, `session_2026-07-08.md`, `session_2026-07-12.md`, `session_2026-08-05.md`, `session_2026-08-10.md`, `session_2026-09-26.md` (six tracked files at the repository root, deleted on disk before this run) | **Delete — one separate housekeeping commit covering only these six deletions**, on the run branch, inside the publication workflow (no extra push, nothing written to `main`). Not restored. | Present at clone time; no commit deletes them; shell history holds `del .\session_2026*` (`GATE1_APPROVAL_AND_RULINGS_2026-12-24.md` §4) | Director ruling K-19: "The deletion … was intentional. Do not restore them. Authorize one separate, clearly identified housekeeping commit covering only those exact six deletions." |
| `03_BUILD_METHODOLOGY/_templates/QAM/` set v0.3 (25 files) | Archive to `_ARCHIVE/QAM_TEMPLATES_v0_3/` before any template row lands | `_templates/QAM/README.md:5` | Director ruling K-18 |

No canonical document is deleted, renamed or moved. All other historical records are preserved: `agent_docs/SESSIONS/session_2026-10-18.md`, every file under `agent_docs/RESPONSES/`, `_AUDIT/` and `_ARCHIVE/` are untouched.

## F. Dependents checked, unchanged

Every live hit of the {{N_QUERIES}} searches that is not a CHANGE or HISTORY hit is a dependent that was checked and left unchanged; each is a row in `PROPAGATION.tsv` with its quote and the reason. The checks that matter most, by kind:

| Location (path:line) | Kind | Why checked | Verdict |
|---|---|---|---|
| `03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md:188`; `RRM_PLAYBOOK.md:53`, `:103`; `_templates/QAM/FINDINGS.md:38` | role instruction; lifecycle table; template | Who issues the bounded repair instruction (K-04) | CONSISTENT — "Architect ruling/bounded repair instruction"; default preserved, option added in QAM §3 |
| `RRM_PLAYBOOK.md:113`; `QAM_PLAYBOOK.md:224`; `_templates/QAM/QAM_CERTIFICATION.md:5`, `:51`; `QAM_CLEANUP_REPORT.md:5`, `:54`; `README.md:98` | sequence statements; templates | Records-commit order (K-15) | CONSISTENT — "durable records committed"; the ruled order stays the first recorded way |
| `QAM_PLAYBOOK.md:198`; `_templates/QAM/QAM_PREFLIGHT.md:49`, `QAM_ENTRY.md:37`, `:52`, `QAM_RISK_REQUIREMENTS.md:26`, `README.md:57`, `AUTOMATION/README.md:7` | rule; checklist; standing requirement | Credential-file location (K-13) | CONSISTENT in this run — the live rule stands; D-16's location rule is DEFERRED |
| `SOFTWARE_FACTORY_PLAYBOOK.md:207`; `QAM_PLAYBOOK.md:222`; `QA_PLAYBOOK.md:626–663` | verdict vocabulary | PDC-16, PDC-23, QDB-19 | CONSISTENT — five verdicts unchanged; prototype dispositions stated as a separate set |
| `QAM_PLAYBOOK.md:173–180`; `_templates/QAM/QAM_TEST_PLAN.md:47` | stop table; template prompt | D-01, D-02 | CONSISTENT — eight stop types unchanged. `QAM_TEST_PLAN.md:47` invites "Module-specific triggers"; D-01 and D-02 mean a plan applies the eight types and adds none — flagged, not edited |
| 27 citations of `QAM_PLAYBOOK.md §n`, `RRM_PLAYBOOK.md §n`, `DEPLOYMENT_PLAYBOOK.md §n`, `QA_PLAYBOOK.md §n` across 12 documents (search S17) | cross-references | Do pointers still resolve? | CONSISTENT — no section is renumbered; `DEPLOYMENT_PLAYBOOK.md` gains a fractional §5.5 only |
| 12 uses of "prototype" in 7 documents (search S06) | vocabulary | New playbook | CONSISTENT — ordinary sense |

## G. Infra and index effects

| Item | Expected change | Check at Gate 4 / AC-I |
|---|---|---|
| MANIFEST rows | Version and Date of the {{N_DOCS_EDITED}} bumped documents updated FROM their headers; one new row for `PROTOTYPING_PLAYBOOK` (text in `D_PROTOTYPING_PLAYBOOK.md` §1); MANIFEST header Date bumped; NOT archived (Ruling 7). **One Purpose cell changes** (`MANIFEST.md:47`, the QAM_PLAYBOOK row): "Mandatory module QAM and accepted _templates/QAM set" → "Mandatory module QAM with its regression component; the _templates/QAM set (v0.4)" — ENGINEER-PROPOSED, so the index does not call set v0.4 "accepted" before the QA Lead has reviewed it (ruling K-18). The templates still have no MANIFEST rows of their own (`MANIFEST.md:6`). | header = row for every touched document |
| MANIFEST live-doc count | **Caused by this run:** 34 → 35, recomputed from disk. Three places at BASE: `MANIFEST.md:6` ("Master index of 34 live tier documents"), `:14` ("## The 34 Live Docs"), `:118` ("Scanned 34 tier-document bodies on 2026-10-16") | count = files on disk matching `0?_*/*.md` = table rows = 35 |
| MANIFEST ← dependency map | One new row for `PROTOTYPING_PLAYBOOK` (referenced by: none declared). Six existing rows gain `PROTOTYPING_PLAYBOOK` and their count rises by one: ARCHITECT_PLAYBOOK, ENGINEER_PLAYBOOK, QA_PLAYBOOK, QAM_PLAYBOOK, SOFTWARE_FACTORY_PLAYBOOK, TESTING_PLAYBOOK. No existing document's Pairs-with header changes. | recompute from all 35 headers; equal to the table |
| MANIFEST appendix (undeclared body mentions) | Its scope changes (a document is added and new body pointers are added), so it is regenerated from disk for all 35 documents by a recorded scan, and its scope line is redated: "Scanned 35 tier-document bodies on <EXECUTION-DATE>". The scan script and its output are saved in the run folder. | a fresh scan at the candidate equals the appendix |
| CHANGELOG | One row per bumped or new canonical document ({{N_DOCS_EDITED}} bumped + {{N_NEW}} new), exact ledger format, intake IDs in the last column, under "## Ongoing entries"; one further row for template set v0.4 (25 → 28 files; v0.3 archived; three regression templates; Director-approved, QA Lead review pending); header Date bumped; NOT archived | row count = bumped + new documents + 1 |
| `_ARCHIVE/` | {{N_ARCHIVES}} archive copies, one per bumped document, suffix read from the live header at execution: {{ARCHIVE_LIST}}. Plus `_ARCHIVE/QAM_TEMPLATES_v0_3/` (25 files; ruling K-18). | Git-object method per file |
| README / index files | `_templates/QAM/README.md` rows TPL-R1, TPL-R2 (revised text in `C_REGRESSION.md`), TPL-12a | present |

**Pre-existing / baseline drift (D7)** — recorded, parked, NOT on the touch list:

| ID | Location (at BASE_SHA) | Stale value vs truth (EVIDENCE) | Caused by this run? | Disposition |
|---|---|---|---|---|
| DRIFT-2026-12-24-01 | `RECOVERY.md` | Described the October run on another machine; contradicted by git (October branch tree = `main` tree) | NO | CLEARED as a run-state write (advisory file, rewritten for this run) |
| DRIFT-2026-12-24-02 | remote `origin` | Six non-`main` branches remain, including the merged `docs/sync-doctrine-part2-2026-10-15` | NO | PARKED — reported to the Operator; not this run's to delete |
| DRIFT-2026-12-24-03 | `03_BUILD_METHODOLOGY/DEPLOYMENT_PLAYBOOK.md:38` | Matrix row says Hub synchronization Git mutations are "Director-only … for this sync (RUL-15)" — written for the October run; the sync skill D5 and this run's launch prompt give the Engineer seat that authority | NO | **REPAIR authorized by Director ruling K-14** — Row DEP-02 replaces the row (no longer parked) |
| DRIFT-2026-12-24-04 | `03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md:51` | Says an earlier pilot journal "was not supplied for this sync" and its attribution is "unverified". True of the October sync. The journal exists in the executed project records (`REFERENCE_INDEX.md` Part B4). | NO | PARKED — reference material is not approved intake |
| DRIFT-2026-12-24-05 | `03_BUILD_METHODOLOGY/_templates/QAM/README.md:4` | "Governing playbook: **QAM_PLAYBOOK v1.0**" | YES (the playbook moves to 1.1) | CLEARED by Row TPL-R1 (ruling K-18) |

## H. Paths, links, assets

No image, diagram or other asset is added, replaced or moved. New cross-references introduced by the proposed text, each to resolve at the candidate:

| Reference (as written) | In doc | Resolves at BASE? | Resolves after? |
|---|---|---|---|
| `PROTOTYPING_PLAYBOOK.md` | QAM_PLAYBOOK, QA_PLAYBOOK, ARCHITECT_PLAYBOOK, ENGINEER_PLAYBOOK, SOFTWARE_FACTORY_PLAYBOOK | NO (new document) | YES — lands first |
| `DEPLOYMENT_PLAYBOOK.md` §5.5 | QA_PLAYBOOK, ENGINEER_PLAYBOOK | NO (new section) | YES — Row DEP-01 |
| `ENGINEER_PLAYBOOK.md` §17 | QAM_PLAYBOOK, TESTING_PLAYBOOK | YES (heading L1381) | YES |
| `QAM_PLAYBOOK.md` §3, §8, §10, §12, §14 | RRM_PLAYBOOK, QA_PLAYBOOK, DEPLOYMENT_PLAYBOOK, STRIPE_SUBSCRIPTIONS_PLAYBOOK, TESTING_PLAYBOOK, the new playbook | YES | YES |
| `QA_PLAYBOOK.md` §4, §8, §11, §29 | ARCHITECT_PLAYBOOK, TESTING_PLAYBOOK, SOFTWARE_FACTORY_PLAYBOOK, AUTH_MANUAL, DEPLOYMENT_PLAYBOOK, the new playbook | YES | YES |
| `RRM_PLAYBOOK.md` §9 | QAM_PLAYBOOK, ENGINEER_PLAYBOOK | YES | YES |

If a row is struck at Gate 2, every pointer that names its text is struck or re-pointed with it; the wording files say which pointers depend on which rows.

## I. Skill references (read-only awareness)

| Skill file | What it cites that this run touches | Disposition |
|---|---|---|
| `_SKILLS/factory-docs-update/CLAUDE.md` (D20), `_shared/templates/UPDATE_MAP.md:17`, `sync-engineer/SKILL.md` | `SOFTWARE_FACTORY_PLAYBOOK` §2.5 item 6 | CONSISTENT — §2.5 items are not renumbered; Rows SFP-01 and SFP-03 are unnumbered paragraphs |
| `_SKILLS/factory-docs-update/CLAUDE.md` (D5, D20), `sync-qa/SKILL.md` | `QA_PLAYBOOK` §3, §11, §22, §34; `BIM_PLAYBOOK` §2, §7, §8; `BUG_FIX_PLAYBOOK` §3 | CONSISTENT — none renumbered; BIM and BUG_FIX not touched |
| `_SKILLS/factory-docs-update/CLAUDE.md` D5 versus `DEPLOYMENT_PLAYBOOK.md:38` | Hub Git authority | Pre-existing disagreement — DRIFT-2026-12-24-03, decision K-14, parked XB-2026-12-24-04 |

## J. Parked cross-boundary / cross-repo items

All non-blocking.

| ID | Target | Reason | Approved intent | Blocking? |
|---|---|---|---|---|
| XB-2026-12-24-01 | `10x Lab/ABM_PLAYBOOK_v1_0.md`, `10x Lab/APBM_PLAYBOOK_v1_0.md` | Ruling K-11; live boundary `QAM_PLAYBOOK.md:241` | The 10x Lab portions of D-05, D-06, D-14, QDB-10, QDB-13, QDC-15, QDC-17 (verbatim in `INTAKE_ENTRIES.json`) | NO |
| XB-2026-12-24-02 | A prompt-engineering manual (not a Hub document) | Named home outside the Hub | The manual portion of D-15, QDC-01, PDC-08 | NO |
| XB-2026-12-24-03 | Cyber Pharma project — Architect, later-phase module contracts | Project design findings | PDC-24, PDC-25, PDC-26 | NO |
| XB-2026-12-24-04 | `_SKILLS/factory-docs-update/` | Skill improvements found in this run (`OPERATOR_RECIPE_NOTES.md`) | — | NO |
| XB-2026-12-24-05 | Root `CLAUDE.md` session-file protocol | Root says session files live at the repository root; practice and the Operator's instruction of 2026-12-24 use `agent_docs/SESSIONS/` | — | NO |
| XB-2026-12-24-06 | The QA Lead's standing requirements QAM-SR (`_templates/QAM/QAM_RISK_REQUIREMENTS.md` §1) | Locked; changes need "a new QA Lead adoption record with a new version" (`:18`) | SR-10 (human checks) and SR-11 (regression scope) may be brought up to the new playbook rules of rulings SA-1 and SA-2 at the QA Lead's next adoption. SR-5 (credential file) stands as written — retained by ruling K-13. | NO |
| XB-2026-12-24-07 | The kit's `GET /api/auth/confirm` route example, `AUTH_MANUAL.md:494–540` | Conflicts with field note T-11; kit session architecture is already an open external follow-up from the October run | T-11 | NO |

## K. Operator decisions

**Every decision raised so far has been ruled.** Rulings K-01 … K-12 (Gate 1) are verbatim in `GATE1_APPROVAL_AND_RULINGS_2026-12-24.md`. Rulings K-13 … K-23, SA-1, SA-2, the standing QA Executor authority and the post-certification exception (Gate 2 policy rulings) are verbatim in `GATE2_POLICY_RULINGS_2026-12-24.md`, whose §2 is the single register of every decision and where each is applied. The Director's message states: "This is approval of the policy decisions below, NOT final approval of the revised UPDATE MAP."

### K.1 How the Gate 2 policy rulings changed this map

| Ruling | Effect on the map |
|---|---|
| K-13 — credential storage: relocation REJECTED | Row QAM-18 withdrawn. D-16's first rule not landed. Five conditional template spans withdrawn. Row QAM-19 gains one sentence in the Director's words. Live `QAM_PLAYBOOK.md:198` and locked SR-5 stand. |
| K-14 — two Git authority models | New Row DEP-02 restates the Hub synchronization row of the Deployment matrix. Application-module rows are untouched. The Sync Engineer performs this run's Git work; publication after Gate 4. |
| K-15 — alternative deployment procedure, with safeguards | Row QAM-23 second paragraph rewritten with the eight mandatory conditions; Row DEP-01 pointer updated. Reconciliation in K.2. |
| K-16 — sign-in link redemption | Row AUTH-01 unchanged: the dated note lands with the conflict stated; the route is parked (XB-2026-12-24-07). |
| K-17 — Git command rehearsal | Row ENG-01's closing sentence now in the Director's words. |
| K-18 — template set v0.4, approved in principle | Set v0.4 with an accurate label; set v0.3 archived; regression templates in the same revision; counts reconciled in §C. |
| K-19 — six session files | One separate housekeeping commit inside the publication workflow (§E, §N step 1a). |
| K-20 — Deployment §5.5 Director-ruled | Row DEP-01 opening line cites the ruling. |
| K-21, K-22 — prototyping | Two sentences added to the playbook §1 in the Director's words; "Stage 0" clarifier kept; contradicting sentence stays out. |
| K-23 — seat word | Unchanged: "Operator" in `QA_PLAYBOOK` rows. |
| SA-1 — mandatory Director walkthrough | Row QAM-S1 is a proposed row (IN-2026-12-24-110), extended with the Director's record requirements; template Rows TPL-11a, TPL-11b. |
| SA-2 — mandatory regression (Director override) | Rows QAM-R1 … R6, QA-07, TEST-02, ENG-03, ARCH-03, RRM-06; template Rows TPL-12a … f; three new template files (IN-2026-12-24-111). |
| Standing QA Executor authority | Row QAM-17 second paragraph: the journal's wording replaced by the Director's. |
| Post-certification exception | Row QAM-23 first paragraph: the journal's two routes replaced by the Director's narrow cosmetic exception. |

### K.2 The alternative deployment procedure against RUL-03 and RUL-10 (ruling K-15: "Show precisely how this reconciles")

**What the two rulings say, at BASE.**

- **RUL-03** — `RRM_PLAYBOOK.md:113`: "accepted product verdict (QA Lead) → required cleanup under QA Lead authority, with records … → durable records committed (Director) → Architect closeout instruction → bounded Engineer closeout → Director merge of `qa/<module-branch>` into `main`. Product Gate Q, cleanup acceptance and Gate D remain separate claims." Same order at `QAM_PLAYBOOK.md:224`.
- **RUL-10** — `DEPLOYMENT_PLAYBOOK.md:63`: "Record the identity chain repository → commit → build or image → deployed revision → environment → route/domain … Preserve the tested-product equivalence check through documentation-only successors (proved from the complete diff, not from a commit message)."

**What RUL-03 orders, and what it does not.** RUL-03 orders five things relative to each other: verdict, cleanup, records commit, closeout, merge. It does not mention deployment. RUL-10 governs deployment identity.

| Step | Existing procedure | Alternative procedure (ruling K-15) | Same or different |
|---|---|---|---|
| 1. Gate Q verdict on the exact candidate | first | first | SAME — "Exact QA-certified deployment candidate" |
| 2. Cleanup under QA Lead authority | before the records commit | before deployment | SAME relative to the verdict; cleanup acceptance still precedes anything leaving the QA line |
| 3. Pre-deployment approvals and checks; Director's deployment authorization | required | required | SAME — three of the eight conditions |
| 4. Deployment identity and target | recorded (RUL-10) | "established before deployment" | SAME, stated earlier |
| 5. Durable records committed | BEFORE deployment; the deployed commit is then a documentation-only successor of the certified commit, proved from the complete diff (RUL-10) | AFTER deployment and deployed verification, "immediately", in one records-only commit behind a path guard, with a diff proving no product file differs from the certified commit | **DIFFERENT IN TIMING ONLY** |
| 6. What is deployed | a successor commit, proved equivalent | the certified commits themselves — no equivalence proof is needed before deployment, because nothing was added | The identity chain of RUL-10 is shorter and exact |
| 7. Equivalence proof (RUL-10) | before deployment | after deployment, on the records-only commit | SAME proof, later |
| 8. Closeout and closure | after records are committed | "No release is declared fully closed until its required records are complete" | SAME — RUL-03's "durable records committed → closeout" holds |

**Result.** RUL-10 is satisfied in both procedures: the tested product is proved identical to what runs. RUL-03's order among verdict, cleanup, records and closeout is kept in both. The one difference is where the records commit sits relative to the deployment, which RUL-03 does not order. Where reaching the deployment source means the certified commits arrive on `main` before the records commit, the alternative moves RUL-03's merge step ahead of its records step for the product bytes only; the Director's ruling K-15 authorizes exactly that, and the eighth condition ("No release is declared fully closed until its required records are complete") restores the purpose of RUL-03's order. Neither live sentence is edited; the alternative is added after `QAM_PLAYBOOK.md:224`, and its text says it "is flexibility in record-completion timing, not permission to bypass QA, release controls, security requirements or Director authority".

### K.3 Sensitive rows — outcome of the Architect's review, as approved by the Director

| # | Row | Outcome |
|---|---|---|
| 1 | QAM-17, second paragraph | CONFIRMED; retest release and tool wording settled |
| 2 | QAM-23, first paragraph | CONFIRMED; the four seats named |
| 3 | QAM-21, item 5 | AMENDED with the approved clause; archival verified first |
| 4 | QAM-15 | CONFIRMED, option (a): Row TPL-13 lands; line 161 reconciled by Row QAM-15b |
| 5 | QA-06, second paragraph | CONFIRMED |
| 6 | QA-03 | CONFIRMED |
| 7 | SFP-01 · SFP-02 · SFP-03 | AMENDED (replacement text) · CONFIRMED · CONFIRMED |
| 8 | UIUX-01 | CONFIRMED as dated field notes only |
| A–G | DEP-02 · QAM-23 second paragraph · QAM-S1 · regression rows and templates · ENG-01 · QAM-02 · template label and playbook section 1 | CONFIRMED; one limiting sentence added to QAM-23's second paragraph |

### K.4 Formerly open points — all settled

| # | Point | Settled as |
|---|---|---|
| 1 | Release of a retest | `RELEASED FOR Q4` is a QA Lead dispatch and readiness state. Rows QAM-17, TPL-14a … TPL-14i. |
| 2 | "Playwright" | "approved browser tests, including Playwright where applicable" (Row QAM-17) |
| 3 | `FFM_PLAYBOOK.md` says "the accepted template set" (`:266`, `:1818`, `:1842`, `:2072`) | No change, as recommended in revision 2; not raised by the review |
| 4 | Ruling identifiers | RUL-16 (campaign reference K-14) and RUL-17 (campaign reference K-20). Highest at BASE: RUL-15. |
| 5 | Locked SR-10 and SR-11 | Left as written; parked for the QA Lead's next adoption (XB-2026-12-24-06) |
| 6 | Cosmetic successor: who does what | Engineer, QA Lead, QA Executor, Director, as given (Row QAM-23) |
| 7 | Private archive | Director-controlled, project-specific, no workstation path (Rows QAM-21, TPL-07b) |

### K.5 ENGINEER-PROPOSED wording written after the conditional approval

The skill (D15; Stop Gate 2) has the Director approve every such span before the freeze. Each carries out "Reconcile associated template rows … wording"; none adds policy.

| Row | What it does |
|---|---|
| QAM-15b | `QAM_PLAYBOOK.md:161`: "unless the plan's stop conditions require otherwise" → "unless a stop type in §11 applies" |
| TPL-14a … TPL-14i | Nine places in six templates: the Q4 dispatch is the QA Lead's, not a Director release |
| RRM-05 | Pointer corrected: it still named the two post-certification routes that ruling 16 replaced |
| TPL-R2, TPL-R5, TPL-07b | README line, per-file notes and cleanup row brought in line with the rows above |
| DEP-01, DEP-02 | The numbers RUL-16 and RUL-17 |
| Version History rows | `QAM`, `RRM`, `SOFTWARE_FACTORY`, `DEPLOYMENT`, `TESTING`, `ARCHITECT`, `ENGINEER` rows name the final content |

## L. Preservation constraints (consolidated)

| Constraint | Source | Where it lives (at BASE_SHA) | How QA will check (AC-P) |
|---|---|---|---|
| "Retain the established .env.qa.local convention inside the local application project. … Preserve the existing locked doctrine accordingly." | Ruling K-13 | `QAM_PLAYBOOK.md:198`; `_templates/QAM/QAM_RISK_REQUIREMENTS.md:26` (SR-5), `QAM_PREFLIGHT.md:49`, `QAM_ENTRY.md:37`, `:52`, `README.md:57`, `AUTOMATION/README.md:7` | Those lines byte-identical to BASE apart from the set label |
| Application-module Git authority is Director-only for every mutation; the Hub exception is never generalized | Ruling K-14 | `DEPLOYMENT_PLAYBOOK.md:31–37`; `RRM_PLAYBOOK.md:85`; `BIM_PLAYBOOK.md` §6–§7; `ENGINEER_PLAYBOOK.md:116` | Byte-identical lines |
| "Preserve default routing with explicitly activated direct QA Lead routing." | Ruling K-04 | `QAM_PLAYBOOK.md:188`; `RRM_PLAYBOOK.md:53`, `:103`; `_templates/QAM/FINDINGS.md:38`; the four `_workflows/*.md` and four SVGs | Those lines and files byte-identical to BASE |
| "10x Lab remains standalone." | Ruling K-11 | `10x Lab/` | Folder byte-identical; no tier document names a `10x Lab/` file (search S18: zero live hits) |
| "Recency alone cannot override an explicit Director ruling." | Ruling K-08 | RUL-02, RUL-03, RUL-10 passages: `RRM_PLAYBOOK.md:87`, `:113`; `DEPLOYMENT_PLAYBOOK.md:63` | Byte-identical lines |
| No section of any touched document is renumbered | D14; drafting rule | all touched documents | Heading list at candidate = heading list at BASE plus the added headings named in the rows |
| The five-verdict vocabulary is unchanged | `QA_PLAYBOOK.md` §11 | `QA_PLAYBOOK.md:626–663`; `QAM_PLAYBOOK.md:222`; `SOFTWARE_FACTORY_PLAYBOOK.md:207` | Byte-identical lines |
| The standing requirements QAM-SR v1.0 are untouched | `QAM_RISK_REQUIREMENTS.md:18` | `_templates/QAM/QAM_RISK_REQUIREMENTS.md` §1 | Section byte-identical |
| Nothing outside the touch list changes | D10 | `lints/`, `.github/`, `_SKILLS/`, `_OTHERS/`, `10x Lab/`, root `CLAUDE.md`, every untouched tier document | `git diff --name-only <BASE>..<candidate>` equals the expected path list |
| Intake wording is preserved where marked INTAKE-VERBATIM | D15 | the wording files | Each `V` span is found in `INTAKE_ENTRIES.json` or the intake snapshot |

## M. Expected validation

- **Lints:** four lints; expected result at the candidate: PASS, zero findings (baseline 0). A probe on a throwaway copy of the live tree with the new playbook and every proposed text block added returned zero findings in tier-document text; its one hit was a template README line (`QAM_PLAYBOOK v1.1`), and templates are outside the lint scope (`lints/lint_common.py`).
- **Propagation searches to re-run at the candidate:** all {{N_QUERIES}} in `SEARCH_QUERIES.json`, same scope. Expected: every BASE hit still present with its disposition; new hits only inside text added by approved rows.
- **Canonical term list for AC-N:** new canonical name `PROTOTYPING_PLAYBOOK`. Terms that must not appear in any tier document: `APBM_PLAYBOOK`, `ABM_PLAYBOOK`, "10x Lab", "PROMPT ENGINEERING MANUAL", "One-Walk", and the persona names Friday, Tony, Cody, Claudy, JARVIS, Coach, Frank, Heather inside added text.
- **Derived-field assertions:** MANIFEST count 35 in all three places; 35 table rows; ← map recomputed for the new document and the six it pairs with; appendix regenerated and redated; CHANGELOG rows = bumped + new documents (+1 for the template set if approved).
- **Archive fidelity:** {{N_ARCHIVES}} archives, one per bumped document, each proven by the Git-object method — `git hash-object <archive>` = `git rev-parse :<archive>` = `git rev-parse {BASE}:<path>`. Never `git show … | diff -` (this clone has `core.autocrlf=true`). Template archive, if approved: 25 files, same method.
- **Intake snapshot fidelity:** the ten committed snapshot blobs carry the received bytes (staged with `git -c core.autocrlf=false add`); `git cat-file blob <candidate>:<snapshot path> | sha256sum` equals `PHASE1_LEDGER.md` Part 1 for each.
- **References to resolve:** §H.

## N. Write-load tally, expected run-state set, and commit plan

- **Tally (derived from the rows):** canonical documents edited: {{N_DOCS_EDITED}} · new canonical documents: {{N_NEW}} · archives: {{N_ARCHIVES}} · rows in existing canonical documents: {{N_ROWS_TIER}} · template rows: {{N_TPL_ROWS}} (set v0.3 has 25 files; set v0.4 has 28) · assets: 0 · plus MANIFEST, CHANGELOG and `_INBOX/.gitkeep`. Intake IDs that drive a change: {{N_IDS_SCOPE}}.
- **Expected run-state set** (the only paths that may be dirty before the checkpoint commit): `_AUDIT/SYNC_2026-12-24_cyber-pharma-field-learnings/**` · `session_2026-12-24.md` · `RECOVERY.md` · `agent_docs/RESPONSES/response_2026-12-24_*` · `agent_docs/SESSIONS/response_2026-12-24_*` (Operator instruction 2026-12-24) · `_INBOX/**` (untracked cargo; never committed; emptied at sweep). **Also expected until commit 1a:** the six deleted `session_2026-0*.md` files of §E (rulings K-10, K-19) — committed alone in step 1a, never mixed into another commit. Any other dirty path at Phase 4 entry is a STOP.
- **Commits, in order:**
  1. `chore(sync): run-state checkpoint [2026-12-24]` — the expected run-state set, by explicit paths; `INTAKE_SNAPSHOT/` staged with end-of-line conversion off so the blobs carry the received bytes.
  1a. `chore(housekeeping): remove six historical root session files [K-19]` — exactly the six deletions of §E and nothing else (Director ruling K-19). `git show --stat` on it must list six deleted files. It rides the one authorized push with everything else; nothing is pushed early and nothing touches `main`.
  2. One commit per canonical document, in the §C order: `docs(<DOC>): v<X.Y> - <summary> [<IDs>]` — the archive copy, the edit, the MANIFEST row and the CHANGELOG row ride that commit. The new document first: `docs(PROTOTYPING_PLAYBOOK): v1.0 - new doc entering Hub [IN-2026-12-24-005, -006, -084 … -105]`.
  3. `docs(QAM-TEMPLATES): set v0.4 - field additions and regression templates, set v0.3 archived [<IDs>]` — the 25-file archive, the 14 changed files, the 11 relabelled files and the 3 new files in one commit.
  4. `chore(sync): add _INBOX/.gitkeep [2026-12-24]`.
  5. `docs(MANIFEST): recompute derived fields [2026-12-24]` — count, ← map, appendix.
  6. `chore(sync): handoff for CONTENT_SHA <short> [2026-12-24]`.
  7. ⛔ Gate 4 → `chore(sync): gate 4 approval record [2026-12-24]` → the one push.
- **Hygiene:** plain hyphens; no Co-Authored-By trailer; one version bump per document for the run; commands typed, not pasted; lints run before every commit with `PYTHONDONTWRITEBYTECODE=1`.

## O. Approval and amendments

- [x] Gate 1 — scope and classification APPROVED by the Operator on 2026-12-24, about 14:02 Asia/Dhaka, with rulings K-01 … K-12 (`GATE1_APPROVAL_AND_RULINGS_2026-12-24.md`); `INTAKE_SNAPSHOT/` taken 2026-12-24 14:04.
- Overrides logged before Gate 2: one — "DIRECTOR OVERRIDE: DO NOT DEFER THE REQUIREMENT" (ruling SA-2), overriding the Engineer's recommendation to defer DC-002; the regression component is in this map. Operator instructions recorded: "Route this campaign LARGE"; "Independent QA is required"; supplemental reference review; `_INBOX/.gitkeep` approved for publication and preserved permanently.
- [x] Gate 2 POLICY RULINGS given by the Director on 2026-12-24 (K-13 … K-23, SA-1, SA-2, standing QA Executor authority, post-certification exception, Architect review required) — recorded verbatim in `GATE2_POLICY_RULINGS_2026-12-24.md`. **"This is approval of the policy decisions below, NOT final approval of the revised UPDATE MAP."**
- [x] Chief Architect's review of the sensitive rows — completed; reply approved by the Director 2026-12-24.
- [x] Gate 2 CONDITIONAL APPROVAL given by the Director on 2026-12-24, "subject to the exact amendments and interpretations below" — verbatim in `GATE2_CONDITIONAL_APPROVAL_2026-12-24.md`. Amendments applied in this revision.
- [ ] Gate 2 — this exact revision APPROVED by the Director at `<date/time>` (route LARGE confirmed; NO-CHANGE parts approved: D-06 first paragraph, QDB-13 item 3; PDC-24 … PDC-26 split; §K.5 wording approved) — **MAP FROZEN**
- Amendments: none.
- **Recorded elsewhere, by design:** Gate 3 approval → `DOCSET_SYNC_ACCEPTANCE_SPEC.md` · CONTENT_SHA, Gate 4 approval time, push time → `SYNC_HANDOFF.md` · QA_START_SHA → `QA_MATRIX.md` · final disposition stamps → `RUN_SUMMARY.md`.

## P. Route evidence

| Fast-path condition | Evidence | Holds? |
|---|---|---|
| ≤ 3 intake IDs | {{N_IDS_SCOPE}} IDs drive a change (counted from §A) | NO |
| ≤ 3 canonical touch-list docs | {{N_DOCS_EDITED}} existing + {{N_NEW}} new (counted from §C) | NO |
| no new canonical document | `PROTOTYPING_PLAYBOOK` | NO |
| no Factory-wide terminology change | new prototype vocabulary; an optional routing mode; "effects envelope" | NO |
| no cross-correction dependency | 18 overlap clusters; pointers between touched documents (§H) | NO |
| no high-risk governing-rule change | QA verdict authority, role authority chain, merge and Git governance, auth, payments, protected data | NO |
| no unresolved conflict | K-13 … K-17 ruled on 2026-12-24; Architect's review completed; all points settled (§K.4) | route already LARGE |
| no cross-boundary change required for success | all XB items non-blocking | YES |
| propagation search bounded and complete before Gate 2 | complete: {{N_HITS}} hits, zero undispositioned; too many to present aloud | NO |
| docs-only QA waiver eligible | Operator requires independent QA | NO |
| **Route** | | **LARGE** — Operator escalation: "Route this campaign LARGE. Independent QA is required." |

## Q. Scope Amendment 01 — items admitted from the supplemental evidence

Both proposals of `UPDATE_MAP_WORDING/Q_SCOPE_AMENDMENT_01.md` were ruled on by the Director on 2026-12-24:

- **SA-1 (DC-001) — APPROVED.** Minted IN-2026-12-24-110. Row QAM-S1 (the mandatory human Director walkthrough within Q2), Row QAM-R6 (definition of a conforming pack) and template Rows TPL-11a and TPL-11b (the walkthrough plan and record).
- **SA-2 (DC-002) — DIRECTOR OVERRIDE: not deferred.** Minted IN-2026-12-24-111. The regression component: Rows QAM-R1 … QAM-R6, QA-07, TEST-02, ENG-03, ARCH-03, RRM-06, template Rows TPL-12a … TPL-12f, and three new template files. Structure, rationale and the reconciliation with DC-002: `C_REGRESSION.md` §0.

The supplemental evidence also corrected rows already in scope; each correction is recorded in its row and summarized in `REFERENCE_INDEX.md` Part B3.
