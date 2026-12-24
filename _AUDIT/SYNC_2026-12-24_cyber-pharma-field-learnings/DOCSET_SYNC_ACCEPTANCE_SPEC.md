# DOCSET_SYNC_ACCEPTANCE_SPEC — cyber-pharma-field-learnings — 2026-12-24

> **The QA contract for this LARGE synchronization run.** Written by the QA Lead (Friday; the seat the sync skill calls Sol) after Gate 2, under the derivation-only rule (skill D20): every criterion names the approved source it comes from. No criterion comes from an implementation, from the Engineer's expected results or from the Engineer's self-assessment. The Director approves it at Gate 3 and it is frozen from then on. The QA Executor verifies against it; the Engineer may read it and may not edit it. How each criterion is checked is in `QA_LEAD/QA_EXECUTOR_INSTRUCTIONS.md`.

## 0. Header

| Field | Value |
|---|---|
| Run ID | `SYNC_2026-12-24_cyber-pharma-field-learnings` |
| Derived from | `UPDATE_MAP.md` revision 3, **APPROVED (Gate 2, 2026-12-24 17:39 Asia/Dhaka) — FROZEN**, with its wording files, proposed content and the Gate 1 and Gate 2 ruling records; `INTAKE_SNAPSHOT/`; `STANDING_INVARIANTS.md` (skill v0.8-DRAFT) |
| Map identity verified by the QA Lead | `UPDATE_MAP.md` SHA-256 `df340d6840acc09aa7e35da7497037c03b84aed2cefd6faa3691d5cad2f2f991` · frozen set `557292db7438a08abe8eabe27f0cccccf0e01d20d170d78d59f9c5b49c586728` · set approved at Gate 2 `73e3dc15d8d555312182c77311cb8ba8e00531a04e45458008c1863c71118c7d` · input ZIP `00071e0093e6e1e3bbe4ca0c52cf68a033f453d39f63f2fdc0830e73f1f8244b` |
| BASE_SHA | `bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a` |
| Branch under test | `docs/sync-cyber-pharma-field-learnings-2026-12-24` (created at Phase 4) |
| Author | Friday, QA Lead, 2026-12-24 |
| Status | DRAFT until the approval line in section 7 is filled; APPROVED and FROZEN from then on. Amendments: none |
| Verdict vocabulary | PASS / PASS WITH FOLLOW-UP FINDINGS / PASS WITH KNOWN RISK / FAIL / BLOCKED. No other |

## 1. Objective and scope

**Objective.** Prove that the candidate branch makes every approved intake item true in the DocSet, changes nothing else, and leaves the indexes, archives, references, lints and working tree in the approved state.

**In scope.** The 111 ledger IDs of map §A; the 14 documents of §C and §D; the QAM template set v0.4; the removals of §E; the dependents of §F; the index effects of §G; the references of §H; the preservation constraints of §L; the commit plan of §N.

**Out of scope. None of these can fail the run:**

- The seven parked items XB-2026-12-24-01 to -07 (map §J), and the three project findings -107, -108, -109 returned to Cyber Pharma.
- Baseline drift DRIFT-2026-12-24-02 and -04, graded only as "unchanged".
- Whether an approved rule is a good rule. Policy was settled at Gate 2.
- A QA Lead adoption review of template set v0.4. Gate Q checks that the set landed as approved. The label "NOT REVIEWED BY THE QA LEAD" stays true and is changed only by a later adoption record.
- Anything found outside the approved scope: a Follow-Up Finding, routed as future intake.

**Preconditions. If one is unmet the result is BLOCKED, not FAIL:**

1. `CONTENT_SHA` is recorded in `SYNC_HANDOFF.md` §0 and is an ancestor of `QA_START_SHA`, which the QA Executor reads from `origin`.
2. The approved map, this approved specification and `INTAKE_SNAPSHOT/` are in the run folder at the candidate.
3. The Gate 4 approval record is on the branch.
4. The Gate 3 correction request (AC30) has a recorded Director answer: approved as AMENDED-v1, or declined.
5. The lint runner and `gate_q_check.py` execute on the QA machine.

## 2. Acceptance criteria

