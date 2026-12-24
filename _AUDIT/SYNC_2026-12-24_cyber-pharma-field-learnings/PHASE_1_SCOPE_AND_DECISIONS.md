# PHASE 1 — SCOPE, CLASSIFICATION AND DECISIONS (Gate 1 evidence record)

> **Run:** `SYNC_2026-12-24_cyber-pharma-field-learnings` · **Campaign:** December 2026 — Cyber Pharma Field Learnings
> **Seat:** Claudy (Sync Engineer) · **Skill:** `factory-docs-update` v0.8-DRAFT · **Date:** 2026-12-24 (Asia/Dhaka)
> **Status:** PRESENTED AT GATE 1 — awaiting Operator APPROVED. Run-state / planning write (D2). Nothing canonical has been written. No branch, no commit, no push.
> **Companions:** `PHASE1_LEDGER.md` (every item, every ID) · `REFERENCE_INDEX.md` (external packages) · `OPERATOR_RECIPE_NOTES.md` (operator lessons log)

Evidence labels follow D12: EVIDENCE (seen) · INFERENCE (reasoned) · CLAIM (a document says so) · GAP (expected, not found) · QUESTION (needs the Operator).

---

## 1. Discovery

| Item | Finding | Label |
|---|---|---|
| Location | Hub clone at `C:\_MY_PROJECTS\app-factory-docs-v1`; remote `origin` = `https://github.com/ahmedmusawir/app-factory-docs-v1.git` | EVIDENCE (`git remote -v`) |
| Branch and commit | `main` at `bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a`; `origin/main` the same after `git fetch origin`; 0 ahead, 0 behind | EVIDENCE (`git rev-parse`, `git rev-list --left-right --count`) |
| **Proposed BASE_SHA** | `bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a` — the launch prompt names no other base and this is a production sync to `main` | proposal |
| Resume detection | NOT a resume. The only `_AUDIT/SYNC_*` folder is `SYNC_2026-10-15_doctrine-part2`; its `CLOSEOUT_VERIFICATION.md` records "ACCEPTED … MERGE-READY"; its remote branch tree `9d555ac2…` equals the `main` tree `9d555ac2…` (rebase-merged). No local `docs/sync-*` branch. No partial `_ARCHIVE/` additions. | EVIDENCE |
| `RECOVERY.md` | Stale: describes the October run on `/home/moose/...`, "Independent QA pending". Contradicted by git. Advisory only; rewritten as this run's state. | EVIDENCE; DRIFT-2026-12-24-01 |
| Session file | `session_2026-12-24.md` did not exist; created at the repo root (run-state write) | EVIDENCE |
| Working tree | NOT clean before this session: six tracked root session files deleted on disk; `_INBOX/` untracked. See §6.4. | EVIDENCE (`git status --porcelain`) |
| `core.autocrlf` | `true` — archive fidelity must use the Git-object method (D7) | EVIDENCE |
| MANIFEST versus disk | MANIFEST states 34 live docs (L6, L14); disk has 34 files matching `0?_*/*.md`. No baseline drift in the count. | EVIDENCE |
| Lint baseline | **NOT CAPTURED.** `python`, `python3` resolve to the Microsoft Store alias (exit 9009); `py` absent. | GAP-2026-12-24-06 |
| Lint baseline, inferred | 0 findings / PASS. Basis: the October run's independent closeout check recorded `python3 -B -I lints/run_all.py` → exit 0, four lints PASS, at commit `4c54292`; the two later commits are titled as record-only. | INFERENCE — must be replaced by a real run before Gate 2 |
| CI | `.github/workflows/doctrine-lint.yml` runs `python lints/run_all.py` on Python 3.12 for pushes and PRs to `main` | EVIDENCE |
| Lint scope | Top-level `*.md` in the five tier folders, plus `MANIFEST.md` and `CHANGELOG.md`. Templates (`_templates/`) and workflow files (`_workflows/`) are NOT linted. | EVIDENCE (`lints/lint_common.py` L3, L37–43) |
| GitHub MCP | Not needed; local git at a Hub clone is the standing route | — |
| Remote branches | Six non-main branches remain on the remote, including the merged October sync branch | EVIDENCE; DRIFT-2026-12-24-02 (reported, not this run's) |

Anti-patterns most relevant to this job's shape: **AP-16 propagation by memory** (103 entries aimed at about fifteen documents, with the same rule proposed up to six times) and **AP-15 adjudicating instead of propagating** (every entry is a candidate; several collide with live doctrine).

---

## 2. Verified intake inventory

Expected by the launch prompt: four campaign journals, four doctrine journals, two Prototyping Playbook candidates — ten Markdown documents.
**Found: exactly ten Markdown files, no sub-folders, no other files.** All ten read completely. Hashes, sizes and line counts are in `PHASE1_LEDGER.md` Part 1.

| Group | File | Covers | Bytes |
|---|---|---|---|
| Campaign journal | `CAMPAIGN_JOURNAL_APBM007A_QA_LAB_2026-12-24.md` | APBM-007A, 10–16 Nov 2026 | 15,642 |
| Campaign journal | `QA_CAMPAIGN_JOURNAL_APBM007B.md` | APBM-007B QA, 16–18 Nov | 25,401 |
| Campaign journal | `QA_CAMPAIGN_JOURNAL_ABM007_FINAL.md` | ABM007_FINAL and CUSTOMER_FEEDBACK_RWO_01, 24 Nov–5 Dec | 28,177 |
| Campaign journal | `QA_CAMPAIGN_JOURNAL_PROTOTYPES_P7.md` | Twelve prototypes, 30 Nov–24 Dec | 19,386 |
| Doctrine journal | `CYBER_PHARMA_P7_APBM007A_DOCTRINE_JOURNAL.md` | 20 process entries + 14 technical facts | 21,512 |
| Doctrine journal | `CYPH_APBM007B_QA_DOCTRINE_JOURNAL.md` | 22 entries | 31,046 |
| Doctrine journal | `CYPH_ABM007_FINAL_QA_DOCTRINE_JOURNAL.md` | 21 entries | 24,284 |
| Doctrine journal | `CYPH_P7_PROTOTYPES_QA_DOCTRINE_JOURNAL.md` | 26 entries | 22,541 |
| Playbook candidate A | `PROTOTYPING_PLAYBOOK.md` | "Version 0.1 (candidate)", QA Lead seat | 22,001 |
| Playbook candidate B | `PROTOTYPING_PLAYBOOK (1).md` | "v1.0", Architect seat, no author stated | 11,872 |

Observations:

- All ten files were written or exported on 2026-12-24. All eight journals name one author seat: the QA Lead ("Friday"). There is no Architect-authored and no Engineer-authored journal in the batch.
- Each doctrine journal names its companion campaign journal, and each campaign journal names its companion doctrine journal. The four pairs are complete.
- The two playbook files are NOT a file and its duplicate. Different hashes, different length (248 versus 57 lines), different structure and partly contradictory content (§4).

---

## 3. Verified external reference inventory

Location: `C:\_MY_PROJECTS\FACTORY_SYNC_REFERENCE`. Expected: eight ZIP packages. **Found: exactly eight ZIP files, nothing else.** Full record: `REFERENCE_INDEX.md`.

| Package | Bytes | Files | CRC test | What it is |
|---|---|---|---|---|
| `RRM-001-CYBER-PHARMA.zip` | 22,370 | 12 | PASS | As-issued, pre-execution repair pack |
| `RRM-002-CYBER-PHARMA_pack_v1.0.zip` | 26,409 | 13 | PASS | As-issued, pre-execution repair pack |
| `RRM-003-CYBER-PHARMA_pack_v1.0.zip` | 31,485 | 15 | PASS | As-issued, pre-execution repair pack |
| `RRM-004-CYBER-PHARMA_pack_v1.0.zip` | 60,680 | 23 | PASS | As-issued, pre-execution repair pack; first QAM pilot |
| `APBM-003-CYBER-PHARMA_PACK_v1_0.zip` | 114,501 | 51 | PASS | As-issued, pre-execution phase build pack |
| `APBM-007A-CYBER-PHARMA_PACK_v0_2_R1.zip` | 304,378 | 75 | PASS | Plan-approved pack, engineering recon not yet released |
| `APBM007B_BUILD_PACK_v1_0.zip` | 1,262,466 | 123 (+259 in four nested ZIPs, all PASS) | PASS | Build pack with recon evidence receipts; build not yet released; an amended successor of the archive its reviewer verified |
| `ABM007_FINAL.zip` | 12,210,831 | 107 | PASS | Authoring-review candidate, pre-execution |

Method (all read-only): SHA-256 with `sha256sum`; integrity with `unzip -t` (full CRC of every member); listing with `unzip -l`; extraction into separate new folders in session temporary storage outside the repository; original hashes re-checked after extraction — unchanged. No embedded script was run and no embedded instruction was followed.

**RRM-002 ("unusually small").** Complete for what it claims to be. EVIDENCE: 13 files, 44,903 bytes uncompressed, CRC clean; every file its own README and read order names is present; IDs, criterion ranges and branch names agree across files. Its archive (26 KB) is larger than RRM-001's (22 KB); the four RRM packs are small because they are text-only and their `evidence/` folders hold only a README. The files it lacks (`ENVIRONMENT_PREFLIGHT.md`, `DIRECTOR_CHECKPOINTS.md`, the QAM set) were introduced in RRM-003 and RRM-004 and are never referenced by RRM-002. One oddity: it is the only pack whose root folder carries the `_pack_v1.0` suffix. LIMIT: whether a later revision or an executed copy exists elsewhere cannot be told from the archive.

**The most important limitation, for all eight.** Every package is a *before* picture: the pack as issued to the team, not the record of what happened. Execution logs, evidence folders, QA reports and certificates inside them are empty templates. What actually happened in each campaign is told only by the intake journals (and, for RRM-003, by a closeout summary quoted in RRM-004's first prompt). The packages therefore corroborate *how the method was packaged*; they do not independently corroborate the journals' accounts of *how it ran*.

**A useful confirmation.** The eighteen Factory playbook copies bundled inside the packs as governing snapshots are content-identical to the Hub's live files at BASE_SHA (after line-ending normalization). EVIDENCE: `git hash-object` of each normalized copy equals `git rev-parse HEAD:<path>`. So the campaigns ran against today's doctrine, and the journals' section citations (QAM §10, §11, RRM §7, …) point at the text that is live now.

---

## 4. Prototyping Playbook comparison

Neither file was assumed authoritative from its name, timestamp or size.

### 4.1 What each one is

| | Candidate A — `PROTOTYPING_PLAYBOOK.md` | Candidate B — `PROTOTYPING_PLAYBOOK (1).md` |
|---|---|---|
| Self-description | "Version 0.1 (candidate) … Not doctrine until the Director rules and DocSet Sync lands it" | "v1.0 · 24 December 2026" |
| Author and provenance | Stated: "Written by the QA Lead seat from the Cyber Pharma pre-Phase 5 prototype campaign: twelve prototypes" | Not stated. Written for the Architect: "An Architect uses this playbook when…" |
| Length and form | 248 lines, 18 numbered sections, tables, checklists, anti-patterns, version history | 57 lines, 7 dense sections, two tables |
| Header | Near Hub format (single line Version · Date · Status; tier; Pairs with) | Not Hub format (title line; no Status; no Pairs with; no version history) |
| Traceability | Each rule maps to a `PDC-nn` entry in the prototype doctrine journal; rules marked "Ruled" where the Director ruled | None |
| Generality | Carries Cyber Pharma specifics ("No patient information", "#8 … #12", "278 results") | Fully generic; ends "Keep client-specific rules in their project" |
| References to other files | The two companion journals (present in the intake) | `templates/CONTRACT.md`, `templates/CLOSURE.md`, `templates/REGISTER.csv`, `WORKED_EXAMPLE.md` — none in the intake (GAP-2026-12-24-05) |

### 4.2 Content only one of them has

**Only in A:** the definition and "stop when the question is answered"; the prototype index columns; a lifecycle table with exit evidence per stage, including Preparation as a named stage; the twelve-item contract contents; the independent-expectations set (reference program, anchor, hidden set, wrong-expectation control, planted defects, fixture hashes first); the six-step release gate for a real source; the public-source collection rules; the handoff package contents and the four statements that must not blur; the eleven-step verification; storage; the carry-forward table; working through the Director; anti-patterns; three checklists.

**Only in B:** the decision test at the start ("if neither outcome changes the build, skip the experiment"); the triage table for how much work a question deserves; a Business owner seat; a time or effort limit with a stop condition; the source inventory fields (identity, checksum, owner, allowed use, retention; credentials by opaque reference only); the Architect validating and freezing the contract; controls for live work (attempt limits counted durably, fail closed, no automatic switch of environment, "a remaining budget is not permission"); what to do when access happened early ("never backdate permission"); an allowlist for evidence exports; guidance by kind of work (financial, matching, human workflows, asynchronous imports); classifying a disagreement (implementation, contract, fixture, QA checker, environment, open policy); a verdict model in four separate dimensions; the explicit relation to module QA ("PARTIAL is never a QAM verdict"); transfer with acknowledgement by the receiving Architect and a deadline tied to a build gate; a campaign close review.

### 4.3 Where they contradict

| # | Point | Candidate A | Candidate B | Why it matters |
|---|---|---|---|---|
| 1 | Is a prototype a module? | "A prototype is **not** a module. It has no module identity, no QAM, no Gate Q and no Gate D." | "PROTO is a naming convention… Every new Factory module includes its complete module-specific QAM from authoring… Never infer a waiver from a past lab's staffing." Reads as: module QA rules still apply around a prototype. | Live QAM §1 says every new Factory module MUST contain a QAM. Whether that reaches prototypes is a QA-authority ruling. |
| 2 | Who owns the contract? | Architect writes the initiation brief; the QA Lead writes the contract; the Architect reviews the closure. | "The Architect validates and freezes the complete contract, including any QA-authored draft, before implementation." | A's own journal reports that every Stage 0 defect was a defect in the QA Lead's contract. |
| 3 | Numbers | "Fix the numbers at the start. Never renumbered." | "Sequence numbers are display order. Use a permanent name… keep old numbers as aliases." | Reconcilable (below). |
| 4 | How a prototype ends | Six dispositions: CLOSED — PASS / APPROVED TO STORE, CLOSED — PARTIAL, CLOSED — BLOCKED, PAUSED, DEFERRED, TECHNICALLY CLOSED. No FAIL. | Four dimensions: criterion grade (PASS / FAIL / NOT RUN / DEFERRED); evidence result (PASS / PARTIAL / FAIL); work status (ACTIVE / PAUSED / CLOSED); permission. | The prototype journal says A's vocabulary was RULED (PDC-16). |
| 5 | QA Executor | "Used only when an independent exercise needs a second, uninformed performer. Not routine." | "Independently challenges and runs the approved plan when assigned… Preserve the ordinary QAM seat rules." | Follows from point 1. |
| 6 | Version on arrival | 0.1, candidate | 1.0 | Hub law: the cargo's version claim is verified, never trusted. |

### 4.4 Recommendation

Land **one** canonical document, `03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md`, built from both:

- **Skeleton from A.** It already has the Hub's shape, the checklists an operator can follow by ear, and a traceable link from each rule to a journal entry and, where it exists, a Director ruling.
- **Merge in everything listed under "Only in B".** B supplies the decision test, the live-work and early-access controls, the failure classification and the transfer step, which A lacks.
- **Generalize A's Cyber Pharma specifics** into neutral rules; keep a short provenance line.
- **Resolve the six contradictions by Operator ruling** (decision K-02, with a recommendation for each).
- **Drop B's four references to files that were not supplied**, unless they arrive before Gate 2.
- Every sentence that is neither A's nor B's own wording is marked ENGINEER-PROPOSED in the UPDATE MAP and shown in full at Gate 2 (D15).

Nothing valuable in either file is discarded: both candidates are preserved byte-for-byte in `INTAKE_SNAPSHOT/`, and the map will carry a section-by-section source table (A, B, or merged).

---

## 5. Classification and scope

### 5.1 Classes

| Class (taxonomy) | Units | Treatment |
|---|---|---|
| 2 — DOCTRINE JOURNAL / LESSON | 4 files → 103 entries | One ledger row per entry. Every entry is a candidate; Gate 2 decides each. |
| 3 — NEW CANONICAL DOCUMENT | 2 files → 1 document | Blocked on K-01 / K-02, then one new document. Forces LARGE by itself. |
| 7 — SUPPORTING / NONCANONICAL ASSET | 4 files | Preserved in `INTAKE_SNAPSHOT/`; evidence for the entries. |

### 5.2 The 103 entries by provisional disposition

Counted from the ledger rows (the rows are the authority).

| Provisional disposition | Count | Which |
|---|---|---|
| CHANGE (candidate; wording and placement at Gate 2) | 96 | all others |
| BLOCKED — needs an Operator ruling before wording can be proposed | 4 | QDB-04 and QDC-19 (K-04); QDB-06 (K-03); PDC-01 (K-01 / K-02) |
| SPLIT — returned to the project | 3 | PDC-24, PDC-25, PDC-26 (XB-03) |

Seven of the 96 CHANGE entries also name a 10x Lab playbook as one of their homes; that portion alone is parked (XB-01) while the Hub portion proceeds.

### 5.3 Provisional impact on the Hub (from the entries' own named homes; confirmed only after the Phase 2 search)

| Area | Documents | Driven by |
|---|---|---|
| Constitution | SOFTWARE_FACTORY_PLAYBOOK (possibly APP_FACTORY_BLUEPRINT for the pipeline router) | D-20, PDC-01, PDC-23 |
| Pipeline agents | ARCHITECT_PLAYBOOK, ENGINEER_PLAYBOOK, HANDOFF_PACKAGE_PLAYBOOK | D-04, -05, -07, -13, -15; QDB-14, -16; QDC-04, -05, -09; PDC-03, -05, -06, -08, -12, -17, -21 |
| Build methodology | **QAM_PLAYBOOK** (about forty entries), QA_PLAYBOOK, RRM_PLAYBOOK, DEPLOYMENT_PLAYBOOK, TESTING_PLAYBOOK; **new PROTOTYPING_PLAYBOOK** | most entries |
| QAM templates | up to ten of the 25 existing files (PREFLIGHT, RISK_REQUIREMENTS, APPROVAL, FINDINGS, TEST_PLAN, AC_EVIDENCE_MATRIX, CERTIFICATION, CLEANUP_REPORT, MANIFEST, ENGINEERING_HANDOFF); eight named templates do not exist (GAP-03) | D-03, -08, -14, -19; QDB-05, -11, -19, -20, -22; QDC-03, -05 |
| Reference manuals | STRIPE_SUBSCRIPTIONS_PLAYBOOK, AUTH_MANUAL, DATABASE_MANUAL, API_AND_SERVICES_MANUAL; a home to be chosen for T-12…T-14 | T-01…T-14; QDB-10, -12; QDC-17, -20 |
| Workflow documents and diagrams | Four `_workflows/*.md` and four SVGs describe QA and repair routing; they change only if K-04 changes the default repair chain | K-04 |
| Indexes | MANIFEST (new row, count 34 → 35, dependency map, appendix), CHANGELOG (one row per bumped doc) | caused by the run |
| Archive | One `_ARCHIVE/` snapshot per bumped canonical doc (about 14–18) | D7 |
| Other | `_INBOX/.gitkeep` (Operator instruction) | launch prompt §5 |
| Existing mentions to disposition | "prototype" appears 12 times in 7 live docs (BLUEPRINT, DESIGNER, HANDOFF_PACKAGE, BUG_FIX, FFM, QA, TESTING) | new playbook |

**Not expected to change:** `05_DESIGN_SYSTEM/` (unless a T-13 / T-14 home is chosen there), `10x Lab/`, `lints/`, `.github/`, `_SKILLS/`, `_OTHERS/`, root `CLAUDE.md`.

### 5.4 Reusable method versus Cyber Pharma business (the filter proposed in K-07)

Lands (as a rule, in neutral words): process rules about QA runs, repairs, handoffs, deployment, evidence, privacy, decisions, and the prototyping method.

Does not land, or lands only as a labelled example:

- The six 007A rulings the journal itself marks engagement-specific (Mission Control scope, placeholder legal text, "Option B", the extra identity and purchase allowance, deferrals to 007B, restore accepted as not proven).
- PDC-24, PDC-25, PDC-26 — pricing units, reference-data history, claim identifiers.
- Product, pharmacy, pricing, vendor, people and persona names; commit SHAs; campaign numbers; the 007B list of thirteen budget limits (an example of a list, not the list).
- "pharmacy-domain correctness" in PDC-23 becomes "business-domain correctness".
- Provider facts T-01…T-14 land as dated field notes (K-06), because they are one project's observations of third-party behaviour in November 2026.

Also not promoted: further candidate lessons visible only in the reference packages (for example an exact-colour verification rule, a visual-approval gate bound to the artifact, a brand conflict register, an engineering preflight file). No intake journal proposes them. They are noted in `REFERENCE_INDEX.md` for a future journal; they are not approved intake.

---

## 6. Genuine conflicts and missing evidence

### 6.1 Conflicts between intake and live doctrine (type CONFLICT → Operator rules)

| # | Intake says | Live Hub says | Decision |
|---|---|---|---|
| 1 | QDB-04, QDC-19 (RULED in two campaigns): after Q1 the QA Lead instructs the Engineer directly and writes the bounded repair instruction; the Architect steps out until closeout. | `QAM_PLAYBOOK.md` §11: "Lead disposition → Architect ruling/bounded repair instruction → Engineer repairs". `RRM_PLAYBOOK.md` §9: "Architect/Director resolve scope or contract questions and issue a bounded repair instruction". | K-04 |
| 2 | Candidate A, PDC-01: a prototype has no QAM, no Gate Q, no Gate D. | `QAM_PLAYBOOK.md` §1: "Every new Factory module MUST contain a complete, module-specific `QAM/`". Candidate B leans the other way. | K-02 item 1 |

### 6.2 Conflicts inside the intake

| # | Conflict | Decision |
|---|---|---|
| 3 | QDB-06, marked CONFLICT by its own author: on one day the Director said QA should use his running apps, and later that the Executor should own the whole runtime. | K-03 |
| 4 | The two playbook candidates (§4.3). | K-01, K-02 |
| 5 | Instruction delivery: QDC-04 "a file, started by one line" versus PDC-10 "the full prompt in the message, and the same text as a file". | K-05 |
| 6 | D-18 (Executor transcribes later) versus QDB-14 (file enters the repository when issued). | K-08 (later wording wins) |
| 7 | D-04 (QA always runs production builds) versus QDC-06 (a labelled development-mode pass). | No ruling needed: QDC-06 lands as the Director-authorized exception to D-04. Shown at Gate 2. |

### 6.3 Missing evidence

| Gap | What is missing | Recommended handling (K-12) |
|---|---|---|
| GAP-01 | The text of "DC-001" (Director walkthrough inside Q2) and "DC-002" (regression strategy). Three entries extend DC-001. Not in the intake, the Hub, or any reference package. | Out of scope unless supplied. The walkthrough rule lands only as far as the QA journals themselves state it. DC-002 is recorded as deferred. |
| GAP-04 | The APBM-003 doctrine journal that four 007A entries "strengthen" or "confirm", and an Architect-side 007B journal (31 entries). Both exist only inside reference packages. | Out of scope unless the Operator puts them in `_INBOX/`. Reference material is supporting evidence, not approved intake. |
| GAP-05 | Candidate B's three templates and worked example. | Land without the references unless supplied before Gate 2. |
| GAP-02 | A prompt-engineering manual named as a home by three entries. Not a Hub document. | Land the rules in the Hub homes the entries also name. Park the manual (XB-02). |
| GAP-03 | Eight templates named as homes that the Hub does not have. | Extend existing templates first; any new template file is proposed individually at Gate 2. |
| GAP-06 | Local lint baseline. | K-09. |
| — | Authorship balance: all eight journals are from the QA Lead seat. The journals say an Architect's journal exists. | Stated for awareness; no action proposed. |
| — | The eight packages are pre-execution. They cannot corroborate how the campaigns ran. | Stated as a limit in `REFERENCE_INDEX.md`. |

### 6.4 Unexplained working-tree state (D22)

Six tracked root session files are deleted on disk (list in `PHASE1_LEDGER.md` Part 5). Present before this session acted. Not touched. Decision K-10.

---

## 7. Decision package

Each has a recommendation. "APPROVED with all recommendations" accepts the whole column.

### Needed at Gate 1

| ID | Decision | Recommendation | If declined |
|---|---|---|---|
| K-01 | Two Prototyping Playbook candidates, one canonical name. | One document at `03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md`: A's skeleton, B's unique content merged in, Cyber Pharma specifics generalized, full text shown at Gate 2. | Name the single candidate to land; the other is preserved in the snapshot only. |
| K-09 | Python is not installed; the lints cannot run. | Python 3.12 is installed before Gate 2 — by the Operator, or by Claudy on the Operator's word using `winget install Python.Python.3.12`. | The run cannot lawfully reach a commit (D9 requires a lint run before every commit). |
| K-10 | Six tracked session files deleted on disk before the session. | Restore them (`git restore`) so the tree matches BASE. Nothing in the intake authorizes removing them. If they should go, that is a named housekeeping commit at closeout. | Say "keep them deleted" and the deletion is recorded as a named housekeeping commit, separate from doctrine commits. |
| K-11 | 10x Lab boundary. | Confirm: the two 10x Lab playbooks are not edited and gain no new reference from Hub documents. Entry portions aimed at them are parked as XB-01. | An explicit scope decision naming which 10x Lab file may change. |
| K-12 | Missing predecessor material (GAP-01, -04, -05) and missing templates (GAP-03). | Proceed without them as described in §6.3. | Put the missing documents in `_INBOX/` before approving; they are classified and Gate 1 is re-presented for those items only. |

### Rulings that unblock wording — wanted now if possible, otherwise at Gate 2 with the wording in front of you

| ID | Decision | Recommendation |
|---|---|---|
| K-02 | The six playbook contradictions (§4.3). | (1) A prototype is not a module: no module identity, no QAM, no Gate Q, no Gate D — keeping B's guard sentences that a prototype result is never a QAM verdict, grants no deployment or data rights, and that no module-QA waiver is inferred from how a prototype lab was staffed. (2) The QA Lead may draft the contract; the Architect validates and freezes it before Stage 0. (3) The permanent `PROTO-<TOPIC>` name is the identity; a number once used in a signed record is never edited or reused; if the index order changes, old numbers stay as aliases. (4) B's four separate dimensions as the frame, carrying A's ruled values (PARTIAL, BLOCKED, PAUSED, DEFERRED; "technically closed, business validation pending" as its own status; "approved to store" under permission), and adding FAIL. (5) QA Executor is assigned when an independent performer is needed; not routine. (6) Lands as Version 1.0, Status Active. |
| K-03 | Who owns the QA runtime (QDB-06). | The Executor owns the whole QA runtime — its own production builds on its own ports, its own event listener, against the scratch database; the Director's apps stay up and untouched. This is the journal's proposed rule and what three later runs actually did. |
| K-04 | QA Lead instructing both seats after Q1 (QDB-04, QDC-19). | Keep the live default chain. Add the direct mode as an option the Director switches on in writing for a named module, with its limits: the QA Lead states required behaviour and bounds, never code; the Engineer lists every changed file; the Executor checks the full diff before retest; product-behaviour questions still go to the Director; the Architect still owns the contract. State the trade-off openly: the QA Lead then scopes a repair she later certifies. Workflow diagrams are not changed. |
| K-05 | Instruction delivery (QDC-04 versus PDC-10). | The file is always the record. The message carries the full text as well, unless the recipient opens the file itself, in which case a one-line start is enough. Every block names its recipient. |
| K-06 | Technical facts T-01…T-14. | Land as dated field notes with provenance ("observed November 2026; verify against current provider documentation"), not as timeless rules. |
| K-07 | Generalization filter (§5.4). | Apply it. Every translation from campaign wording to neutral wording is flagged in the map. |
| K-08 | Overlapping entries. | The later campaign's wording wins; every supersession is recorded in the map (seven are already identified, ledger Part 3). |

### Scope confirmations carried by "APPROVED"

- The 103 journal entries are admitted to the sift as candidates; Gate 2 decides each one.
- The four campaign journals are evidence only. Lessons their authors chose not to carry into the doctrine journals are not promoted.
- Run name `SYNC_2026-12-24_cyber-pharma-field-learnings`; run branch `docs/sync-cyber-pharma-field-learnings-2026-12-24`; merge target `main`; BASE_SHA as proposed.
- `_INBOX/.gitkeep` is in publication scope; it is not cargo; it survives the sweep.
- `REFERENCE_INDEX.md` is durable; the ZIPs and their extractions are never committed.

---

## 8. Proposed route

**LARGE.** Recorded as an Operator escalation ("Route this campaign LARGE. Independent QA is required."). The evidence routes LARGE independently:

| Condition | Evidence | Result |
|---|---|---|
| A1 — IDs in scope ≤ 3 | 109 | FAIL |
| A2 — canonical touch-list docs ≤ 3 | about 14–18 (provisional) | FAIL |
| A3 — no new canonical document | one new document | FAIL |
| A4 — no Factory-wide terminology change | new prototype vocabulary; a possible new operating mode | FAIL (provisional) |
| A5 — no cross-item dependency | 18 overlap clusters; 7 supersessions | FAIL |
| A6 — no high-risk governing-rule change | QA verdict authority, role authority chain, merge and Git governance, auth, payments, protected data | FAIL |
| A7 — no unresolved conflict | K-03, K-04, K-02 item 1 | FAIL until ruled |
| A8 — no blocking cross-boundary item | all XB items are non-blocking | PASS |
| A9 — search bounded and presentable aloud | not for 103 entries | FAIL (provisional) |
| A10 — waiver eligible | Operator requires independent QA | FAIL |

Execution route: local git at the Hub clone (standing ruling 2026-08-05).

Sequence after Gate 1: intake snapshot → Phase 2 propagation search and UPDATE MAP → **Gate 2** → Sol derives the acceptance spec in a fresh session → **Gate 3** → execution, one commit per document, all local → handoff → **Gate 4** → one push → Cody verifies in a fresh session → Sol's **Gate Q** → Tony opens the PR and merges → sweep.

---

## 9. Persistent empty directories

| Directory | Tracked files at BASE | Needs a placeholder? |
|---|---|---|
| `_INBOX/` | none — absent after a clone | **Yes** — `_INBOX/.gitkeep` |
| `_ARCHIVE/`, `_AUDIT/`, `_OTHERS/`, `lints/`, tier folders | yes | No |
| `agent_docs/RESPONSES/`, `agent_docs/SESSIONS/` | yes (16 and 1) | No. If a future sweep empties `RESPONSES/`, the root protocol already says "create if absent". |
| tier `_assets/`, `_templates/`, `_workflows/` | yes | No |

EVIDENCE: a scan of the working tree found no empty directory. Only `_INBOX/` needs equivalent treatment. Verification planned at Gate 4: `git ls-files _INBOX/.gitkeep` on the candidate, and Cody's fresh clone showing the folder.

A skill change is needed so that future runs do not classify the placeholder as cargo or sweep it away. That change is recorded, not made (XB-2026-12-24-04; `OPERATOR_RECIPE_NOTES.md` item S-1).

---

## 10. Exact next operator action

Reply with one of:

- **"APPROVED with all recommendations"** — accepts §7 as recommended, including restoring the six session files; and say who installs Python (you, or Claudy).
- **"APPROVED"** plus any changes by ID, for example "K-10 keep them deleted; K-04 make the direct mode the default".
- Or drop missing documents into `_INBOX/` first (K-12) and say so.

On approval Claudy copies the ten files into `INTAKE_SNAPSHOT/` and begins the propagation search. No canonical file is edited until Gate 2 (and Gate 3) have passed.
