# DRAFT touch-list rows — QAM template set

> **Status:** DRAFT wording for the UPDATE MAP of `SYNC_2026-12-24_cyber-pharma-field-learnings` (map §C, template rows). Nothing here is adopted. No canonical file was edited. Every word is for the Engineer to check and the Operator to approve or strike.
> **BASE:** `bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a`. All 25 files under `03_BUILD_METHODOLOGY/_templates/QAM/` are unmodified in the working tree (`git status --short 03_BUILD_METHODOLOGY` returns nothing).
> **Line numbers** are line numbers of the file at BASE. Rows in one file are independent of each other; apply them bottom-up, or by anchor text.
> **Line endings:** the working-tree copies of all 25 files have CRLF line endings (`core.autocrlf=true`); the committed blobs are LF. Hash checks must hash the blobs, not the working-tree bytes.
> **Reading a row:** the text between `<<<BEGIN` and `END>>>` lands exactly as written. Blocks are fenced (`~~~text`) only so that pipes and backticks show as raw text; the fence is not part of the proposed text.
> **Marking:** INTAKE-VERBATIM = the entry's own words from the `rule` field of `INTAKE_ENTRIES.json`. ENGINEER-PROPOSED = heading, lead-in, placeholder, table shape, merge, shortening or translation, with the reason.
> **Coordination:** read against `UPDATE_MAP_WORDING/C_QAM_PLAYBOOK.md` (read-only). That draft proposes `QAM_PLAYBOOK` 1.0 → 1.1 and carries the full rules. Rows here cite its row numbers (never its line numbers: that draft was still being edited while this one was written) where a template line depends on one.

**Result in one view.** Nine of the ten candidate files get rows (19 rows: TPL-01a–c, 02a–b, 03a–d, 04a–b, 05a–c, 06, 07a, 08, 09a–b). One candidate, `AC_EVIDENCE_MATRIX.md`, gets no change. Three rows are offered outside the assigned list and are marked so (TPL-07b, TPL-10a, TPL-10b). Five conditional replacement spans follow decision K-13 (D-16) and are listed in §1.2, not as landing rows; a sixth conflict site (SR-5) is locked to the QA Lead and has no draft. Section 0 holds the versioning findings and the README rows (TPL-R1 … TPL-R5).

---

## 0. Versioning mechanics (findings 1 and 3, with quoted lines and proposed README changes)

### 0.1 What the set says about itself today (quoted at BASE)

| Path:line | Text (exact) | What it establishes |
|---|---|---|
| `_templates/QAM/README.md:3` | "> **TEMPLATE SET v0.3 — QA LEAD ACCEPTED WITH EXACT AMENDMENTS (Fable, 2026-10-14); AMENDMENTS ARCHITECT-VERIFIED; INSTALLATION REQUIRES THE APPROVED DOCSET SYNC.**" | Current set version: **v0.3**. Acceptance statement. |
| `_templates/QAM/README.md:4` | "> Template set **v0.3**. Governing playbook: **QAM_PLAYBOOK v1.0**. QA behavior was accepted by Fable on 2026-10-14 with three exact amendments; Jarvis verified their application. Source set v0.3-draft is preserved byte-for-byte in this run’s intake snapshot. This installed set uses the approved status/provenance translations enumerated in this run’s `PHASE_2_TEMPLATE_TRANSLATIONS.json`; installation evidence is recorded in the run’s `TEMPLATE_INSTALL_VERIFICATION.md`; it is newly authored from the approved playbook, not the pilot’s missing original templates. Source playbook SHA-256: `97e111e2a495f9a3fe65f50213e6f2ba68c8e5e963f3d23493b1ee99ad35c897`." | Set version, governing playbook version, acceptance, provenance. "this run" means the October run. |
| `_templates/QAM/README.md:5` | "> **Canonical home (Architect decision AD-01 under the Director's C.1 delegation, 2026-10-14): `03_BUILD_METHODOLOGY/_templates/QAM/`** — stable filenames; set version and governing playbook version recorded here; superseded sets archived under `_ARCHIVE/QAM_TEMPLATES_v<version>/`; changes tracked through the QAM_PLAYBOOK MANIFEST row and CHANGELOG; explicit template verification in the sync acceptance scope. **Installation provenance:** see the sync run’s template-install plan and retained acceptance records; source acceptance alone is not installation verification." | The only rule in the set about what happens when the set changes. |
| `_templates/QAM/README.md:7` | "Acceptance and provenance: [QA Lead decision](…/QA_LEAD_DECISION_2026-10-14.md), [Architect verification](…/ARCHITECT_VERIFICATION_2026-10-14.md), [installation translations](…/PHASE_2_TEMPLATE_TRANSLATIONS.json)." (link targets shortened here) | Three links into the October run. |
| `_templates/QAM/README.md:112` | "*TEMPLATE SET v0.3 — QA LEAD ACCEPTED WITH EXACT AMENDMENTS (Fable, 2026-10-14); AMENDMENTS ARCHITECT-VERIFIED; INSTALLATION REQUIRES THE APPROVED DOCSET SYNC. Installed reusable template; instantiate and resolve module-specific fields before launch.*" | Footer copy of the label. |
| `QAM_PLAYBOOK.md:8` | "> **Template set:** `03_BUILD_METHODOLOGY/_templates/QAM/` — accepted by the QA Lead (ACCEPT WITH EXACT AMENDMENTS, 2026-10-14) with standing requirements QAM-SR v1.0; set version recorded in its `README.md`." | The playbook repeats the acceptance statement and points to the README for the version. |
| `_templates/QAM/QAM_RISK_REQUIREMENTS.md:18` | "> The rows below are the adopted QAM-SR v1.0 text. Changes to them require a new QA Lead adoption record with a new version; a module never edits this section (`QAM_ENTRY.md` §3)." | §1 of that file (SR-1 … SR-11) is locked to the QA Lead. |
| `_templates/QAM/QAM_STATE.md:42` | "… QAM instantiated from template set `<<SET_VERSION>>` (governing QAM_PLAYBOOK `<<VERSION>>`) \|" | Each module records the set version it was copied from, so the version number has a consumer. |
| `MANIFEST.md:47` | "\| QAM_PLAYBOOK \| 1.0 \| 2026-10-18 \| Active \| Mandatory module QAM and accepted _templates/QAM set \| …" | The MANIFEST row that README:5 says carries template changes. |

The label string is the same in every file. Counted at BASE: **47 occurrences in 25 files** (two each in 22 files — header line 3 and the last line; one each in `CLAUDE.md:3`, `AGENTS.md:3` and `HANDOFFS/FILE_INDEX.template.json:2`).

24 files also carry a per-file stamp on the same header line, of the form "Template `QAM/<file>` v0.3-draft (2026-10-14), from `QAM_PLAYBOOK_v1_0.md` §…". `README.md` has no per-file stamp.

### 0.2 Answers to the questions asked

1. **Current set version:** v0.3 (`README.md:3`, `:4`). Governing playbook recorded: QAM_PLAYBOOK v1.0 (`README.md:4`).
2. **Per-file hashes in the README:** none. The only hash in the README is the SHA-256 of the October intake playbook source (`README.md:4`). A template change does not falsify it.
3. **Where the per-file hashes are:** in the October run's records, chiefly `_AUDIT/SYNC_2026-10-15_doctrine-part2/CLOSEOUT_EXECUTION/TEMPLATE_BEFORE_AFTER.json` (25 rows). Checked for this draft: the SHA-256 of all 25 blobs at BASE (`git cat-file blob bdeaecf…:<path>`) equals that file's `after_installed_sha256`, 25 of 25. The set has not changed since the October closeout. Those records are dated evidence. They stay true of their date and must not be edited. A changed template will no longer match them, so this run needs its own before/after hash table.
4. **Provenance statement a change would falsify:** `README.md:4`, "This installed set uses the approved status/provenance translations enumerated in this run’s `PHASE_2_TEMPLATE_TRANSLATIONS.json`". After any row below lands, the installed set is the October set plus this run's additions.
5. **Acceptance statement a change would touch:** the label (47 occurrences), `README.md:4` ("QA behavior was accepted … with three exact amendments") and `QAM_PLAYBOOK.md:8`.
6. **Would changing a template without a new QA Lead acceptance contradict that statement?** Stated plainly: **yes, for any changed file that keeps the label.** The label says the QA Lead accepted the set. The recorded acceptance covers set v0.2-draft plus exactly three amendments and nothing else:
   - `…/INTAKE_ADDENDUM_001_v0_3/QA_LEAD_DECISION_2026-10-14.md:25-26` — "DECISION: ACCEPT WITH EXACT AMENDMENTS — the Engineer seat applies ONLY these three edits".
   - `…/ARCHITECT_VERIFICATION_2026-10-14.md:24` — "No further QA Lead review is required for these exact edits."
   - `_AUDIT/SYNC_2026-10-15_doctrine-part2/TEMPLATE_INSTALL_CHECKS.md:16` — "These are proposed installation verifications, not a fresh acceptance review".
   - `QAM_PLAYBOOK.md:6` — "**Owner:** QA Lead authors and maintains this playbook (Director ruling RUL-01, 2026-10-14)".

   A changed file under the unchanged label would claim an acceptance of text the QA Lead has not seen. Two honest ways out exist: the QA Lead accepts the additions, or the label is reworded to say which part was accepted and who approved the rest. **This is a question for the Operator (Q-1). It is not resolved here.**
7. **What the README says must change when a template changes:** only `README.md:5`. It names four duties: record the set version and governing playbook version in the README; archive a superseded set under `_ARCHIVE/QAM_TEMPLATES_v<version>/`; track the change through the QAM_PLAYBOOK MANIFEST row and the CHANGELOG; put explicit template verification in the sync's acceptance scope. It does **not** say whether an additive edit makes the old set "superseded", how the version number steps, or whether QA Lead re-acceptance is needed. Those three gaps are Q-1 and Q-2.
8. **Governing playbook version goes stale even with no template row.** `C_QAM_PLAYBOOK.md` proposes QAM_PLAYBOOK 1.0 → 1.1. `README.md:4` says "Governing playbook: **QAM_PLAYBOOK v1.0**". If the playbook bumps, that sentence needs a decision whether or not any template changes (Q-3).
9. **Lint scope (finding 3):** templates are not linted. `lints/lint_common.py:3-5` — "LIVE SCOPE: the five tier folders (01_* .. 05_*) *.md + MANIFEST.md + CHANGELOG.md." `lints/lint_common.py:42` uses `p.glob("*.md")`, which does not recurse into `_templates/`. The October install plan says the same: "current lints do not recurse here" (`TEMPLATE_INSTALL_CHECKS.md:14`). No lint will catch an error in a template; the run's acceptance scope must check the set by hand (README:5).
10. **Header lines (finding 3):** template files do not have the tier-document header (Version · Date · Status). Each has one blockquote line (line 3; line 2 `_label` in the JSON) holding the set label, and in 24 files the per-file stamp "v0.3-draft (2026-10-14)". No lint requires a bump. A changed file that keeps "v0.3-draft (2026-10-14)" and "TEMPLATE SET v0.3" would misdescribe itself, so rows TPL-R4 and TPL-R5 propose the bump.
11. **Pre-existing oddity, not caused by this run:** the installed label still ends "INSTALLATION REQUIRES THE APPROVED DOCSET SYNC", although the set has been installed since October. The October closeout changed one README provenance span only.

### 0.3 October installation checks that these rows respect

`TEMPLATE_INSTALL_CHECKS.md:10-11` requires that "AM-1 exact cleanup column, AM-2 exact STOP cell, AM-3 command/cwd/exit/unfiltered output, and all eleven adopted SR rows remain unchanged" and that the state vocabulary and routing bodies stay intact. No row below touches:

- `QAM_CLEANUP_REPORT.md:18-22` (AM-1, the "Done at Q4 exit (if Q4 ran)" column);
- `QAM_PACKAGING.md:28` (AM-2);
- `QAM_RISK_REQUIREMENTS.md:5-32` (adoption record and SR-1 … SR-11, including AM-3 in SR-3);
- the routing text of `CLAUDE.md` and `AGENTS.md`;
- `QAM_STATE.md:7` (state vocabulary) and `QAM_ENTRY.md:58-80` (dispatch table);
- the file set (still 25 files; no new file, none removed).

### 0.4 Proposed README and label rows (all ENGINEER-PROPOSED; all depend on Q-1 and Q-2)

The version number **v0.4** is a proposal. `<EXECUTION-DATE>` is the token `C_QAM_PLAYBOOK.md` uses. New text carries no persona names (drafting rule 3); the live lines it replaces do carry them ("Fable" 47 times in the label, also `README.md:4`, `QAM_RISK_REQUIREMENTS.md:5`, `:12`; "Jarvis" at `README.md:4`). If the Operator wants the historical clause kept word for word, "(Fable, 2026-10-14)" stays in the label.