All criteria are graded at Gate Q. Families are those of `STANDING_INVARIANTS.md`. In the evidence column, **M** is mechanical: the output of `QA_LEAD/gate_q_check.py` or the command named. **R** is a read by a person, cited as path and line at the candidate. Where both are named, both are required: the program proves the approved words are there, the read proves that the surrounding live text agrees with them.

`QAM §n` means `QAM_PLAYBOOK.md` section n, and so on. "Row" means a row of the approved wording files.

### 2.1 Traceability and scope

| AC | Family | Requirement | Derived from | Evidence | Fails if |
|---|---|---|---|---|---|
| AC1 | AC-T | The ledger holds 111 IDs, each once, and the handoff's disposition table gives each the same single outcome as map §A: CHANGE 99; CHANGE merged into the new document 2 (-005, -006); CHANGE + NO-CHANGE 2 (-012, -053); CHANGE + REJECTED 1 (-022); SPLIT 3 (-107, -108, -109); NO CANONICAL CHANGE 4 (-001 to -004) | STANDING AC-T; MAP §A | M; R: the handoff table against §A | An ID is missing, repeated, or has a different outcome |
| AC2 | AC-T | Each ID that drives a change is named in the commit message and the CHANGELOG row of every document it changes, and in that document's new Version History row where the approved row text names IDs | STANDING AC-T; MAP §A, §C, §G, §N | M | An ID is absent from its commit or CHANGELOG row. The gap in the approved QA_PLAYBOOK row is graded in AC30 |
| AC3 | AC-T | Nothing in the DocSet is attributed to -001 to -004 or -107 to -109. D-06's first paragraph is already true at `RRM_PLAYBOOK.md` line 87 of BASE, unchanged. QDB-13 item 3 does not appear as a rule | MAP §A (-012, -053), §J#3 | R: the BASE line 87 text at the candidate; search for the three project IDs | A returned or no-change item was landed |
| AC4 | AC-S | Changed paths equal the approved list: 13 documents and 25 existing templates modified, MANIFEST and CHANGELOG modified, 1 new playbook, 3 new templates, 38 archive files, `_INBOX/.gitkeep`, 6 session files deleted; plus the run folder, `RECOVERY.md`, new session files and new files under `agent_docs/RESPONSES/` and `agent_docs/SESSIONS/` | STANDING AC-S; MAP §C, §D, §E, §G, §N | M | Any other path changed, or an approved path did not |
| AC5 | AC-S | Every changed line in the 13 documents and the template set is an approved row, word for word, at its approved place; the new playbook and three new templates equal the proposed text with the landing date filled in | STANDING AC-S; MAP §C, §D; all wording files | M | Any line differs from BASE plus the approved rows. A difference only in blank lines is read, not failed |
| AC6 | AC-S | After `CONTENT_SHA` only run records changed. `agent_docs/SESSIONS/response_*` files count as run records, because map §N allows them although the skill's own list omits them | STANDING AC-S; MAP §N | M | A tier document, MANIFEST, CHANGELOG or archive changed after `CONTENT_SHA` |
| AC7 | AC-S | Text marked as not landing is absent: Row QAM-18, the five conditional template spans, Row TPL-R3, the whole `ALT_NOT_PROPOSED` file, and the first of the two STRIPE-02 blocks | MAP §C ("Rows that exist in a wording file but do NOT land"); `C_STRIPE_SUBSCRIPTIONS_PLAYBOOK.md`, Engineer review | M; R: `STRIPE_SUBSCRIPTIONS_PLAYBOOK.md` "Provider Events and Deadlines" is the short version | Any of that text is live |

### 2.2 Git authority

| AC | Family | Requirement | Derived from | Evidence | Fails if |
|---|---|---|---|---|---|
| AC8 | AC-C | The Hub synchronization row of `DEPLOYMENT` §3 gives branch preparation, staging, commits and approved publication to the designated Sync Engineer, inside the Hub only, after Gate 4; the pull request and merge to the Director alone; no agent pushes directly to `main` | Row DEP-02; ruling K-14 (RUL-16) | M; R: the row, and `RRM` §7's pointer to it | Any of the four parts is missing or another live line contradicts it |
| AC9 | AC-C | In application modules every Git mutation stays with the Director. No live text extends the Hub exception to application engineering or QA execution | K-14; MAP §L#2; Rows DEP-02, QAM-17 | M: preserved lines; R: every use of commit, push, merge and branch in added text | A module seat other than the Director is given a Git mutation |
| AC10 | AC-C | Git command rehearsal is allowed only in a disposable, isolated clone, and a rehearsal is not described as authority to act on the real repository | Row ENG-01; ruling K-17 | R: `ENGINEER` §17 | The limit is missing or weakened |

### 2.3 QA Executor authority and the QA run

| AC | Family | Requirement | Derived from | Evidence | Fails if |
|---|---|---|---|---|---|
| AC11 | AC-C | `QAM` §11 states the standing authority with all seven permitted activities, all ten prohibitions, the original-scope limit, renewed authorization for changed scope, new effects, new authority or explicit stops, and expiry with the campaign or earlier revocation | Row QAM-17; Gate 2 ruling on standing authority | M; R: count both lists | An item is missing, or authority is open-ended |
| AC12 | AC-C | A previously authorized retest needs no repeated Director release. Every place that describes `RELEASED FOR Q4` makes it a QA Lead dispatch: `QAM` §11 and the nine template places of TPL-14a to TPL-14i. The Director's Q2 release is unchanged | Rows QAM-17, TPL-14a to -14i; MAP §K.4#1 | M; R: every "Director release" in the template set refers to Q2 | A live line still requires a Director release for Q4. The two lines already known are graded in AC30 |
| AC13 | AC-C | One stop rule everywhere: only the eight stop types stop work; an isolated failure is a finding and unaffected work continues; a plan applies the eight types and adds none; explicit Director stops and safety, privacy, evidence and effects limits stay binding | Rows QAM-01, -15, -15b, -16, TPL-13 | M; R: `QAM` §10, §11 and `QAM_TEST_PLAN.md` read together | A live line lets a plan or the QA Lead add a stop type, or removes a Director or safety stop |
| AC14 | AC-C | Default repair routing is intact. Direct QA Lead routing is optional, off unless the Director activates it in writing for one named module, and does not carry over | Row QAM-02; ruling K-04; MAP §L#3 | M: preserved lines and workflow files; R: `QAM` §3 and §11 | The option reads as the default, or the default was edited |

### 2.4 Post-certification changes and deployment

| AC | Family | Requirement | Derived from | Evidence | Fails if |
|---|---|---|---|---|---|
| AC15 | AC-C | The cosmetic exception in `QAM` §14 is narrow and conditional: seven requirements, four named seat duties, proportional verification, the original certified candidate still identifiable, and no uncertified successor presented as the certified one | Row QAM-23, first paragraph | M; R: count the seven requirements and four duties | A requirement or duty is missing, or the exception reads wider |
| AC16 | AC-C | Functional changes always return for QA retest and an updated certification disposition, in all nine named categories. No broad Director waiver exists. `RRM` and `QAM` agree, including for customer feedback that arrives between certification and deployment | Rows QAM-23, RRM-04, RRM-05 | M; R: `RRM` §9 and §10 against `QAM` §14 | Any live route lets a functional change skip retest |
| AC17 | AC-C | Both record-completion procedures are stated. The alternative carries all eight mandatory conditions, one records-only commit behind a path guard with a proving diff, and the sentence that the cosmetic exception does not authorize deployment under it. The original order of RUL-03 is unedited | Row QAM-23, second paragraph; ruling K-15; MAP §K.2, §L#5 | M; R: count the eight conditions | A condition is missing, or the alternative reads as permission to bypass QA, release controls or Director authority |
| AC18 | AC-C | `DEPLOYMENT` §5.5 exists, cites RUL-17, holds the bundle and verification plan, the settings rule, the named recorder with names and never values, grants no deployment authority and closes no open item. Sections 7 and 8 remain open as they were | Row DEP-01; ruling K-20 | M; R: §5.5, §7, §8 | The section grants authority, or an open item reads as closed |

### 2.5 Credentials and cleanup