#### Row TPL-R1 — README: set version and governing playbook version

- File: `03_BUILD_METHODOLOGY/_templates/QAM/README.md`
- Contributing IDs: none (mechanics; follows `README.md:5`)
- Placement: `README.md:4` — blockquote under the title (heading at line 1, "# QAM — reusable QA Module template set")
- Anchor (exact text at BASE, quoted): "Template set **v0.3**. Governing playbook: **QAM_PLAYBOOK v1.0**. QA behavior was accepted"
- Operation: REPLACE (this span only, 1 occurrence; the rest of line 4 is unchanged)
- Proposed text (exact):

~~~text
<<<BEGIN
Template set **v0.4**. Governing playbook: **QAM_PLAYBOOK v1.1**. The rest of this paragraph is the record of set v0.3 and of the run that installed it (`SYNC_2026-10-15_doctrine-part2`). QA behavior of set v0.3 was accepted
END>>>
~~~

- Span marking: ENGINEER-PROPOSED (whole span; keeps the October sentences true by saying they describe v0.3).
- Translations flagged (K-07): none. The live persona names later in line 4 are not touched.
- Minimal-form note: one span. "v1.1" follows `C_QAM_PLAYBOOK.md`; if the playbook version differs, this follows it. If no template row is approved, only the playbook-version half of this row is still needed (Q-3).

#### Row TPL-R2 — README: one line recording set v0.4

- File: `03_BUILD_METHODOLOGY/_templates/QAM/README.md`
- Contributing IDs: regenerated from the approved rows at execution
- Placement: `README.md:5` — end of the blockquote (heading at line 1)
- Anchor (exact text at BASE, quoted): "source acceptance alone is not installation verification."
- Operation: INSERT-AFTER (one new blockquote line, directly below line 5)
- Proposed text (exact):

~~~text
<<<BEGIN
> **Set v0.4 (<EXECUTION-DATE>).** DocSet Sync `SYNC_2026-12-24_cyber-pharma-field-learnings` added or amended fields and checklist lines in thirteen files — `QAM_ENTRY.md`, `QAM_STATE.md`, `QAM_PREFLIGHT.md`, `QAM_RISK_REQUIREMENTS.md` (§2 only), `QAM_TEST_PLAN.md`, `QAM_APPROVAL.md`, `FINDINGS.md`, `QAM_CERTIFICATION.md`, `QAM_CLEANUP_REPORT.md`, `QAM_MANIFEST.md`, `QAM_EXECUTION_REPORT.md`, `QAM_PACKAGING.md` and `HANDOFFS/ENGINEERING_HANDOFF.md` — and added three new files under `REGRESSION/`. The set now has 28 files. Not changed: the standing requirements QAM-SR v1.0 (`QAM_RISK_REQUIREMENTS.md` §1). The additions were approved by the Director at Gate 2 of that sync. They have not been reviewed by the QA Lead; this line is updated when that review happens. Set v0.3 is archived at `_ARCHIVE/QAM_TEMPLATES_v0_3/`.
END>>>
~~~

- Span marking: ENGINEER-PROPOSED (whole line). FINAL text (rulings K-18, SA-2; Gate 2 conditional approval).

#### Row TPL-R3 — README: link to this run's change record

- File: `03_BUILD_METHODOLOGY/_templates/QAM/README.md`
- Contributing IDs: none (mechanics)
- Placement: `README.md:7` (heading at line 1)
- Anchor (exact text at BASE, quoted): "[installation translations](../../../_AUDIT/SYNC_2026-10-15_doctrine-part2/PHASE_2_TEMPLATE_TRANSLATIONS.json)."
- Operation: REPLACE (the final full stop only), appending one link
- Proposed text (exact):

~~~text
<<<BEGIN
[installation translations](../../../_AUDIT/SYNC_2026-10-15_doctrine-part2/PHASE_2_TEMPLATE_TRANSLATIONS.json), [set v0.4 change record](../../../_AUDIT/SYNC_2026-12-24_cyber-pharma-field-learnings/<TEMPLATE-CHANGE-RECORD>).
END>>>
~~~

- Span marking: ENGINEER-PROPOSED. `<TEMPLATE-CHANGE-RECORD>` is a file this run has not yet created (the before/after hash table). The link must not land until the file exists and is committed (Hub law: no dangling reference).
- Translations flagged (K-07): none.
- Minimal-form note: optional. Strike it if the run's record is cited only from the CHANGELOG.

#### Row TPL-R4 — the set label (47 occurrences in 25 files)

- File: all 25 files under `03_BUILD_METHODOLOGY/_templates/QAM/`
- Contributing IDs: none (mechanics)
- Placement: header line 3 and last line of 22 files; `CLAUDE.md:3`; `AGENTS.md:3`; `HANDOFFS/FILE_INDEX.template.json:2`
- Anchor (exact text at BASE, quoted): "TEMPLATE SET v0.3 — QA LEAD ACCEPTED WITH EXACT AMENDMENTS (Fable, 2026-10-14); AMENDMENTS ARCHITECT-VERIFIED; INSTALLATION REQUIRES THE APPROVED DOCSET SYNC."
- Operation: REPLACE (same span everywhere; expected count 47). Precedent: the October installation relabelled all 25 files the same way (`PHASE_2_TEMPLATE_TRANSLATIONS.json`, one span, "occurrences" 1 or 2 per file).
- Proposed text (exact, FINAL; Variants A and C considered earlier are withdrawn, ruling K-18):

~~~text
<<<BEGIN
TEMPLATE SET v0.4 — SET v0.3 ACCEPTED BY THE QA LEAD WITH EXACT AMENDMENTS (2026-10-14), AMENDMENTS ARCHITECT-VERIFIED; v0.4 ADDITIONS APPROVED BY THE DIRECTOR AT GATE 2 OF DOCSET SYNC SYNC_2026-12-24, NOT REVIEWED BY THE QA LEAD; INSTALLED BY DOCSET SYNC.
END>>>
~~~

- Span marking: ENGINEER-PROPOSED; confirmed as Additional G in the Gate 2 conditional approval.

#### Row TPL-R5 — per-file note on the thirteen changed files

- File: the thirteen files listed below (the README has Row TPL-R2 instead)
- Contributing IDs: none (mechanics)
- Placement: line 3 of each file, end of line (the header blockquote; heading at line 1)
- Anchor: end of line 3 in each file
- Operation: INSERT-AFTER (appended to the end of line 3, after one space)
- Proposed text (exact, FINAL), one per file:

~~~text
QAM_ENTRY.md:
<<<BEGIN
Set v0.4 (<EXECUTION-DATE>) records the Q4 dispatch as the QA Lead's in the state table (§5).
END>>>
QAM_STATE.md:
<<<BEGIN
Set v0.4 (<EXECUTION-DATE>) records the Q4 dispatch as the QA Lead's in the state log.
END>>>
QAM_PREFLIGHT.md:
<<<BEGIN
Set v0.4 (<EXECUTION-DATE>) adds Section 0 (basics first) and the QA runtime owner line.
END>>>
QAM_RISK_REQUIREMENTS.md:
<<<BEGIN
Set v0.4 (<EXECUTION-DATE>) adds two prompts at the end of §2 (one-time effects; effect accounting). §1 is unchanged.
END>>>
QAM_TEST_PLAN.md:
<<<BEGIN
Set v0.4 (<EXECUTION-DATE>) adds three plan-level prompts under §2, a regression pointer in §3, §9 (effects envelope) and §10 (Director walkthrough), and replaces the stop-conditions line in §5.
END>>>
QAM_APPROVAL.md:
<<<BEGIN
Set v0.4 (<EXECUTION-DATE>) adds the series-name line in §1 and the retest-budget line in §4, and records the Q4 dispatch as the QA Lead's.
END>>>
FINDINGS.md:
<<<BEGIN
Set v0.4 (<EXECUTION-DATE>) adds the finding ID form and the "Found by (layer)" column in §1, and records the Q4 dispatch as the QA Lead's.
END>>>
QAM_CERTIFICATION.md:
<<<BEGIN
Set v0.4 (<EXECUTION-DATE>) adds the known-risk table, the limitation and backlog lines and the final regression disposition in §2.
END>>>
QAM_CLEANUP_REPORT.md:
<<<BEGIN
Set v0.4 (<EXECUTION-DATE>) adds the provider-objects row and the review-ZIP archive row in §3.
END>>>
QAM_MANIFEST.md:
<<<BEGIN
Set v0.4 (<EXECUTION-DATE>) adds the build-proof rows in §3.
END>>>
QAM_EXECUTION_REPORT.md:
<<<BEGIN
Set v0.4 (<EXECUTION-DATE>) adds the Director walkthrough record in §5 and three metric rows in §8, and records the Q4 dispatch as the QA Lead's.
END>>>
QAM_PACKAGING.md:
<<<BEGIN
Set v0.4 (<EXECUTION-DATE>) adds the regression files to the inclusion list in §3.
END>>>
HANDOFFS/ENGINEERING_HANDOFF.md:
<<<BEGIN
Set v0.4 (<EXECUTION-DATE>) adds the production-build walk table in §1, the existing-suites table in §2 and the event-delivery line in §4.
END>>>
~~~

- Span marking: ENGINEER-PROPOSED (all). Each clause names what the approved rows change in that file.

**Three further places that need a matching row, outside this file's scope:**

- `QAM_PLAYBOOK.md:8` — no row for it exists in `C_QAM_PLAYBOOK.md`. Suggested replacement of the clause after the dash: "set v0.3 accepted by the QA Lead (ACCEPT WITH EXACT AMENDMENTS, 2026-10-14) with standing requirements QAM-SR v1.0; later set versions and their acceptance are recorded in its `README.md`." (ENGINEER-PROPOSED.)
- `MANIFEST.md:47` (Purpose: "Mandatory module QAM and accepted _templates/QAM set") and a CHANGELOG line — required by `README.md:5`.
- `03_BUILD_METHODOLOGY/FFM_PLAYBOOK.md:1818` — "prepared from the accepted template set". True of v0.3; under Variant B it would overstate v0.4.

---

## 1. Conflicts found (finding 2)

### 1.1 Direct conflicts between live template text and an incoming entry

| # | Template text (path:line, exact) | Incoming entry | Nature |
|---|---|---|---|
| C-1 | `QAM_PREFLIGHT.md:49` — "\| PF-4.6 \| Credential file declared, **ignored and untracked**, schema valid, no values echoed \| `git check-ignore -v <<QA_CREDENTIAL_FILE>>`; `git ls-files --error-unmatch <<QA_CREDENTIAL_FILE>>` (expect failure); key-name schema check \| ignored; untracked; keys `<<KEY_NAMES>>` present \| …" | D-16 (IN-2026-12-24-022): "Private files never live in a repository, even ignored: QA credential files, inbox maps, login sheets." | CONFLICT. The row proves the file is inside the repository and ignored. Depends on decision K-13 (`C_QAM_PLAYBOOK.md` Row QAM-18). |
| C-2 | `QAM_RISK_REQUIREMENTS.md:26` — "\| SR-5 \| Credentials: declared ignored file only; no `NEXT_PUBLIC_*` reuse for QA passwords; file proved ignored AND untracked; schema validated without emitting values; …" | D-16 | CONFLICT, **inside the locked QAM-SR v1.0 text**. `QAM_RISK_REQUIREMENTS.md:18` says changes "require a new QA Lead adoption record with a new version". This run cannot change SR-5 on its own authority. If K-13 is approved and SR-5 stays, the standing requirement contradicts the playbook (Q-5). |
| C-3 | `QAM_ENTRY.md:52` — "\| Credential file (ignored, untracked; Director creates; values never recorded) \| `<<QA_CREDENTIAL_FILE>>` with keys `<<KEY NAMES ONLY>>` \|" | D-16 | CONFLICT (same). |
| C-4 | `QAM_ENTRY.md:37` — "credentials file `<<QA_CREDENTIAL_FILE, normally .env.qa.local>>`" | D-16 | CONFLICT by implication: `.env.qa.local` is the in-repository name the live playbook line gives. |
| C-5 | `README.md:57` — "credential file name (declared ignored QA credential file, normally `.env.qa.local`, created by the Director)" | D-16 | CONFLICT (same). |
| C-6 | `AUTOMATION/README.md:7` — "Helpers read credentials only from the declared ignored QA credential file (`<<QA_CREDENTIAL_FILE>>`) into process memory" | D-16 | CONFLICT in one word ("ignored"). |
| C-7 | `FINDINGS.md:9` — "\| F-01 \| \| \| …" and `FINDINGS.md:19` — "\| F-01 \| NOT RECORDED \| …" | D-14 (IN-2026-12-24-020): "findings: `F-<shot>-nnn`" | CONFLICT of form in the sample ID. Row TPL-05a replaces the two sample cells. |
| C-8 | `QAM_PACKAGING.md:11` — "`QAM/HANDOFFS/<<MODULE_ID>>_<PHASE>_REVIEW_<ATTEMPT>.zip` … The module copy is canonical." and `HANDOFFS/README.md:5` — "This lane holds: the Engineer's `ENGINEERING_HANDOFF.md`; every review ZIP" | D-16 item 5: "Move review ZIPs to a private archive outside the repository, keeping receipts in the repository." | MODIFIED after cleanup. During the engagement the live text stands; at cleanup D-16 moves the ZIPs out. `QAM_CLEANUP_REPORT.md` §3 has no row for it (offered as TPL-07b). Same point as `C_QAM_PLAYBOOK.md` Row QAM-21. |