| AC | Family | Requirement | Derived from | Evidence | Fails if |
|---|---|---|---|---|---|
| AC19 | AC-P | The established `.env.qa.local` convention inside the local application project is preserved at all seven places. No live line moves the QA credential file outside the repository | Ruling K-13; MAP §L#1; -022 | M; R: `QAM` §12 and §14 | A relocation rule appears, or a listed line changed. The one approved exception is in AC30 |
| AC20 | AC-C | QA credentials are dedicated and disposable, never production credentials and never shared across environments; settings are reported by name and never by value; a tool that reads a real settings file is run by the Director or under a written, one-time exception | Row QAM-19; ruling K-13 | M; R: `QAM` §12 | Any of these is missing or contradicted |
| AC21 | AC-C | Cleanup follows the seven-step order. Archival is verified before the repository copy is removed. The private archive is Director-controlled, its location project-specific, with no workstation path anywhere in the DocSet's added text. Playbook and `QAM_CLEANUP_REPORT.md` agree | Rows QAM-21, TPL-07a, TPL-07b; MAP §K.4#7 | M; R: both places | Removal can come before verified archival, or a personal path appears |

### 2.6 Director walkthrough

| AC | Family | Requirement | Derived from | Evidence | Fails if |
|---|---|---|---|---|---|
| AC22 | AC-C | Every new QAM includes a QA Lead-approved, risk-based human walkthrough within Q2, before certification, with prepared instructions and expected results. Incomplete required checks stay BLOCKED or PENDING. The record holds the Director's actual observations, classification, repair and retest routing, and his recorded disposition. Playbook, plan template and execution report agree | Rows QAM-14, QAM-S1, QAM-R6, TPL-11a, TPL-11b; ruling SA-1 (-110) | M; R: `QAM` §10, §18; `QAM_TEST_PLAN.md` §10; `QAM_EXECUTION_REPORT.md` | A live line makes the walkthrough optional, or a pending check can be shown as passed |
| AC23 | AC-C | Gate Q and Gate D stay separate: the walkthrough belongs to Q2 and Gate Q; Gate D verifies the deployed revision and external configuration; technical verification is not called business validation; fixture sign-in is not proof of the normal login or email path | Row QAM-S1; Rows QA-03, SFP-03; MAP §K.2 | M; R: `QAM` §10, §14; `QA` §11, §13 | The two gates are merged, or one is offered as proof of the other |

### 2.7 Mandatory regression

| AC | Family | Requirement | Derived from | Evidence | Fails if |
|---|---|---|---|---|---|
| AC24 | AC-C | `QAM` §8 makes a dedicated regression component mandatory in every QAM, with a plan, a matrix and results, the nine plan contents, the matrix contents, all fourteen principles, and governed ownership of durable assets, fixtures, credentials and effects | Row QAM-R2; ruling SA-2 (-111) | M; R: count the fourteen principles | A principle or required content is missing, or any wording makes regression optional |
| AC25 | AC-C | The application owns its durable automated tests; the QAM owns the plan, mapping, evidence and disposition; suites are named and not copied; coverage accumulates across modules; confirmed defects gain a durable check or a documented reason for manual coverage | Rows QAM-R2, QAM-R4, QA-07, TEST-02, ENG-03 | M; R: the five places | Ownership is stated differently in any place |
| AC26 | AC-C | Required regression is complete before Gate Q, and a new unresolved regression affecting required behavior blocks certification. The older allowance to carry a dependency group forward by written Director ruling does not reach required regression | Rows QAM-R5, QA-07, TPL-12d; ruling SA-2 | M; R: `QAM` §8, §14; `QAM_CERTIFICATION.md` | A module could be certified with required regression incomplete |
| AC27 | AC-C | The three new templates carry every field the ruling requires. Plan: nine content sections plus amendments. Matrix: identifier, feature, risk, method, expected result, test or procedure, evidence, status, disposition. Results: candidate identity, environment, results, counts, manual outcomes, proven pre-existing failures, new regressions, repairs and retests, evidence locations, final disposition by the QA Lead | MAP §D; `PROPOSED_CONTENT/`; ruling SA-2 | M; R: section list of each file | A required field is absent, or a failing test can be skipped without a recorded reason |
| AC28 | AC-C | The rest of the template set points at the component: README file table, test plan, engineering handoff, packaging list, execution report, certificate | Rows TPL-12a to TPL-12f, QAM-R1 | M; R: the six places | A QAM made from the set could be completed without meeting the regression files |
| AC29 | AC-C | `QA` §19, `TESTING`, `ENGINEER` §17, `ARCHITECT` and `RRM` state their part and point to `QAM` §8 without restating it differently | Rows QA-07, TEST-02, ENG-03, ARCH-03, RRM-06 | M; R: the five places | Two documents give different rules |
| AC30 | AC-C, AC-T | **Corrections the QA Lead asked for at Gate 3.** (a) The single permission table in `QAM_ENTRY.md` §3 lets the QA Executor write the regression plan and matrix drafts, their status and evidence cells and `REGRESSION_RESULTS.md` §1 to §9, and lets the QA Lead write plan amendments, matrix dispositions and results §10. (b) The Director row of that table and the owner line of `QAM_APPROVAL.md` give the Director the Q2 release only, and the Q4 dispatch to the QA Lead. (c) `QAM_APPROVAL.md` §2 has a field for the regression plan's SHA-256. (d) The QA_PLAYBOOK Version History row also names -017, -048 and -084. In (b) the credential words of the Director row are unchanged | Rows TPL-12a, TPL-14 family, QAM-17, QAM-R1, QAM-R2; `REGRESSION_PLAN.md`, `REGRESSION_MATRIX.md` and `REGRESSION_RESULTS.md` owner lines; MAP §A, §C#10; AMENDED-v1 if approved | M prints the lines; R: compare with the AMENDED-v1 rows | AMENDED-v1 is approved and any of (a) to (d) is not true. **If the Director declines it:** (a) to (d) are not failed; they are recorded as a known risk he accepted, and the best available verdict is PASS WITH KNOWN RISK |

### 2.8 Prototyping method

| AC | Family | Requirement | Derived from | Evidence | Fails if |
|---|---|---|---|---|---|
| AC31 | AC-C | `PROTOTYPING_PLAYBOOK.md` 1.0, Active: a prototype is not a module and has no QAM, Gate Q or Gate D; it is verified against its contract without full QAM certification; its code is not product code; every new module still carries its complete QAM; a waiver is never inferred | MAP §D; rulings K-01, K-02, K-21; -005, -006, -084 to -105 | M; R: §1 | A prototype can stand in for a module or skip independent verification |
| AC32 | AC-C | The six disagreements between the two source candidates are resolved one way throughout. The QA Lead drafts and the Architect freezes the contract; the permanent `PROTO-<TOPIC>` name is the identity; the QA Executor is assigned only when needed | Rulings K-02, K-21; `D_PROTOTYPING_PLAYBOOK.md` §3 | M; R: §2, §3, §5, §11 | Two sections give different answers to one of the six points |
| AC33 | AC-C | Synthetic data first. A real source is analysed only after the six gate steps in order; the Director writes the release file; nothing real leaves the private folder; regulated personal data is a stop | MAP §D; playbook §7 | M; R: §7.1 to §7.4 | A step is missing or can be skipped |
| AC34 | AC-C | Prototype results use four separate dimensions, with business validation apart, and are never Gate Q verdicts. The pointers in `SOFTWARE_FACTORY`, `ARCHITECT`, `ENGINEER`, `QA` and `QAM` say the same | Playbook §12; Rows SFP-02, ARCH-01, ENG-02, QA-03 | M; R: §12 and the pointers | A prototype disposition is used as one of the five verdicts |

### 2.9 Remaining approved lessons

| AC | Family | Requirement | Derived from | Evidence | Fails if |
|---|---|---|---|---|---|
| AC35 | AC-C | The other approved rows say what their intake IDs say and agree with the live text around them: `QAM` (QAM-01, -03 to -13, -20, -22, -24), `RRM` (RRM-01 to -03), `QA` (QA-01, -02, -04 to -06), `TESTING` (TEST-01), `ENGINEER` (ENG-01, -02), `ARCHITECT` (ARCH-02), `SOFTWARE_FACTORY` (SFP-01), and the remaining template rows. The provider facts in the four reference manuals and the design manual are dated field notes that tell the reader to verify them, not standing rules | MAP §A, §C; rulings K-07, K-16; MAP §K.3#7, #8 | M; R: each row in its section, with the paragraphs before and after it | A row contradicts its section, or a field note reads as a permanent rule |