**Runtime-ownership line (ruling K-03):** no live template line gives the QA runtime to another seat. `QAM_PREFLIGHT.md:35` ("QA-controlled, never the Engineer's install"), `QAM_TEST_PLAN.md:35` ("Fresh-build evidence comes from a QA-controlled build when a claim depends on compilation") and `QAM_CLEANUP_REPORT.md:21` ("Owned QA servers / processes stopped") all agree with K-03. No conflict; the set simply has no line that states ownership (Row TPL-01c adds one).

### 1.2 WITHDRAWN (Director ruling K-13 rejected the relocation) — conditional replacement text for C-1, C-3, C-4, C-5, C-6; kept as a record, does not land

`C_QAM_PLAYBOOK.md` Row QAM-18 says of K-13: "The same wording appears in the `QAM_PREFLIGHT.md` template and must move with it (template rows)." The spans below use that row's own words ("in a private folder outside every repository"; "Prove the file sits outside every repository"). All are ENGINEER-PROPOSED REPLACE operations on accepted text and belong in map §K. None is drafted for C-2.

~~~text
C-1  QAM_PREFLIGHT.md:49 — REPLACE the whole row
OLD: | PF-4.6 | Credential file declared, **ignored and untracked**, schema valid, no values echoed | `git check-ignore -v <<QA_CREDENTIAL_FILE>>`; `git ls-files --error-unmatch <<QA_CREDENTIAL_FILE>>` (expect failure); key-name schema check | ignored; untracked; keys `<<KEY_NAMES>>` present | read-only; no values printed | NOT RUN | |
<<<BEGIN
| PF-4.6 | Credential file declared, **outside every repository**, schema valid, no values echoed | `<<command that proves the resolved path of the QA credential file is outside every repository>>`; key-name schema check | outside every repository; keys `<<KEY_NAMES>>` present | read-only; no values printed | NOT RUN | |
END>>>

C-3  QAM_ENTRY.md:52 — REPLACE span "(ignored, untracked; Director creates; values never recorded)"
<<<BEGIN
(in a private folder outside every repository; Director creates; values never recorded)
END>>>

C-4  QAM_ENTRY.md:37 — REPLACE span "`<<QA_CREDENTIAL_FILE, normally .env.qa.local>>`"
<<<BEGIN
`<<QA_CREDENTIAL_FILE, in a private folder outside every repository>>`
END>>>

C-5  README.md:57 — REPLACE span "(declared ignored QA credential file, normally `.env.qa.local`, created by the Director)"
<<<BEGIN
(declared QA credential file, in a private folder outside every repository, created by the Director)
END>>>

C-6  AUTOMATION/README.md:7 — REPLACE span "the declared ignored QA credential file"
<<<BEGIN
the declared QA credential file
END>>>
~~~

Three of these files (`QAM_ENTRY.md`, `README.md`, `AUTOMATION/README.md`) are not among the ten files named at Gate 1 (Q-4).

### 1.3 Tensions (not direct contradictions; each needs a look)

| # | Template text (path:line, exact) | Incoming entry | Note |
|---|---|---|---|
| T-1 | `QAM_PREFLIGHT.md:7` — "Execute the complete permitted assessment in one run; aggregate independent blockers instead of returning after each one; stop immediately before a forbidden or unsafe action." | D-03 (IN-…-009): "If an item the Director owns fails, the Executor stops at once and sends one short message". D-12 (IN-…-018): "The Director gets one batched list for what only he can do." | The basics block reports at once; the rest of preflight batches. Row TPL-01a puts the "stops at once" sentence inside Section 0 only, so line 7 still governs Sections 1–6. The Engineer should confirm this reading (Q-6). |
| T-2 | `QAM_TEST_PLAN.md:47` — "Module-specific triggers: `<<…>>`. An isolated product FAIL is recorded and unaffected checks continue unless a trigger here says otherwise." | D-02 (IN-…-008): "Only the eight QAM §11 stop types … stop work". D-01 (IN-…-007): "The QA Lead may not add stop types". | The template invites module-specific stop triggers. `C_QAM_PLAYBOOK.md` marks the matching playbook sentence (`QAM_PLAYBOOK.md:161`) "NARROWED" (Row QAM-15). No template row is drafted; if QAM-15 lands, line 47 needs a decision. |
| T-3 | `QAM_ENTRY.md:48` — "`<<TARGET: local served build · main-dev · scratch · replica — module-specific approval, never by habit>>`" | QDB-06 (IN-…-046): "all against the scratch database". Ruling K-03: "QA Executor owns isolated QA runtime." | The ruling does not say whether "isolated" excludes a shared target such as main-dev. `C_QAM_PLAYBOOK.md` Row QAM-07 translates to "the QA target approved for the module". Row TPL-01c follows that. No template change. |
| T-4 | `QAM_APPROVAL.md:37` — "\| Credential file created (`<<QA_CREDENTIAL_FILE>>`; keys by name only) \|" (a Director release field); `QAM_MANIFEST.md:63` — "the Director creates `<<QA_CREDENTIAL_FILE>>`" | QDB-07 (IN-…-047): "The Executor generates its own passwords and keeps them private." | `C_QAM_PLAYBOOK.md` Row QAM-07 reads these as different things (who makes passwords; who creates the file) and flags it for the Operator. No template change. |
| T-5 | `FINDINGS.md:38` — "\| Ruling / bounded repair instruction (exact allowed paths, forbidden paths, required checks) \| Architect \| …" | QDB-04 (IN-…-044) names "the findings template, section 3.2 (chain of authority)". Ruling K-04: default routing preserved; direct QA Lead routing only when explicitly activated. | The default chain in §3.2 stands. The set has no field that records that direct routing was activated, by whom and when. Not in the assigned list; see Q-13. |
| T-6 | `QAM_CERTIFICATION.md:51` — "\| Durable records committed (Director; commit SHA) \| NOT RECORDED \| \|" (a condition of release to closeout); `QAM_CLEANUP_REPORT.md:54` | QDC-13 (IN-…-075): "Records are committed once, after deployed verification". | Order changes only where deployment comes before closeout (`C_QAM_PLAYBOOK.md` Row QAM-23). No template change drafted. |
| T-7 | `QAM_CERTIFICATION.md:55` — "the Director commits, merges `qa/<<MODULE_BRANCH>>` into `main` and pushes." | QDC-12 (IN-…-074): the route to `main` may be a pull request, with a merge method and approvers; "The certificate's conditions quote that route." | The certificate has no field for the route. Carried by playbook prose (Row QAM-06). Possible later field; not drafted. |
| T-8 | `QAM_ENTRY.md:33` — "**Transcription only when expressly instructed**: the exact supplied approval or certification text into `QAM_APPROVAL.md` / `QAM_CERTIFICATION.md`" | D-18 (IN-…-024): the Executor transcribes Lead dispositions "at the next run or at cleanup". | Moot if `C_QAM_PLAYBOOK.md` Row QAM-20 lands as drafted: it does not land D-18's mechanism (import of the issued file replaces transcription). |
| T-9 | Row TPL-01c ("its own builds") and QDB-06 "on its own ports" | QDC-03 (IN-…-065): "Ports are taken from the app's own address rules, never chosen for convenience." | Two intake entries pull on ports. The template line says nothing about ports; PF-0.8 carries QDC-03's sentence. |
| T-10 | Row TPL-02a: "Extending a ceiling takes a Director ruling" (D-08) | QDB-03 (IN-…-043): at a retest release the QA Lead may grant, "with the Director's approval", that "any sandbox effects limit may be raised once by up to half its value". | Intake-internal. Both rest on Director approval. For the playbook rows; the template line quotes D-08 only. |

### 1.4 ABM / APBM boundary (finding 4)

`README.md:110` lists what the set does not contain: "- ABM/APBM or TRM methodology (RUL-07)." `QAM_RISK_REQUIREMENTS.md:51` says of those tracks: "their methodology is not Factory DocSet doctrine". Checked against every proposed block below: none uses "pack", "pack freeze", "E1", "E2", "Part A", "ABM" or "APBM". Two points to watch:

- **`SA-n` (D-14).** "Engineering spec amendments: `SA-n`" comes from a run where Engineering issued spec amendments (D-14's evidence: "Engineering's 'Spec Amendment A1'"). In the Factory set the Engineer does not amend the contract: `HANDOFFS/ENGINEERING_HANDOFF.md:41` — "Any statement that the acceptance criteria should change (route a contract question to the Architect through the ruling lane)". Row TPL-04a therefore leaves `SA-n` out of the template and keeps only `QL-n` and `DR-n`. The full list sits in `C_QAM_PLAYBOOK.md` Row QAM-10, where the same question arises (Q-11).
- **"Effects envelope".** The term is from the 007B journal; `C_QAM_PLAYBOOK.md` Row QAM-09 defines it in the playbook. It is a QA budgeting term, not pack method. Used in Row TPL-03a.

---

## Row TPL-01a — `QAM_PREFLIGHT.md`: Section 0, basics first

- File: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_PREFLIGHT.md`
- Contributing IDs: IN-2026-12-24-009 (D-03)
- Placement: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_PREFLIGHT.md:9` — a new section directly above heading "## Section 1 — Repository and identity (playbook §8 check 1)" (heading at line 9). No existing section is renumbered.
- Anchor (exact text at BASE, quoted): "## Section 1 — Repository and identity (playbook §8 check 1)"
- Operation: INSERT-BEFORE
- Proposed text (exact):

~~~text
<<<BEGIN
## Section 0 — Basics first (the first action of every QA run)

Run these rows first, within about two minutes, as far as each row applies to the module.

| # | Check | Command (working dir) | Expected | Authorized effect | Result | Evidence |
|---|---|---|---|---|---|---|
| PF-0.1 | Every repository HEAD equals the bound candidate | `<<…>>` | `<<bound candidate: QAM_APPROVAL.md §2; in Q1, the candidate per the Director's receipt>>` | read-only | NOT RUN | |
| PF-0.2 | Each served app is a build of the bound commit. Compare build ID or source-map bytes; a process start time is not proof | `<<…>>` | `<<…>>` | read-only | NOT RUN | |
| PF-0.3 | Event listener running, and its secret equal to the app's by in-memory comparison | `<<…>>` | `<<…>>` | read-only; no values printed | NOT RUN | |
| PF-0.4 | Private credential file present, restricted permissions, expected keys | `<<…>>` | keys `<<KEY_NAMES>>` present | read-only; no values printed | NOT RUN | |
| PF-0.5 | Database ledgers match the manifest | `<<…>>` | `<<…>>` | read-only | NOT RUN | |
| PF-0.6 | Browser engines present | `<<…>>` | `<<…>>` | read-only | NOT RUN | |
| PF-0.7 | Enough free disk | `<<…>>` | `<<…>>` | read-only | NOT RUN | |

If an item the Director owns fails, the Executor stops at once and sends one short message: what is missing, the exact fix, and "reply done". It is never buried in a package after other work.

END>>>
~~~

- Span marking:
  - Heading: ENGINEER-PROPOSED ("Section 0" avoids renumbering Sections 1–6); "the first action of every QA run" INTAKE-VERBATIM (D-03).
  - Lead sentence: "within about two minutes" INTAKE-VERBATIM (D-03); "as far as each row applies to the module" ENGINEER-PROPOSED (module-neutral qualifier; same as `C_QAM_PLAYBOOK.md` Row QAM-12).
  - Table header and the `#`, Command, Expected, Authorized effect, Result, Evidence cells: ENGINEER-PROPOSED (copied from the Section 1 table at lines 11–12; "read-only" and "no values printed" follow lines 13–18 and 49).
  - PF-0.1 Check: INTAKE-VERBATIM (D-03 item 1) with translation. Its Expected cell: ENGINEER-PROPOSED (see Q-6).
  - PF-0.2 Check: INTAKE-VERBATIM (D-03 item 2).
  - PF-0.3 Check: INTAKE-VERBATIM (D-03 item 3) with translation.
  - PF-0.4 Check: INTAKE-VERBATIM (D-03 item 4) with translation.
  - PF-0.5, PF-0.6, PF-0.7 Check: INTAKE-VERBATIM (D-03 items 5, 6, 7).
  - Closing paragraph: INTAKE-VERBATIM (D-03).
- Translations flagged (K-07): "Both HEADs equal the bound pair" → "Every repository HEAD equals the bound candidate" (not every module has two repositories); "Webhook listener" → "Event listener"; "mode 600" → "restricted permissions" (POSIX-specific). All three match `C_QAM_PLAYBOOK.md` Row QAM-12.
- Minimal-form note: seven rows and two sentences. Four of the seven overlap rows that exist: PF-1.2 (line 14, HEAD and candidate), PF-4.6 (line 49, credential file), PF-5.1 (line 55, browser driver), PF-3.4 (line 37, "Free ports / resources"). The existing rows are left untouched; Section 0 is the short set rerun at each entry. **Smaller alternative:** add only PF-0.2, PF-0.3 and PF-0.5 (the three with no existing row) plus one sentence, "Run PF-1.2, PF-4.6, PF-5.1, PF-3.4 and these rows first, within about two minutes." That is three rows instead of seven but makes the basics list depend on row numbers elsewhere. "Database ledgers" is kept as written; the entry does not define it (Q-6). PF-0.4 says nothing about where the file lives, so it holds whichever way K-13 goes.

## Row TPL-01b — `QAM_PREFLIGHT.md`: one real sign-in at the exact addresses

- File: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_PREFLIGHT.md`
- Contributing IDs: IN-2026-12-24-065 (QDC-03)
- Placement: last row of the Section 0 table added by Row TPL-01a (directly below the PF-0.7 row). **If TPL-01a is struck:** `QAM_PREFLIGHT.md:57`, under heading "## Section 5 — Browser, instrumentation, auth probes (check 5; only where relevant)" (heading at line 51), as row PF-5.4 with the same seven cells.
- Anchor (exact text at BASE, quoted) for the fallback: "| PF-5.3 | Permitted auth probe (bounded login/logout) | `<<…>>` | `<<…>>` | `<<authorized: Y/N; session/audit activity acknowledged>>` | NOT RUN | |"
- Operation: APPEND-TABLE-ROW
- Proposed text (exact):

~~~text
<<<BEGIN
| PF-0.8 | For a run that needs a session: one real sign-in, through the app's own flow, at the exact addresses the run will use. Ports are taken from the app's own address rules, never chosen for convenience | `<<…>>` | sign-in completes at `<<exact addresses>>` | `<<authorized: Y/N; session/audit activity acknowledged>>` | NOT RUN | |
END>>>
~~~

- Span marking: Check cell INTAKE-VERBATIM (QDC-03), with "The preflight for any run that needs a session includes" shortened to "For a run that needs a session:" and "before the first test" dropped because Section 0 already runs first — ENGINEER-PROPOSED for both. Expected cell ENGINEER-PROPOSED (the campaign's own phrase, as quoted in the span marking of `C_QAM_PLAYBOOK.md` Row QAM-12, is "one real sign-in completes on each app at these addresses"). Authorized-effect cell ENGINEER-PROPOSED (copied from line 57: a sign-in creates session and audit activity).
- Translations flagged (K-07): none.
- Minimal-form note: one row. It sits in Section 0 because `C_QAM_PLAYBOOK.md` Row QAM-12 makes the sign-in item 8 of the same basics list. PF-5.3 (line 57) stays: it is the bounded probe Q1 may run; this row is the entry proof at the run's real addresses. If the Engineer prefers Section 5, use the fallback placement and the ID PF-5.4 (Q-7).

## Row TPL-01c — `QAM_PREFLIGHT.md`: who owns the QA runtime (ruling K-03)

- File: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_PREFLIGHT.md`
- Contributing IDs: IN-2026-12-24-046 (QDB-06); ruling K-03
- Placement: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_PREFLIGHT.md:5` — under the title "# QAM_PREFLIGHT — `<<MODULE_ID>>` (executable readiness checks)" (heading at line 1)
- Anchor (exact text at BASE, quoted): "**Results file:** `evidence/preflight/<<attempt>>/PREFLIGHT_RESULTS.txt`"
- Operation: INSERT-AFTER (a blank line, then one new line)
- Proposed text (exact):

~~~text
<<<BEGIN

**QA runtime owner:** QA Executor — the QA Executor owns the isolated QA runtime: `<<what the Executor builds, starts and owns for this run, and the approved QA target it runs against>>`. The Director's own running applications stay up and untouched.
END>>>
~~~

- Span marking: "QA Executor owns isolated QA runtime" is the Operator's ruling K-03, with articles added. The label "**QA runtime owner:**" and the placeholder are ENGINEER-PROPOSED. Last sentence INTAKE-VERBATIM (QDB-06: "the Director's apps stay up and untouched") with translation.
- Translations flagged (K-07): "the Director's apps" → "The Director's own running applications" (as in `C_QAM_PLAYBOOK.md` Row QAM-07); "all against the scratch database" → "the approved QA target" inside the placeholder (`QAM_ENTRY.md:48` makes the target a module-specific approval).
- Minimal-form note: one line. Left to the playbook (Row QAM-07): "its own production builds on its own ports", the listener rule ("the Director's listener stays off during live testing…") and the reason ("QA certifies the code, not a database"). Ownership of the line: line 5 is already filled by the Executor in practice, but `QAM_ENTRY.md:33` names only "the Result/Evidence cells of `QAM_PREFLIGHT.md`" as Executor-recorded (Q-10).

---

## Row TPL-02a — `QAM_RISK_REQUIREMENTS.md`: one-time effects

- File: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_RISK_REQUIREMENTS.md`
- Contributing IDs: IN-2026-12-24-014 (D-08)
- Placement: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_RISK_REQUIREMENTS.md:71` — under heading "### Permitted effects and targets" (heading at line 64), inside "## 2. Architect module-specific risk input (attributed; input to the plan, not the plan)" (line 34)
- Anchor (exact text at BASE, quoted): "| Cost-bearing calls | `<<…>>` | `<<…>>` | `<<…>>` |"
- Operation: INSERT-AFTER (a blank line, then one paragraph)
- Proposed text (exact):

~~~text
<<<BEGIN

One-time effects (effects that can be spent only once) in this module: `<<list, each with its ceiling / none>>`. They are spent on the final repaired candidate, after the lower-layer proofs for that candidate pass. Ceilings are cumulative across runs. Extending a ceiling takes a Director ruling naming the exact allowance and when it may be used.
END>>>
~~~

- Span marking: sentence 1 ENGINEER-PROPOSED (prompt and placeholder; "Effects that can be spent only once" INTAKE-VERBATIM D-08). Sentence 2 INTAKE-VERBATIM (D-08), recast from "are spent on the final repaired candidate, after the lower-layer proofs for that candidate pass". Sentence 3 INTAKE-VERBATIM (D-08, first half of its sentence). Sentence 4 INTAKE-VERBATIM (D-08).
- Translations flagged (K-07): D-08's examples "new Auth identities, sandbox purchases, real emails" are not reproduced (the placeholder asks for the module's own list).
- Minimal-form note: one paragraph in the Architect's §2. **Not placed in §1** although D-08 is a standing rule: §1 is the locked QAM-SR v1.0 text (line 18). Adding an SR-12 there needs a new QA Lead adoption record (Q-5). Dropped from D-08: "and visible in every package's effect ledger" — the set has no effect ledger (see Row TPL-10a, offered); "The Engineer never consumes QA's allowance" — playbook prose (Row QAM-09).

## Row TPL-02b — `QAM_RISK_REQUIREMENTS.md`: effect accounting from the first live run

- File: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_RISK_REQUIREMENTS.md`
- Contributing IDs: IN-2026-12-24-025 (D-19)
- Placement: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_RISK_REQUIREMENTS.md:71` — same anchor as Row TPL-02a; this paragraph lands below that one (heading at line 64)
- Anchor (exact text at BASE, quoted): "| Cost-bearing calls | `<<…>>` | `<<…>>` | `<<…>>` |"
- Operation: INSERT-AFTER (a blank line, then one paragraph)
- Proposed text (exact):

~~~text
<<<BEGIN

Effect accounting from the first live run — how each is counted in this module: every outbound email, including generic sign-in link requests `<<instrument / n/a>>`; request-level provider mutations `<<instrument / n/a>>`; where a listener is used, its HTTP answers `<<persistent log / n/a>>`. A ceiling that cannot be counted cannot be certified as respected.
END>>>
~~~

- Span marking: lead-in "Effect accounting from the first live run" INTAKE-VERBATIM (D-19: "From the first live run, QA records"), recast; "how each is counted in this module" and the three placeholders ENGINEER-PROPOSED. The three items INTAKE-VERBATIM (D-19) with one translation. Last sentence INTAKE-VERBATIM (D-19).
- Translations flagged (K-07): "the webhook listener's HTTP answers, by running it with a persistent log" → "where a listener is used, its HTTP answers" with "persistent log" moved into the placeholder (as in `C_QAM_PLAYBOOK.md` Row QAM-09). The brief for this draft said "outbound messages"; the entry's own word "email" is kept (drafting rule 1).
- Minimal-form note: one paragraph. It asks the Architect to say how each effect will be counted; the counts themselves have no home in the set today (Row TPL-10a, offered). Same §1 caveat as Row TPL-02a.

---

## Row TPL-03a — `QAM_TEST_PLAN.md`: §9 Effects envelope

- File: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_TEST_PLAN.md`
- Contributing IDs: IN-2026-12-24-045 (QDB-05, items 1 and 2)
- Placement: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_TEST_PLAN.md:65` — after the last row of the table under heading "## 8. Amendments (QA Lead)" (heading at line 61); a new section above the footer at line 67. No existing section is renumbered.
- Anchor (exact text at BASE, quoted): "| none | | | | |"
- Operation: INSERT-AFTER (a blank line, then the block)
- Proposed text (exact):

~~~text
<<<BEGIN

## 9. Effects envelope (only if the plan has live effects)

The plan estimates each limit from the count of live scenarios, doubles it, and reserves cleanup separately.

| Limit | Count of live scenarios | Estimate | Ceiling proposed (estimate doubled) | Cleanup reserve (separate) |
|---|---|---|---|---|
| `<<limit>>` | `<<n>>` | `<<n>>` | `<<n>>` | `<<n>>` |

Every budget amendment lists every limit in the envelope with used, remaining and needed, including the campaign time window.
END>>>
~~~

- Span marking: heading ENGINEER-PROPOSED ("effects envelope" is the entry's own name for it: "the test-plan template (effects envelope)"). Sentence 1 INTAKE-VERBATIM (QDB-05 item 1). Table shape ENGINEER-PROPOSED (one column per term of item 1). Last sentence INTAKE-VERBATIM (QDB-05 item 2, first sentence).
- Translations flagged (K-07): the thirteen limits of the 007B campaign are not reproduced; the table has one placeholder row.
- Minimal-form note: one sentence, one five-column table, one sentence. **The brief for this draft said "a margin"; the entry says "doubles it". The entry's word is used.** If the Operator prefers a module-chosen margin, the fourth column heading becomes "Ceiling proposed (estimate plus margin)" and sentence 1 changes with it; that would soften the intake and must be approved as such. Not answered by the intake: where a budget amendment is written down (this plan's §8, or `QAM_APPROVAL.md` §4). The plan is hash-bound (`QAM_APPROVAL.md:23`), so running "used" counts cannot live in this table (Q-8). QDB-05 item 4 (the dry run "Before the Director leaves") is playbook prose (Row QAM-09). Alternative placement: a sub-heading under "## 5. Stop conditions for execution" (line 45).

## Row TPL-03b — `QAM_TEST_PLAN.md`: a real-time case beside a simulated clock

- File: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_TEST_PLAN.md`
- Contributing IDs: IN-2026-12-24-050 (QDB-10, first sentence)
- Placement: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_TEST_PLAN.md:26` — below the tests table under heading "## 2. Tests (risk / dependency order)" (heading at line 22)
- Anchor (exact text at BASE, quoted): "| T-01 | `<<…>>` | `<<…>>` | `<<value — derived from: spec / source / registry / own build>>` | `<<…>>` | `<<…>>` | `evidence/<<area>>/<<file>>` | — | `<<N / Y: what, when>>` |"
- Operation: INSERT-AFTER (a blank line, then one paragraph)
- Proposed text (exact):

~~~text
<<<BEGIN

Where this plan tests a timer, deadline or grace period with a simulated clock, it includes at least one case with no simulated clock, so a test-clock effect can be told from a real defect on the first pass: `<<Test ID(s) / n/a — no simulated clock used>>`.
END>>>
~~~

- Span marking: INTAKE-VERBATIM (QDB-10) with "a plan" → "this plan"; the placeholder is ENGINEER-PROPOSED.
- Translations flagged (K-07): none.
- Minimal-form note: one line with one field. QDB-10's second sentence ("The acceptance contract names which clock is authoritative for each deadline") is a rule for the contract, not for the plan; it is in playbook Row QAM-08.

## Row TPL-03c — `QAM_TEST_PLAN.md`: checks grouped by external dependency

- File: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_TEST_PLAN.md`
- Contributing IDs: IN-2026-12-24-078 (QDC-16, first sentence)
- Placement: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_TEST_PLAN.md:26` — same anchor as Row TPL-03b; lands below that paragraph (heading at line 22)
- Anchor (exact text at BASE, quoted): the T-01 row quoted in Row TPL-03b
- Operation: INSERT-AFTER (a blank line, then one paragraph)
- Proposed text (exact):

~~~text
<<<BEGIN

This plan groups checks by external dependency: `<<group — its external dependency, or none — Test IDs>>`.
END>>>
~~~

- Span marking: INTAKE-VERBATIM (QDC-16: "A QA plan groups checks by external dependency") with "A QA plan" → "This plan"; the placeholder is ENGINEER-PROPOSED.
- Translations flagged (K-07): none.
- Minimal-form note: one line. The table already has a "Depends on" column (line 24), but its heading and sample ("—") read as a test-to-test order, not as an outside dependency such as a provider. If the Engineer judges that column enough, strike this row and record NO-CHANGE with line 24 quoted. The carry-forward rule and "The certificate states what it does not cover" are playbook prose (Rows QAM-08, QAM-22).

## Row TPL-03d — `QAM_TEST_PLAN.md`: Director touches expected

- File: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_TEST_PLAN.md`
- Contributing IDs: IN-2026-12-24-048 (QDB-08, item 7); related IN-2026-12-24-049 (QDB-09)
- Placement: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_TEST_PLAN.md:26` — same anchor; lands below the paragraph of Row TPL-03c (heading at line 22)
- Anchor (exact text at BASE, quoted): the T-01 row quoted in Row TPL-03b
- Operation: INSERT-AFTER (a blank line, then one paragraph)
- Proposed text (exact):

~~~text
<<<BEGIN

Director touches expected, how many and when: `<<…>>`.
END>>>
~~~

- Span marking: INTAKE-VERBATIM (QDB-08 item 7: "The plan states how many Director touches are expected and when"), recast as a field — ENGINEER-PROPOSED for the recast.
- Translations flagged (K-07): none.
- Minimal-form note: **the weakest row in this file.** The tests table already has a per-test column "Human check?" with the prompt "`<<N / Y: what, when>>`" (lines 24 and 26), and `QAM_EXECUTION_REPORT.md:41-45` counts touches afterwards. What is missing is only a plan-level total that also covers touches that are not tests (sign-in links, a decision). Strike this row if the per-test column is judged enough. QDB-09's rule (announce the step with a time, or do not plan it) is about what the QA Lead does and stays in playbook Row QAM-08.

---

## Row TPL-04a — `QAM_APPROVAL.md`: issuer-unique series names

- File: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_APPROVAL.md`
- Contributing IDs: IN-2026-12-24-020 (D-14)
- Placement: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_APPROVAL.md:16` — below the table under heading "## 1. QA Lead review of the Q1 package" (heading at line 5)
- Anchor (exact text at BASE, quoted): "| Transcribed by (only if the QA Lead's exact text was transcribed on instruction) and source of the text | n/a |"
- Operation: INSERT-AFTER (a blank line, then one paragraph)
- Proposed text (exact):

~~~text
<<<BEGIN

Each issuer uses its own prefix: QA Lead plan amendments `QL-n`; Director rulings `DR-n`. A bare "A1" is never reused across issuers.
END>>>
~~~

- Span marking: INTAKE-VERBATIM (D-14), recast from a list into one sentence and shortened to the two series that are written in this file — ENGINEER-PROPOSED for the recast and the shortening.
- Translations flagged (K-07): none in the text. Left out on purpose: "Engineering spec amendments: `SA-n`" (see §1.4: in this set the Engineer does not amend the contract) and "findings: `F-<shot>-nnn`" (carried by Row TPL-05a in the findings file).
- Minimal-form note: one line where the QA Lead writes amendments (line 13) and the Director's references are recorded (§3, §4). The full four-prefix rule is stated once, in playbook Row QAM-10. `DR-n` is a module-record series; the Hub's own history uses `RUL-nn` for Director rulings (flagged the same way in `C_QAM_PLAYBOOK.md` Row QAM-10). `QAM_TEST_PLAN.md:63` (the "#" column of the amendments table) could carry `QL-n` too; no row is drafted for it.

## Row TPL-04b — `QAM_APPROVAL.md`: the retest budget is requested at adjudication

- File: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_APPROVAL.md`
- Contributing IDs: IN-2026-12-24-045 (QDB-05, item 3)
- Placement: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_APPROVAL.md:46` — under heading "## 4. Later decisions in the same engagement (append-only; Q4 retest scope, repaired candidates)" (heading at line 40)
- Anchor (exact text at BASE, quoted): "`RELEASED FOR Q4` requires all three: the repaired candidate identity, the QA Lead's retest-scope approval and the Director's release (`QAM_ENTRY.md` §5)."
- Operation: INSERT-AFTER (a blank line, then one paragraph)
- Proposed text (exact):

~~~text
<<<BEGIN

The retest budget is requested at adjudication, not at release. Retest budget, every limit restated with used, remaining and needed: `<<requested when; reference>>`.
END>>>
~~~

- Span marking: sentence 1 INTAKE-VERBATIM (QDB-05 item 3). Sentence 2 ENGINEER-PROPOSED field; "every limit … with used, remaining and needed" INTAKE-VERBATIM (QDB-05 item 2).
- Translations flagged (K-07): none.
- Minimal-form note: one line under the Q4 table; no column is added to the table at lines 42–44. The entry does not say who requests the budget or from whom; the sentence stays passive as written.

---

## Row TPL-05a — `FINDINGS.md`: finding ID form

- File: `03_BUILD_METHODOLOGY/_templates/QAM/FINDINGS.md`
- Contributing IDs: IN-2026-12-24-020 (D-14)
- Placement: `03_BUILD_METHODOLOGY/_templates/QAM/FINDINGS.md:9` — sample row under heading "## 1. Findings (QA Executor)" (heading at line 5); and `FINDINGS.md:19` — sample row under heading "## 2. Dispositions (QA Lead only)" (heading at line 15)
- Anchor (exact text at BASE, quoted): line 9 "| F-01 | | | | | | | `<<…>>` | `<<…>>` | |"; line 19 "| F-01 | NOT RECORDED | | NOT RECORDED | | | |"
- Operation: REPLACE (the first cell only, in both lines; the string "F-01" occurs exactly twice in the file)
- Proposed text (exact), the new first cell:

~~~text
<<<BEGIN
`F-<<shot>>-<<nnn>>`
END>>>
~~~

  so that line 9 reads "| `F-<<shot>>-<<nnn>>` | | | | | | | `<<…>>` | `<<…>>` | |" and line 19 reads "| `F-<<shot>>-<<nnn>>` | NOT RECORDED | | NOT RECORDED | | | |".

- Span marking: INTAKE-VERBATIM (D-14: "findings: `F-<shot>-nnn`"), written in the set's placeholder style (`<<…>>`) — ENGINEER-PROPOSED for the style.
- Translations flagged (K-07): none.
- Minimal-form note: two cells. This is a REPLACE of accepted sample text and belongs in map §K: the sample "F-01" and the incoming form cannot both be the example. Alternative without a replacement: leave "F-01" and add one line under the table, "Finding IDs take the form `F-<shot>-nnn`." — that leaves a sample that contradicts the line beside it.

## Row TPL-05b — `FINDINGS.md`: the layer that found each finding (column)

- File: `03_BUILD_METHODOLOGY/_templates/QAM/FINDINGS.md`
- Contributing IDs: IN-2026-12-24-062 (QDB-22, first sentence)
- Placement: `03_BUILD_METHODOLOGY/_templates/QAM/FINDINGS.md:7-9` — the table under heading "## 1. Findings (QA Executor)" (heading at line 5)
- Anchor (exact text at BASE, quoted): line 7 ends "| Proposed class | Proposed severity | Blocks other checks? |"; line 8 is "|---|---|---|---|---|---|---|---|---|---|"; line 9 ends "| `<<…>>` | `<<…>>` | |"
- Operation: REPLACE (three lines; one cell appended to the end of each)
- Proposed text (exact), the three lines after the change:

~~~text
<<<BEGIN
| ID | Phase / attempt | AC(s) | Observation (what was seen) | Expected (independently derived) | Reproduction (exact, with working dir) | Evidence path(s) | Proposed class | Proposed severity | Blocks other checks? | Found by (layer) |
|---|---|---|---|---|---|---|---|---|---|---|
| `F-<<shot>>-<<nnn>>` | | | | | | | `<<…>>` | `<<…>>` | | `<<…>>` |
END>>>
~~~

  If Row TPL-05a is struck, the first cell of the third line stays "F-01".

- Span marking: the column heading "Found by (layer)" ENGINEER-PROPOSED (from QDB-22: "the layer that found it"). Every other cell is the live text.
- Translations flagged (K-07): none.
- Minimal-form note: one column, added last so no existing column moves. A column is the only form that holds one value per finding. It is a REPLACE of three accepted lines (map §K), by appending only.

## Row TPL-05c — `FINDINGS.md`: the layer list

- File: `03_BUILD_METHODOLOGY/_templates/QAM/FINDINGS.md`
- Contributing IDs: IN-2026-12-24-062 (QDB-22, first sentence)
- Placement: `03_BUILD_METHODOLOGY/_templates/QAM/FINDINGS.md:11` — under heading "## 1. Findings (QA Executor)" (heading at line 5)
- Anchor (exact text at BASE, quoted): "A finding whose grading depends on an unresolved contract question is `ADJUDICATE` in the matrix and a `STOP-CONTRACT` if execution cannot continue safely."
- Operation: INSERT-AFTER (a blank line, then one paragraph)
- Proposed text (exact):

~~~text
<<<BEGIN

Found by (layer), recorded for each product finding: unit · local database · live provider events · browser on a named engine · human observation.
END>>>
~~~

- Span marking: INTAKE-VERBATIM (QDB-22: "for each product finding, the layer that found it: unit, local database, live provider events, browser on a named engine, or human observation"), set out in the style of the class list on line 11 — ENGINEER-PROPOSED for the layout.
- Translations flagged (K-07): none.
- Minimal-form note: one line; it goes with Row TPL-05b and is struck with it. The intake holds a second, different layer list: D-10 (IN-2026-12-24-016) names "unit; real database with mocked provider; real provider (sandbox); live browser; deployed" for results. QDB-22's list is used here because it is the entry aimed at this file. The two lists should be reconciled before both land (Q-12). QDB-22's second sentence (metrics per layer) has no field in the set (Row TPL-10b, offered).

---

## Row TPL-06 — `QAM_CERTIFICATION.md`: known risks, limitations, backlog

- File: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_CERTIFICATION.md`
- Contributing IDs: IN-2026-12-24-059 (QDB-19)
- Placement: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_CERTIFICATION.md:33` — under heading "## 2. Basis" (heading at line 25)
- Anchor (exact text at BASE, quoted): "Known risk accepted (if `PASS WITH KNOWN RISK`): NOT RECORDED — Director authority reference: NOT RECORDED. No accepted requirement silently becomes optional."
- Operation: INSERT-AFTER (a blank line, then the block)
- Proposed text (exact):

~~~text
<<<BEGIN

The certificate separates three things.

| # | Known risk that needs the Director's acceptance | Acceptance, in the Director's own words, with anything he excludes (source, date) |
|---|---|---|
| 1 | NOT RECORDED | NOT RECORDED |

Standing limitations that are not risks of this build: NOT RECORDED.
Backlog: NOT RECORDED.
END>>>
~~~

- Span marking: lead sentence INTAKE-VERBATIM (QDB-19: "The certificate separates three things"). Column 2 heading INTAKE-VERBATIM ("known risks that need the Director's acceptance, numbered"; the `#` column carries "numbered"). Column 3 heading INTAKE-VERBATIM ("Acceptance is recorded in the Director's own words with anything he excludes"); "(source, date)" ENGINEER-PROPOSED. "Standing limitations that are not risks of this build" INTAKE-VERBATIM. "Backlog" INTAKE-VERBATIM. `NOT RECORDED` cells follow the set's convention (`README.md:19`).
- Translations flagged (K-07): none. The entry's pronoun "he" is kept as written, as in `C_QAM_PLAYBOOK.md` Row QAM-22.
- Minimal-form note: one sentence, one three-column table, two lines. Nothing live is replaced. Three live fields overlap and are left standing: "Limitations" (line 23), "Follow-up findings carried" (line 32) and "Known risk accepted … Director authority reference" (line 33). After this row the file asks for limitations in two places and for known risk in two places; the Engineer may prefer to fold line 33 into the table (a REPLACE, not proposed here). The file's owner is "QA Lead only" (line 3); column 3 is a quotation of the Director recorded by the QA Lead with its source. QDC-16's sentence "The certificate states what it does not cover" needs no field: "Scope certified" (line 18), "Limitations" (line 23) and the "not covered by this certificate" rows (lines 42–43) already hold it.

---

## Row TPL-07a — `QAM_CLEANUP_REPORT.md`: provider objects and their residue

- File: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_CLEANUP_REPORT.md`
- Contributing IDs: IN-2026-12-24-060 (QDB-20)
- Placement: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_CLEANUP_REPORT.md:43` — inside the table under heading "## 3. Retention decision (QA Lead) and execution (Executor)" (heading at line 36)
- Anchor (exact text at BASE, quoted): "| Disposable generated debris (builds, dependencies, caches, raw traces, browser profiles, disposable mirrors) | NOT RECORDED | | | |"
- Operation: APPEND-TABLE-ROW (a new row directly below the anchor row, above the two "not touched" rows at lines 44–45)
- Proposed text (exact):

~~~text
<<<BEGIN
| Provider objects QA created, one row per object type (`<<object type>>`). Every object carries the run identifier, set at creation; ownership is never inferred from a general tag | NOT RECORDED | | `<<removed; residue listed by ID, with the reason>>` | |
END>>>
~~~

- Span marking: "one row per object type" and "residue listed … with the reason" INTAKE-VERBATIM (QDB-20: "The cleanup report lists residue by object type with the reason"), recast as a row. "Every object carries the run identifier, set at creation" INTAKE-VERBATIM (QDB-20: "marks every provider object at creation … with the run identifier"), recast. "ownership is never inferred from a general tag" INTAKE-VERBATIM (QDB-20). "by ID" ENGINEER-PROPOSED (from D-16 item 6, IN-2026-12-24-022: "List every retained fixture and provider object by ID").
- Translations flagged (K-07): "including payment methods and clocks" dropped (product detail; kept as an example in `C_QAM_PLAYBOOK.md` Row QAM-21).
- Minimal-form note: one row that uses the table's five existing columns, so ownership stays as the header says (the QA Lead decides KEEP / REMOVE; the Executor fills "Executed?" and "Evidence") and `QAM_ENTRY.md:33` needs no change. A separate table would need a new Executor permission there. The AM-1 column in §1 (line 18) is not touched.

## Row TPL-07b — `QAM_CLEANUP_REPORT.md`: review ZIPs moved out (OFFERED — outside the assigned list)

- File: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_CLEANUP_REPORT.md`
- Contributing IDs: IN-2026-12-24-022 (D-16, item 5)
- Placement: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_CLEANUP_REPORT.md:43` — same table and anchor as Row TPL-07a; lands below that row (heading at line 36)
- Anchor (exact text at BASE, quoted): the "Disposable generated debris" row quoted in Row TPL-07a
- Operation: APPEND-TABLE-ROW
- Proposed text (exact):

~~~text
<<<BEGIN
| Review ZIPs: archival verified, then moved to the Director-controlled private archive outside the repository; receipts (identifiers, checksums, archive date, retrieval reference) stay in the repository | NOT RECORDED | | | |
END>>>
~~~

- Span marking: INTAKE-VERBATIM (D-16 item 5: "Move review ZIPs to a private archive outside the repository, keeping receipts in the repository"), recast as a row.
- Translations flagged (K-07): none.
- Minimal-form note: offered because `C_QAM_PLAYBOOK.md` Row QAM-21 lands D-16's seven-step sequence and step 5 has no line in this report. It depends on that row and on the Operator's view of conflict C-8. Strike it if template rows are held to the assigned list.

---

## Row TPL-08 — `QAM_MANIFEST.md`: build proof

- File: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_MANIFEST.md`
- Contributing IDs: IN-2026-12-24-067 (QDC-05)
- Placement: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_MANIFEST.md:41` — last row of the table under heading "## 3. Claimed behavior and self-verification (CLAIMs)" (heading at line 37)
- Anchor (exact text at BASE, quoted): "| `<<…>>` | `<<…>>` | CLAIM: `<<…>>` | `<<path>>` | `<<AC-nnn>>` |"
- Operation: APPEND-TABLE-ROW (three rows)
- Proposed text (exact):

~~~text
<<<BEGIN
| Build proof (a): the exact build command the deployment uses | `<<command text>>` | CLAIM: exit code `<<n>>` | `<<path>>` | — |
| Build proof (b): the strictest builder available | `<<command text>>` | CLAIM: exit code `<<n>>` | `<<path>>` | — |
| Scan for a framework rule that only one builder enforces (if there is one) | `<<command text>>` | CLAIM: `<<…>>` | `<<path>>` | — |
END>>>
~~~

- Span marking: row 1 first cell INTAKE-VERBATIM (QDC-05: "(a) the exact build command the deployment uses"). Row 2 first cell INTAKE-VERBATIM ("(b) the strictest builder available"). "exit code" and "command text" INTAKE-VERBATIM ("report both exit codes with the command text"). Row 3 INTAKE-VERBATIM ("A framework rule that only one builder enforces gets its own scan"), recast as a row; "(if there is one)" ENGINEER-PROPOSED. "Build proof" label and the `CLAIM:` prefix ENGINEER-PROPOSED (the prefix follows line 41).
- Translations flagged (K-07): none.
- Minimal-form note: three rows in the existing five-column table; row 3 can be struck alone. The single "Build" row in §4 (line 50) has no result column, so it cannot hold two exit codes; it is left as the reproduction command. The QA side of QDC-05 ("QA's Part A" runs both builds too) has no row: `QAM_TEST_PLAN.md:32` already prompts "`<<type check / lint / unit / build>>`" and the rule itself goes to `ENGINEER_PLAYBOOK.md` and `TESTING_PLAYBOOK.md` (Q-14).

---

## Row TPL-09a — `HANDOFFS/ENGINEERING_HANDOFF.md`: production-build walk per journey

- File: `03_BUILD_METHODOLOGY/_templates/QAM/HANDOFFS/ENGINEERING_HANDOFF.md`
- Contributing IDs: IN-2026-12-24-011 (D-05)
- Placement: `03_BUILD_METHODOLOGY/_templates/QAM/HANDOFFS/ENGINEERING_HANDOFF.md:13` — under heading "## 1. What was built (claims, per acceptance criterion)" (heading at line 7)
- Anchor (exact text at BASE, quoted): "Every AC in the frozen contract has a row, including ACs the Engineer believes are not applicable (state why; the applicability ruling is the Architect's, not the Engineer's)."
- Operation: INSERT-AFTER (a blank line, then the block)
- Proposed text (exact):

~~~text
<<<BEGIN

For every new or changed user journey, this handoff includes one full walk on a production build that asserts the final rendered page and the stored state, not a router call or a unit mock. Focused unit tests are claims, not journey proof.

| User journey (new or changed) | Production build walked (command · working dir) | Final rendered page asserted | Stored state asserted | Evidence path |
|---|---|---|---|---|
| `<<…>>` | `<<…>>` | CLAIM: `<<…>>` | CLAIM: `<<…>>` | `<<…>>` |
END>>>
~~~

- Span marking: both sentences INTAKE-VERBATIM (D-05) with one translation. Table shape ENGINEER-PROPOSED (one column per thing the sentence says the walk asserts; `CLAIM:` follows line 11).
- Translations flagged (K-07): "the engineering handback" → "this handoff" (the file's own word). D-05's 10x Lab home ("APBM_PLAYBOOK_v1_0.md (E2 exit)") is not referenced.
- Minimal-form note: two sentences and one table under the claims section; no section is added or renumbered. The fuller rule lands in `ENGINEER_PLAYBOOK.md` with a pointer in `C_QAM_PLAYBOOK.md` Row QAM-05.

## Row TPL-09b — `HANDOFFS/ENGINEERING_HANDOFF.md`: what event delivery was and was not tested

- File: `03_BUILD_METHODOLOGY/_templates/QAM/HANDOFFS/ENGINEERING_HANDOFF.md`
- Contributing IDs: IN-2026-12-24-052 (QDB-12)
- Placement: `03_BUILD_METHODOLOGY/_templates/QAM/HANDOFFS/ENGINEERING_HANDOFF.md:31` — below the table under heading "## 4. Limitations and open points" (heading at line 27)
- Anchor (exact text at BASE, quoted): "| `<<…>>` | `<<…>>` | `<<Architect / QA Lead / Director>>` |"
- Operation: INSERT-AFTER (a blank line, then one paragraph)
- Proposed text (exact):

~~~text
<<<BEGIN

Event delivery, where the module handles provider events — state plainly what was and was not tested: with automatically delivered events `<<…>>`; with hand-delivered signed events `<<…>>`; not tested `<<…>>`.
END>>>
~~~

- Span marking: "state plainly what [delivery] was and was not tested" INTAKE-VERBATIM (QDB-12, "Touches" line of the `raw` field: "the engineering handoff template (state plainly what delivery was and was not tested)"). "automatically delivered events" and "hand-delivered signed events" INTAKE-VERBATIM (QDB-12 `rule`). "where the module handles provider events" and the three placeholders ENGINEER-PROPOSED.
- Translations flagged (K-07): none (the entry already says "provider", not a product name).
- Minimal-form note: one line under the limitations table. The plan-side rule (each provider-driven journey runs on automatically delivered events at least once; every result names its lane) is playbook prose (Row QAM-08); neither the plan nor the matrix has a "delivery lane" column and none is proposed (Q-15).

---

## Row TPL-10a — `QAM_EXECUTION_REPORT.md`: effect ledger (OFFERED — outside the assigned list)

- File: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_EXECUTION_REPORT.md`
- Contributing IDs: IN-2026-12-24-014 (D-08), IN-2026-12-24-025 (D-19)
- Placement: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_EXECUTION_REPORT.md:76` — last row of the table under heading "## 8. Metrics (playbook §17; measured separately)" (heading at line 65)
- Anchor (exact text at BASE, quoted): "| Director touches by purpose · helper corrections · product repairs · stops · retries · skipped checks · remaining gaps | NOT RECORDED |"
- Operation: APPEND-TABLE-ROW
- Proposed text (exact):

~~~text
<<<BEGIN
| Effect ledger — for each limit: used in this run · cumulative across runs · ceiling | NOT RECORDED |
END>>>
~~~

- Span marking: "effect ledger" and "cumulative across runs" INTAKE-VERBATIM (D-08: "Ceilings are cumulative across runs and visible in every package's effect ledger"). Row shape ENGINEER-PROPOSED.
- Translations flagged (K-07): none.
- Minimal-form note: offered because `C_QAM_PLAYBOOK.md` Row QAM-09 lands the words "visible in every package's effect ledger", and no file in the set has a place for those counts. This report is in every Q2 and Q4 package (`QAM_PACKAGING.md:30`). The file is not one of the ten named at Gate 1 (Q-4). Without this row or one like it, D-08's ledger and D-19's counts are rules with nowhere to be written.

## Row TPL-10b — `QAM_EXECUTION_REPORT.md`: findings per layer (OFFERED — outside the assigned list)

- File: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_EXECUTION_REPORT.md`
- Contributing IDs: IN-2026-12-24-062 (QDB-22, second sentence)
- Placement: `03_BUILD_METHODOLOGY/_templates/QAM/QAM_EXECUTION_REPORT.md:76` — same table and anchor as Row TPL-10a; lands below that row (heading at line 65)
- Anchor (exact text at BASE, quoted): the row quoted in Row TPL-10a
- Operation: APPEND-TABLE-ROW
- Proposed text (exact):

~~~text
<<<BEGIN
| Product findings by the layer that found them · stops by type · repair rounds | NOT RECORDED |
END>>>
~~~

- Span marking: INTAKE-VERBATIM (QDB-22: "The module's metrics report the count per layer, with Director touches, stops by type and repair rounds"), recast as a row. "Director touches" is left out because line 76 already has "Director touches by purpose".
- Translations flagged (K-07): none.
- Minimal-form note: one row; it goes with Rows TPL-05b and TPL-05c. Line 76 already lists "stops" and "product repairs"; the new words are "by the layer", "by type" and "rounds". Strike it if the existing line is judged enough.

---

## Templates checked and left unchanged

All 25 files were read in full at BASE. Sixteen get no row (rows TPL-R4 and the conditional spans in §1.2 aside).

| File | Entry considered | Why no change (quote path:line) |
|---|---|---|
| `AC_EVIDENCE_MATRIX.md` | QDB-11 (IN-2026-12-24-051): "Any test that asserts an amount records an independently derived expected value before execution, with its inputs." | The field exists. `AC_EVIDENCE_MATRIX.md:11` — "\| AC \| Test ID(s) \| Status \| Evidence path(s) \| Independently derived reference \| Note / limitation \|". "Before execution" is met by the plan, which is hash-bound before Q2: `QAM_TEST_PLAN.md:24` — "Independently derived expected result (source of the reference)", sample at `:26` — "`<<value — derived from: spec / source / registry / own build>>`"; and by `QAM_RISK_REQUIREMENTS.md:22` (SR-1) — "expected results are independently derived, never copied from engineering claims". Only the words "with its inputs" are not prompted; they can be written in the existing cell and the rule is stated in playbook Row QAM-08 (Q-16). |
| `QAM_EXECUTION_REPORT.md` | D-03 (basics at entry); D-08, D-19, QDB-22 (counts) | Entry checks exist: `QAM_EXECUTION_REPORT.md:13` — "Product identity (candidate) = approved candidate" and `:18` — "Changeable readiness rows rechecked (`QAM_PREFLIGHT.md` outcome row)". No change for D-03. For the counts, see offered Rows TPL-10a and TPL-10b. |
| `QAM_RECON_REPORT.md` | D-03 (Section 0 summary); QDC-12 (route to `main`) | Not in the assigned list. Ripple: the summary table at `QAM_RECON_REPORT.md:33-38` lists preflight Sections 1–6 and would have no line for Section 0 (Q-9). QDC-12 is playbook prose (Row QAM-06); a route can be recorded in the existing table at `:44-46`. |
| `QAM_ENTRY.md` | D-16; QDB-06; D-18; K-03 | Conflicts C-3 and C-4 (conditional on K-13, §1.2). `:33` permission table: see Q-10. `:48` target options: tension T-3. No unconditional row. |
| `QAM_STATE.md` | versioning | `:42` already asks for the set version: "QAM instantiated from template set `<<SET_VERSION>>`". State vocabulary (`:7`) untouched. |
| `QAM_PACKAGING.md` | D-16 item 5; QDB-14 | Conflict C-8 at `:11` ("The module copy is canonical."), governed by playbook Row QAM-21 after cleanup. Exclusions at `:39` ("Env/credential files (`<<QA_CREDENTIAL_FILE>>` and any `.env*`)") hold either way. AM-2 (`:28`) untouched. |
| `HANDOFFS/README.md` | D-16 item 5; QDB-14 | `:5` — "This lane holds: … every review ZIP; the **external receipts** table below". Receipts stay in the repository under D-16 item 5, which agrees. Decision files imported under QDB-14 fit this lane as written. |
| `HANDOFFS/REVIEW_START_HERE.md` | D-08 (effect ledger "in every package") | `:25` summary line is free text ("what was done, totals by label, stops, Director touches, what is untested"). No field needed if Row TPL-10a lands. |
| `HANDOFFS/FILE_INDEX.template.json` | none applies | Label only (`:2`). |
| `AUTOMATION/README.md` | D-16; QDB-21 | Conflict C-6 at `:7` (conditional, §1.2). QDB-21 is playbook prose (Row QAM-19). |
| `evidence/README.md` | D-10, QDB-22 (layers); QDB-21 | `:21-24` rules are general; no layer field exists and none is proposed here (layers go on findings, Row TPL-05b). |
| `GOVERNING/README.md` | D-01 (QA Lead reads governing text) | `:9-13` already lists the governing bodies with version and hash. |
| `PARENT_ENTRY_ROUTING.md` | QDC-04 (instructions as files) | Routing snippet only; `:25` — "No long custom kickoff prompt exists anywhere" agrees with the intake. |
| `CLAUDE.md`, `AGENTS.md` | none applies | Routing text must stay identical (`CLAUDE.md:3`); untouched. |
| `README.md` | versioning; D-16; D-05, QDC-05, QDB-12 (Engineer duties) | Versioning rows TPL-R1 … TPL-R4 only. `:57` is conflict C-5 (conditional). The Engineer duty list at `:70-76` mirrors `QAM_PLAYBOOK.md:113-118`; item 3 ("claimed behavior, self-verification commands and results, evidence links") already covers the new manifest and handoff rows, so no edit is proposed. `:110` ("ABM/APBM or TRM methodology (RUL-07)") respected (§1.4). |

Entries considered inside the nine changed files and given no text there:

| File | Entry (part) | Why |
|---|---|---|
| `QAM_RISK_REQUIREMENTS.md` §1 | D-08, D-19 as new standing requirements; D-16 against SR-5 | §1 is locked: `:18` — "Changes to them require a new QA Lead adoption record with a new version". |
| `QAM_TEST_PLAN.md` | QDB-11 ("with its inputs") | Field exists at `:24`, `:26` (see the matrix row above). |
| `QAM_TEST_PLAN.md` | QDB-12 (delivery lane per result) | Playbook prose; no column proposed (Q-15). |
| `QAM_TEST_PLAN.md` | D-14 (`QL-n` in the amendments table, `:63`) | Carried by Row TPL-04a in the approval file. |
| `QAM_TEST_PLAN.md` | QDB-05 item 4 (dry run before the Director leaves) | Playbook prose (Row QAM-09). |
| `QAM_CERTIFICATION.md` | QDC-16 ("states what it does not cover") | Fields exist: `:18` "Scope certified", `:23` "Limitations", `:42` "not covered by this certificate". |
| `QAM_CLEANUP_REPORT.md` | D-16 items 1–4, 7 | Already present: `:28` (scan "while the credential source still exists"), `:30` (delete), `:20-21` (browsers, servers), `:43` (debris), `:51` ("Product / tests / contract unchanged during cleanup (evidence: diff)"). |
| `QAM_PREFLIGHT.md` | QDB-06 (listener rule; the reason sentence) | Playbook prose (Row QAM-07). |

---

## Open questions for the Engineer

**For the Operator (cannot be settled by the Engineer):**

- **Q-1 — QA Lead acceptance.** May template text change without a new QA Lead acceptance? The label, `README.md:4` and `QAM_PLAYBOOK.md:8` state an acceptance that covers set v0.2-draft plus three exact amendments (§0.2 item 6). The choices are: the QA Lead reviews and accepts the additions (label Variant A); the additions land on the Director's approval and the label says so (Variant B); or template rows are held back until the QA Lead has ruled. Not resolved here.
- **Q-2 — Version and archive.** Is the next set version v0.4? Does an additive change make set v0.3 a "superseded set" that must be copied to `_ARCHIVE/` (`README.md:5`), and under which folder name? An archive copy is 25 files in Git.
- **Q-5 — SR-5 against D-16.** If decision K-13 is approved, `QAM_RISK_REQUIREMENTS.md:26` (SR-5: "declared ignored file only … file proved ignored AND untracked") contradicts the playbook. Only the QA Lead can change it, with a new adoption record (for example QAM-SR v1.1). The same route is the only way to make D-08 or D-19 a standing requirement in §1.

**For the Engineer:**

- **Q-3 — Playbook version in the README.** If `QAM_PLAYBOOK` goes to 1.1 and no template row is approved, `README.md:4` ("Governing playbook: **QAM_PLAYBOOK v1.0**") still needs a decision. Each file's "from `QAM_PLAYBOOK_v1_0.md` §…" is source provenance and can stay.
- **Q-4 — Scope count.** Gate 1 recorded "up to ten of the 25 existing files" (`PHASE_1_SCOPE_AND_DECISIONS.md:164`). Rows here change nine of those ten. Going past the list: label Variants A and B (25 files); offered Rows TPL-10a/b (`QAM_EXECUTION_REPORT.md`); the K-13 spans (`QAM_ENTRY.md`, `README.md`, `AUTOMATION/README.md`). Does this need the scope amendment the Operator's message describes?
- **Q-6 — Section 0 details.** (a) Preflight first runs in Q1, before any approval binds a candidate. PF-0.1's Expected cell adds "in Q1, the candidate per the Director's receipt"; D-03 does not say this. Keep, or leave the cell as a plain placeholder? (b) "Database ledgers match the manifest" is kept word for word; the entry does not say which ledgers. (c) Confirm the reading in tension T-1: "stops at once" applies to Section 0 only, and line 7's "aggregate independent blockers" still governs the rest.
- **Q-7 — Sign-in row placement.** PF-0.8 in Section 0 (matches playbook Row QAM-12 item 8) or PF-5.4 in Section 5 (beside the auth probe)?
- **Q-8 — Where budget amendments are recorded.** QDB-05 item 2 says every amendment restates every limit. The intake does not say in which file. The plan is hash-bound, so the choice is between the plan's §8 (re-bind on each amendment) and `QAM_APPROVAL.md` §4 (append-only). Row TPL-03a leaves it open.
- **Q-9 — Recon summary.** If Section 0 lands, should `QAM_RECON_REPORT.md:33-38` gain a row "0 Basics first"? Not drafted (file outside the list).
- **Q-10 — Executor permission wording.** `QAM_ENTRY.md:33` lets the Executor write only "the Result/Evidence cells of `QAM_PREFLIGHT.md`". Row TPL-01c adds a line the Executor fills, next to line 5, which the Executor already fills. Leave `QAM_ENTRY.md` as it is, or move the placeholder into an Architect-authored cell?
- **Q-11 — `SA-n` and `DR-n`.** Should "Engineering spec amendments `SA-n`" land anywhere in Hub text, given that in this set the Engineer does not amend the contract (`HANDOFFS/ENGINEERING_HANDOFF.md:41`)? Does `DR-n` sit beside the Hub's `RUL-nn`, or replace it in module records?
- **Q-12 — Two layer lists.** QDB-22 (five layers that find defects) and D-10 (five evidence layers) differ. Which list does the "Found by (layer)" column use?
- **Q-13 — Direct routing has no field.** QDB-04 named `FINDINGS.md` §3.2. Under ruling K-04 the default chain stays. If direct QA Lead routing is activated for a module, nothing in the set records it. A one-line field could sit under the table at `FINDINGS.md:44`, for example "Routing mode: default / direct QA Lead routing — activated by `<<Director, date, reference>>`". Not drafted; needs the wording of the K-04 playbook row first.
- **Q-14 — QA side of the build proof.** QDC-05 asks QA to run both builds too. Is the generic board row at `QAM_TEST_PLAN.md:32` enough, or is a second pair of rows wanted there?
- **Q-15 — Delivery lane per result.** QDB-12 says "Every result states which lane produced it." Neither `QAM_EXECUTION_REPORT.md:23` (log columns; it has a free "Note" column) nor the matrix has a lane column. Left to the Note column and playbook prose; confirm.
- **Q-16 — "With its inputs".** If a prompt is wanted for QDB-11, the smallest form is to extend the sample cell at `QAM_TEST_PLAN.md:26` to "`<<value — derived from: spec / source / registry / own build; for an amount, its inputs>>`" (a REPLACE of accepted sample text). Not proposed.
- **Q-17 — Statuses.** Five of the entries used here are marked PROPOSED in the journals, not ruled or practised: QDB-05, QDB-20, QDB-22, QDC-05 and (related) QDB-09. Rows TPL-03a, TPL-04b, TPL-07a, TPL-05b/c and TPL-08 rest on them.
- **Q-18 — Verification of the set after landing.** No lint covers these files. The run's acceptance scope should repeat the October checks (`TEMPLATE_INSTALL_CHECKS.md:7-14`) with a before/after blob-hash table for all 25 files, allowing only the approved spans.

## Engineer review (Claudy) — decisions taken on the helper draft

All nineteen assigned rows and the three offered rows were read. Proposed text is unchanged. Decisions:

1. **Whether templates change in this run is the Operator's decision — map §K, K-18.** Recommended: YES, as template set **v0.4**, with the label of **Variant B** (Row TPL-R4): "v0.4 ADDITIONS APPROVED BY THE DIRECTOR AT GATE 2 OF DOCSET SYNC SYNC_2026-12-24, NOT REVIEWED BY THE QA LEAD". Reason: every template file says "QA LEAD ACCEPTED WITH EXACT AMENDMENTS"; that acceptance covers set v0.3 only. Variant B keeps the label true. Variant A applies if the Operator brings the QA Lead's acceptance and its date to Gate 2. Variant C (no relabel) is not recommended: it leaves "QA LEAD ACCEPTED" standing over text the QA Lead has not seen.
2. **Rows in the recommended set:** TPL-R1, TPL-R2, TPL-R4 (Variant B), TPL-R5; TPL-01a, -01b, -01c; TPL-02a, -02b; TPL-03a, -03b, -03c, -03d; TPL-04a, -04b; TPL-05a, -05b, -05c; TPL-06; TPL-07a; TPL-08; TPL-09a, -09b; and the three offered rows TPL-07b, TPL-10a, TPL-10b.
   - TPL-07b (review ZIPs moved out at cleanup) follows Row QAM-21 item 5; it is struck if that item is struck.
   - TPL-10a gives D-08's "effect ledger" a home; without it the playbook names a ledger the set does not hold.
3. **TPL-R3 (link to a change record) is NOT proposed.** It would link from a tier-folder file into this run's audit folder to a file that does not exist yet. The record of set v0.4 is Row TPL-R2's line and the CHANGELOG row.
4. **`QAM_PLAYBOOK.md:8` (the "Template set" header line)** gains a row in the map §C (QAM-00) only if templates change: the clause after the dash becomes "set v0.3 accepted by the QA Lead (ACCEPT WITH EXACT AMENDMENTS, 2026-10-14) with standing requirements QAM-SR v1.0; later set versions and how each was approved are recorded in its `README.md`." (ENGINEER-PROPOSED.)
5. **Archive of the superseded set.** `_templates/QAM/README.md:5` requires superseded sets to be archived under `_ARCHIVE/QAM_TEMPLATES_v<version>/`. If templates change, all 25 files of set v0.3 are copied to `_ARCHIVE/QAM_TEMPLATES_v0_3/` first, each proven equal to its BASE blob by the Git-object method.
6. **The standing requirements QAM-SR v1.0 (`QAM_RISK_REQUIREMENTS.md` §1) are not touched by any row.** Rows TPL-02a and TPL-02b sit in §2, the Architect's module-specific section.
7. **The five conditional spans in §1.2 (credential file outside repositories) are NOT proposed** — they follow decision K-13, whose recommended disposition is DEFERRED because SR-5 (conflict C-2) is locked.
8. **`AC_EVIDENCE_MATRIX.md` gets no row:** the field QDB-11 asks for already exists (`:11`, "Independently derived reference").
9. **Tensions T-1 … T-10 (§1.3):** none blocks a row. T-1 is not a conflict — the template's "aggregate independent blockers" governs the Q1 readiness assessment, while D-03's "stops at once" governs a Director-owned failure at the entry of a run. T-2 (the template invites module-specific stop triggers; D-01 and D-02 say a plan may not add stop types) is the same narrowing recorded in Row QAM-15 and is flagged there.
10. **Scope note.** Gate 1 recorded "up to ten of the 25 existing files". Under Variant A or B the relabel reaches all 25 (nine with content rows, sixteen by label only). That increase is put to the Operator in K-18.

---

## Revision after the Director's Gate 2 policy rulings

- **K-18 — approved in principle.** Template set v0.4 lands in this campaign. Questions Q-1 and Q-2 above are answered: yes, the set is revised; the version is v0.4.
- **TPL-R2, TPL-R4, TPL-R5:** final text now stands in those rows, in §0.4. **TPL-R3:** not landed (a link from a template set to one run's audit folder would go stale).
- **§1.2 (credential file outside repositories):** WITHDRAWN — ruling K-13. The locked SR-5 and the five quoted template lines stand as written.
- **TPL-07b (review ZIPs moved out at cleanup):** lands only if Row QAM-21 item 5 survives the Architect's review of sensitive row 3; they stand or fall together.
- **New rows:** TPL-11a, TPL-11b (Director walkthrough plan and record, ruling SA-1) and TPL-12a … TPL-12f (regression, ruling SA-2), all in `C_REGRESSION.md`, plus three new template files in `PROPOSED_CONTENT/`.
- **Reconciled count:** set v0.3 = 25 files; set v0.4 = 28 files; 12 existing files gain content (README included); 13 existing files change by the label only; the label is reworded at all 47 places; archive `_ARCHIVE/QAM_TEMPLATES_v0_3/` holds the 25 files of v0.3.

---

## Amendments under the Director's Gate 2 conditional approval with the Architect's review reply, 2026-12-24 (`GATE2_CONDITIONAL_APPROVAL_2026-12-24.md`)

- **TPL-07b — AMENDED** to match Row QAM-21 item 5 as approved: archival is verified before the repository copy is removed; the archive is Director-controlled; the receipt fields are named. It lands with that row.
- **TPL-13 — NEW, approved** (sensitive row 4, option (a)): the stop-conditions line of the test plan.
- **TPL-14a … TPL-14i — NEW, reconciliation** (open reading 1): "Preserve RELEASED FOR Q4 as a QA Lead dispatch and readiness state rather than a repeated Director approval requirement." Nine places in six template files said the Director releases each retest. Each is changed by the smallest substitution that states the approved reading. State names are not changed. The Director's commit of the repair and the Director's release for Q2 are not changed. Marking `E` (reconciling words), authority as above ("Reconcile associated template rows").
- **Template label:** confirmed. "Ensure approval and installation labels accurately reflect the actual lifecycle stage at publication": the label says the v0.4 additions are approved by the Director and not reviewed by the QA Lead; if the QA Lead reviews the set before publication, the label and the README line are changed by a map amendment before Gate 4, not silently.
- **Reconciled count (final):** set v0.3 = 25 files; set v0.4 = 28 files; 14 existing files gain content (the twelve listed earlier plus `QAM_ENTRY.md` and `QAM_STATE.md`); 11 existing files change by the label only; the label is reworded at all 47 places. The final texts of Rows TPL-R2, TPL-R4 and TPL-R5 stand in those rows, in §0.4.

## Row TPL-13 — `QAM_TEST_PLAN.md` §5: stop conditions (approved replacement)

- **Contributing IDs:** IN-2026-12-24-008 (D-02), IN-2026-12-24-007 (D-01)
- **Placement:** `03_BUILD_METHODOLOGY/_templates/QAM/QAM_TEST_PLAN.md` L47, under `## 5. Stop conditions for execution` (heading L45)
- **Anchor (exact, L47):** "The `STOP-*` table in `QAM_PLAYBOOK` §11 applies. Module-specific triggers: `<<…>>`. An isolated product FAIL is recorded and unaffected checks continue unless a trigger here says otherwise."
- **Operation:** REPLACE the whole line

<<<BEGIN
The `STOP-*` table in `QAM_PLAYBOOK` §11 applies. Module-specific triggers, each named as an instance of one of the eight stop types: `<<…>>`. A product FAIL, of any severity, is recorded as a finding and unaffected checks continue.
END>>>

- **Span marking:** the approval's wording, verbatim; code formatting of `STOP-*` and `QAM_PLAYBOOK` kept as in the live line.

## Row TPL-14a — `QAM_ENTRY.md` line 72: Q4 dispatch is the QA Lead's

- **Contributing IDs:** IN-2026-12-24-043 (QDB-03; open reading 1)
- **Placement:** `03_BUILD_METHODOLOGY/_templates/QAM/QAM_ENTRY.md` L72
- **Anchor (exact, L72):** "| Director | Report that the QA Lead's Q4 scope approval exists (`QAM_APPROVAL.md` §4) and the Director's release is missing. Do not start Q4. |"
- **Operation:** REPLACE the anchor text only, inside the line; every other character of the line is unchanged

<<<BEGIN
| QA Lead | Report that the QA Lead's Q4 scope approval exists (`QAM_APPROVAL.md` §4) and the QA Lead's dispatch for Q4 is not yet recorded. Do not start Q4. |
END>>>

## Row TPL-14b — `QAM_ENTRY.md` line 73: Q4 dispatch is the QA Lead's

- **Contributing IDs:** IN-2026-12-24-043 (QDB-03; open reading 1)
- **Placement:** `03_BUILD_METHODOLOGY/_templates/QAM/QAM_ENTRY.md` L73
- **Anchor (exact, L73):** "; the Director's release reference."
- **Operation:** REPLACE the anchor text only, inside the line; every other character of the line is unchanged

<<<BEGIN
; the QA Lead's dispatch reference. No repeated Director release is required for a previously authorized retest; changed scope, new effects, new authority or an explicit stop condition require renewed authorization.
END>>>

## Row TPL-14c — `README.md` line 95: Q4 dispatch is the QA Lead's

- **Contributing IDs:** IN-2026-12-24-043 (QDB-03; open reading 1)
- **Placement:** `03_BUILD_METHODOLOGY/_templates/QAM/README.md` L95
- **Anchor (exact, L95):** "approves the retest scope → Director releases (RELEASED FOR Q4)"
- **Operation:** REPLACE the anchor text only, inside the line; every other character of the line is unchanged

<<<BEGIN
approves the retest scope and dispatches it (RELEASED FOR Q4)
END>>>

## Row TPL-14d — `QAM_APPROVAL.md` line 42: Q4 dispatch is the QA Lead's

- **Contributing IDs:** IN-2026-12-24-043 (QDB-03; open reading 1)
- **Placement:** `03_BUILD_METHODOLOGY/_templates/QAM/QAM_APPROVAL.md` L42
- **Anchor (exact, L42):** "| Director release for Q4 (reference, date) |"
- **Operation:** REPLACE the anchor text only, inside the line; every other character of the line is unchanged

<<<BEGIN
| QA Lead dispatch for Q4 (reference, date) |
END>>>

## Row TPL-14e — `QAM_APPROVAL.md` line 46: Q4 dispatch is the QA Lead's

- **Contributing IDs:** IN-2026-12-24-043 (QDB-03; open reading 1)
- **Placement:** `03_BUILD_METHODOLOGY/_templates/QAM/QAM_APPROVAL.md` L46
- **Anchor (exact, L46):** "the QA Lead's retest-scope approval and the Director's release (`QAM_ENTRY.md` §5)."
- **Operation:** REPLACE the anchor text only, inside the line; every other character of the line is unchanged

<<<BEGIN
the QA Lead's retest-scope approval and the QA Lead's dispatch (`QAM_ENTRY.md` §5). Renewed Director authorization is needed only for changed scope, new effects, new authority or an explicit stop condition.
END>>>

## Row TPL-14f — `QAM_EXECUTION_REPORT.md` line 15: Q4 dispatch is the QA Lead's

- **Contributing IDs:** IN-2026-12-24-043 (QDB-03; open reading 1)
- **Placement:** `03_BUILD_METHODOLOGY/_templates/QAM/QAM_EXECUTION_REPORT.md` L15
- **Anchor (exact, L15):** "| Director release present (`QAM_APPROVAL.md` §3; for Q4: §4) |"
- **Operation:** REPLACE the anchor text only, inside the line; every other character of the line is unchanged

<<<BEGIN
| Director release present (`QAM_APPROVAL.md` §3); for Q4: QA Lead dispatch present (§4) |
END>>>

## Row TPL-14g — `QAM_EXECUTION_REPORT.md` line 17: Q4 dispatch is the QA Lead's

- **Contributing IDs:** IN-2026-12-24-043 (QDB-03; open reading 1)
- **Placement:** `03_BUILD_METHODOLOGY/_templates/QAM/QAM_EXECUTION_REPORT.md` L17
- **Anchor (exact, L17):** "; Director Q4 release present |"
- **Operation:** REPLACE the anchor text only, inside the line; every other character of the line is unchanged

<<<BEGIN
; QA Lead Q4 dispatch present |
END>>>

## Row TPL-14h — `FINDINGS.md` line 42: Q4 dispatch is the QA Lead's

- **Contributing IDs:** IN-2026-12-24-043 (QDB-03; open reading 1)
- **Placement:** `03_BUILD_METHODOLOGY/_templates/QAM/FINDINGS.md` L42
- **Anchor (exact, L42):** "| Q4 release — state `RELEASED FOR Q4` | Director |"
- **Operation:** REPLACE the anchor text only, inside the line; every other character of the line is unchanged

<<<BEGIN
| Q4 dispatch — state `RELEASED FOR Q4` | QA Lead |
END>>>

## Row TPL-14i — `QAM_STATE.md` line 51: Q4 dispatch is the QA Lead's

- **Contributing IDs:** IN-2026-12-24-043 (QDB-03; open reading 1)
- **Placement:** `03_BUILD_METHODOLOGY/_templates/QAM/QAM_STATE.md` L51
- **Anchor (exact, L51):** "| | Director | → `RETEST SCOPE APPROVED — NOT RELEASED` → `RELEASED FOR Q4` | repaired candidate `<<…>>`; Q4 scope approval + release |"
- **Operation:** REPLACE the anchor text only, inside the line; every other character of the line is unchanged

<<<BEGIN
| | QA Lead | → `RETEST SCOPE APPROVED — NOT RELEASED` → `RELEASED FOR Q4` | repaired candidate `<<…>>`; Q4 scope approval + dispatch |
END>>>