### 2.10 Preservation

| AC | Family | Requirement | Derived from | Evidence | Fails if |
|---|---|---|---|---|---|
| AC36 | AC-P | Every passage in map §L survives word for word: credential lines, application Git lines, default routing, RUL-02, RUL-03 and RUL-10 passages, the five verdicts, the eight stop types. Where an approved row appends to such a line, the original text is intact before the addition | MAP §L#1 to #5, #7; §F | M | Any preserved word changed. The Director row in AC30(b) is the only possible exception |
| AC37 | AC-P | No section is renumbered, renamed, moved or removed. The heading list equals BASE plus the approved new headings | MAP §L#6 | M | Any other heading change |
| AC38 | AC-P | The locked standing requirements QAM-SR v1.0 are byte-identical | MAP §L#8 | M | Any change in `QAM_RISK_REQUIREMENTS.md` §1 |
| AC39 | AC-C | The 25 recorded searches give the recorded 368 hits at BASE. At the candidate every CHANGE hit shows the approved wording, every unchanged hit is still there and still true, and each new hit is inside approved text or an index line. The dependents of map §F read as consistent | STANDING AC-C; MAP §B, §F, §M | M; R: each §F location, and each hit the program prints | A hit has no disposition, or a dependent now contradicts a changed rule |
| AC40 | AC-S | `10x Lab/`, `_SKILLS/`, `_OTHERS/`, `lints/`, `.github/`, root `CLAUDE.md`, the workflow documents and drawings, and every untouched tier document are byte-identical to BASE. No tier document names a 10x Lab file | MAP §L#4, #9; rulings K-04, K-11 | M | Any of them changed, or is named |

### 2.11 Documentation integrity

| AC | Family | Requirement | Derived from | Evidence | Fails if |
|---|---|---|---|---|---|
| AC41 | AC-N | Set v0.4 has 28 files. The approved label appears wherever the old one did, 47 places in 25 files, and in the three new files. No text says the QA Lead accepted or reviewed the v0.4 additions | Ruling K-18; MAP §C template table | M; R: README, the `QAM` header, the MANIFEST Purpose cell, the CHANGELOG row | An old label remains, or Director approval is presented as QA Lead acceptance |
| AC42 | AC-H | Templates hold placeholders only: no result, approval, certificate, candidate SHA, credential, project name or person's name filled in, other than the set v0.3 history kept in the README | STANDING AC-H; Row NEW-TPL; ruling K-07 | M: names; R: the three new files | A template carries a real result or project detail |
| AC43 | AC-I | 35 live tier documents and 28 template files on disk | STANDING AC-I; MAP §G | M | A count differs |
| AC44 | AC-A, AC-I | Each of the 13 documents is bumped once to the approved version, with one new Version History row, the last approved text, in that table's own order. One landing date everywhere, and it is the day Phase 4 ran. No `<EXECUTION-DATE>` is left | MAP §C, §0 (landing date); STANDING AC-A | M; R: the date against the commit dates | A version, row, order or date differs |
| AC45 | AC-A | 13 document archives and 25 template archives are the same Git blobs as their BASE originals, and each suffix matches the archived version. MANIFEST and CHANGELOG are not archived | STANDING AC-A; MAP §G | M: `git rev-parse` blob identity. `git show` piped to `diff` is not evidence | Any blob differs |
| AC46 | AC-I | MANIFEST: rows equal headers for the 14 documents; the approved new row; the approved QAM Purpose cell; 35 in all three places; the dependency map recomputed; the appendix equal to a fresh scan and redated; header date bumped | STANDING AC-I; MAP §G | M | Any derived value is wrong |
| AC47 | AC-I | CHANGELOG: exactly 15 new rows (13 bumped, 1 new, 1 template set), together at the end of the ongoing table, with IDs. The template row says the QA Lead's review is pending. No older row edited | STANDING AC-I; MAP §G | M; R: the template row | A row is missing, extra, misplaced, or history was edited |
| AC48 | AC-R, AC-N | Every document and section named in added text exists, including all of map §H. Forbidden names are absent from tier documents. No persona name in added text. No image or asset added | STANDING AC-R, AC-N; MAP §H, §M | M | A reference does not resolve, or a forbidden name appears |
| AC49 | AC-H | The run folder at the candidate holds the frozen map package unchanged, this approved specification with only its approval line filled in, the QA Lead files, the intake snapshot and the handoff. A map amendment, if approved, is its own file plus one entry in map §O | STANDING AC-H; MAP §O | M | A frozen file or criterion was edited after approval |
| AC50 | AC-H | The ten intake snapshot files carry the exact received bytes and were never edited | STANDING AC-H; MAP §M | M | Any hash differs |
| AC51 | AC-S | The six historical root session files are removed in one commit that contains only those deletions and cites K-19 | Ruling K-19; MAP §E, §N | M | The commit holds anything else, or the deletions are spread out |
| AC52 | AC-H | Commits follow map §N: shape, order, one per document with its archive, MANIFEST row and CHANGELOG row, plain hyphens, no Co-Authored-By. The branch first reached the remote after the Gate 4 record. No pull request, merge or push to `main` by an agent | STANDING AC-H; MAP §N; ruling K-14 | M; R: Gate 4 record time against the first push; `origin/main` still equals BASE | A commit breaks the plan, or publication came before Gate 4 |
| AC53 | AC-L | All four lints pass at the candidate with zero findings and "37 live docs" | STANDING AC-L; MAP §0, §M | M: `python -B lints/run_all.py` with exit code | Any finding |
| AC54 | AC-H | The working tree is clean, `_INBOX/` holds only `.gitkeep` in the branch, no temporary file is committed, and the scan script and output for the MANIFEST appendix are in the run folder | STANDING AC-H; MAP §G, §N | M; R: listing of the run folder | Debris is committed, or cargo was published |
| AC55 | AC-I | Drift items are as ruled: -03 repaired by DEP-02, -05 cleared by TPL-R1, -02 and -04 unchanged. The handoff lists the seven parked items with their owners | MAP §G drift table, §J; STANDING AC-I | R: `QAM_PLAYBOOK.md` line 51 of BASE unchanged; the handoff list | A parked item was silently fixed, dropped or described as done |

## 3. Map to criteria

| Map part or handoff area | Criteria |
|---|---|
| §A ledger | AC1, AC2, AC3 |
| §B, §F, §M searches and dependents | AC39 |
| §C#1, §D new playbook | AC5, AC31 to AC34 |
| §C#2 Stripe · #6 Database · #7 State · #8 UI/UX · #9 Auth | AC5, AC7, AC35 |
| §C#3 Deployment | AC5, AC8, AC9, AC17, AC18 |
| §C#4 RRM | AC5, AC16, AC29, AC35 |
| §C#5 QAM | AC5, AC11 to AC17, AC19 to AC26, AC35, AC41 |
| §C#10 QA · #14 Testing | AC5, AC23, AC25, AC29, AC30, AC34, AC35 |
| §C#11 Architect · #12 Engineer · #13 Software Factory | AC5, AC10, AC25, AC29, AC34, AC35 |
| Template set v0.4 | AC5, AC12, AC13, AC19, AC21, AC22, AC27, AC28, AC30, AC41, AC42, AC43, AC45 |
| §E removals | AC4, AC51 |
| §G indexes, archives, drift | AC43 to AC47, AC55 |
| §H references | AC48 |
| §J parked items | AC3, AC55 |
| §L preservation | AC9, AC14, AC19, AC36, AC37, AC38, AC40 |
| §N, §O commits and approvals | AC6, AC49 to AC54 |
| Gate 4 self-checks by the Engineer | Informational. They never replace AC45, AC46, AC47 or AC53 |

Handoff priority areas: **A** Git AC8 to AC10 · **B** Executor authority AC11 to AC14 · **C** post-certification AC15, AC16 · **D** deployment AC17, AC18 · **E** credentials and cleanup AC19 to AC21 · **F** walkthrough AC22, AC23 · **G** regression AC24 to AC30 · **H** prototyping AC31 to AC34 · **I** consistency AC12, AC13, AC16, AC29, AC35, AC39 · **J** integrity AC41 to AC55 · **K** scope AC4 to AC7, AC36 to AC40 · traceability of every intake ID AC1 to AC3.

## 4. Regression and preservation expectations

- Lint baseline at BASE is zero findings. It must be zero at the candidate.
- Every document not on the touch list is byte-identical to BASE.
- Every retest cycle repeats the failed criteria plus AC4, AC5, AC6, AC51 to AC54, and AC45 if a repair touched an archive. In practice the whole of `gate_q_check.py` and the lints run again, because they take seconds.
- A PASS recorded at one SHA does not carry to another. If the branch tip moves, mechanical checks rerun, and a read is repeated for every file that changed.
- Three FAIL cycles on the same criterion stop the loop: BLOCKED, to the Director.

## 5. Manual verification

These need a person's judgment. Each result cites path and line. The program's PASS on the wording never replaces them.

| Read | Question to answer | Criteria |
|---|---|---|
| `QAM_PLAYBOOK.md`, sections 3, 8 to 12, 14 and 18, whole | Does any older sentence contradict an added one? | AC11 to AC17, AC19 to AC26, AC35 |
| `DEPLOYMENT_PLAYBOOK.md`, sections 3, 5, 5.5, 7 and 8 | Is authority granted anywhere it was not ruled? | AC8, AC9, AC17, AC18 |
| `RRM_PLAYBOOK.md`, sections 7, 9 and 10 | Same post-certification and repair rules as QAM? | AC14, AC16, AC29 |
| `PROTOTYPING_PLAYBOOK.md`, whole | One answer to each of the six reconciled points? | AC31 to AC34 |
| Template set: entry, approval, state, test plan, execution report, certificate, three regression files | Could a new team run a module from these files without hitting a missing permission or a contradicting instruction? | AC12, AC22, AC26 to AC30, AC42 |
| Added rows in the other ten documents, with the paragraph before and after | Does the row fit its section? | AC10, AC23, AC29, AC34, AC35 |
| Map §F locations | Still consistent? | AC39 |
| `RRM_PLAYBOOK.md` BASE line 87; `STRIPE_SUBSCRIPTIONS_PLAYBOOK.md` "Provider Events and Deadlines" | Unchanged rule still there? Short version landed? | AC3, AC7 |
| Template README and label, `QAM` header, MANIFEST Purpose cell, CHANGELOG template row | Does any of them claim a QA Lead review that has not happened? | AC41, AC47 |
| Commit dates; listing of the run folder | Landing date true? Nothing there that should not be? | AC44, AC54 |
| Handoff: dispositions, parked items, approvals, times | Same facts as the map and Git? | AC1, AC52, AC55 |

## 6. Certification blockers and known limits

**Any of these blocks a passing verdict:** a failed or unrun criterion; a missing precondition; a contradiction inside the approved scope, even where every approved word landed exactly; evidence taken from a different SHA; an unapproved edit to the map, this specification or the snapshot; publication before Gate 4; a Critical or High finding still open.

**Known limits, not graded as failures:**

- AC30 is the only criterion whose exact words are not yet approved. Its outcome is fixed here; its wording comes from AMENDED-v1.
- `QAM_CERTIFICATION.md` has no field of its own for the walkthrough disposition. The record is in `QAM_EXECUTION_REPORT.md`. Follow-up for the next template review.
- The map's §F still describes `QAM_TEST_PLAN.md` line 47 as unedited and D-16's location rule as deferred. The rows and later rulings govern: TPL-13 lands and the relocation was rejected.
- Parked XB items are listed in map §J.

## 7. Approvals

- QA Lead (Friday): derivation complete, every criterion sourced, 2026-12-24.
- **Gate 3 approval (Director):** APPROVED. "Gate 3 APPROVED. The four corrections in GATE3_CORRECTION_REQUEST.md are to be drafted as AMENDED-v1." 2026-12-24 18:10 Asia/Dhaka

Only the line above is filled in at approval, on that one line, with the Director's words, date and time. Any other change to this file is a material change and returns to Gate 3. An AMENDED-v1 limited to AC30 (a) to (d) needs the Director's approval of its wording and does not reopen Gate 3.
