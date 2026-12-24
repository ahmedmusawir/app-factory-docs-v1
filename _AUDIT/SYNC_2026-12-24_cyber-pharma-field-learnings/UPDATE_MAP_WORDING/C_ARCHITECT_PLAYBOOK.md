# DRAFT touch-list rows — ARCHITECT_PLAYBOOK
- Path: `02_PIPELINE_AGENTS/ARCHITECT_PLAYBOOK.md`
- Live header at BASE: `> **Version:** 2.3 · **Date:** 2026-10-18 · **Status:** Active` (line 3)
- Proposed version: 2.3 → 2.4   (pattern seen in its Version History: one minor step per change set — 2.0 → 2.1 → 2.2 → 2.3, lines 617–620)
- Version History order in this document: newest-first (evidence: 2.3 at line 617, 2.2 at line 618, 2.1 at line 619, 2.0 at line 620; table header at lines 615–616)
- Proposed Version History row (exact text, in the document's own row format; INSERT as the first data row, directly under line 616):
  `| 2.4 | <EXECUTION-DATE> | Factory DocSet sync (run SYNC_2026-12-24_cyber-pharma-field-learnings): §1 Core Responsibilities gains two pointer paragraphs — when the Architect runs a prototype and what the Architect owns in it (full method in PROTOTYPING_PLAYBOOK), and how a gating Director decision is asked (full rule in QA_PLAYBOOK §4). Pointers only; no existing text changed. The contract names the functionality to be preserved, for the regression plan (Director ruling SA-2). IDs: IN-2026-12-24-084 (PDC-01), IN-2026-12-24-088 (PDC-05), IN-2026-12-24-104 (PDC-21), IN-2026-12-24-019 (D-13); the index clause rests on IN-2026-12-24-103 (PDC-20), IN-2026-12-24-111 |`

Lint self-check of the proposed text (by reading): no versioned filename or "<DOC> vX.Y" reference; no retired term; header form unchanged; plain UTF-8 punctuation only.

## Row ARCH-01
- Contributing IDs: IN-2026-12-24-084 (PDC-01, pointer), IN-2026-12-24-088 (PDC-05, pointer), IN-2026-12-24-104 (PDC-21, pointer). One clause ("keeps the prototype index") rests on IN-2026-12-24-103 (PDC-20), which is not in the allocation for this document — see Open question 2.
- Placement: `02_PIPELINE_AGENTS/ARCHITECT_PLAYBOOK.md`:56 — under heading "### Core Responsibilities" (heading at line 46), inside "## 1. Role Definition" (line 26). Line 56 is the last row of the responsibilities table (lines 48–56). The new paragraph lands between line 56 and the next heading "### What the Architect Does NOT Do" (line 58), with one blank line before and after.
- Anchor (exact text at BASE, quoted; the whole of line 56): "| **Handoff Prep** | Package everything Designer needs to start |"
- Operation: INSERT-AFTER
- Proposed text (exact; everything between the markers lands as written):
<<<BEGIN
When a build decision rests on an unanswered question, the Architect runs a bounded prototype before the module that depends on the answer (`PROTOTYPING_PLAYBOOK.md`). In that method the Architect keeps the prototype index, splits each prototype into parts by dependency, and carries the findings and open decisions into the consuming module's contract.
END>>>
- Span marking:
  - Sentence 1: ENGINEER-PROPOSED. No `rule` field states when to prototype; the sentence is built from the two candidate playbooks in `INTAKE_SNAPSHOT/`, which ruling K-01 merges: Candidate B line 4 "An Architect uses this playbook when an unanswered question could change a build decision"; Candidate B line 14 "Run a bounded prototype before committing the affected design"; Candidate A line 14 "A **prototype** answers one explicit question with evidence, before a build module depends on the answer". PDC-01 is the entry that adopts the playbook.
  - Sentence 2, "keeps the prototype index": ENGINEER-PROPOSED (Candidate A line 34 "The Architect keeps one **prototype index**"; PDC-20 `rule`: "The Architect's index assigns numbers once, before the first contract.").
  - Sentence 2, "splits each prototype into parts by dependency": ENGINEER-PROPOSED (PDC-05 title, "Split every prototype into parts by dependency"; its status line says the split was set in "the Architect's briefs").
  - Sentence 2, "carries the findings and open decisions into the consuming module's contract": ENGINEER-PROPOSED (Candidate A line 52, Architect row: "Carry-forward into module contracts"; Candidate A line 78 "Architect moves findings, fixtures and decisions into the consuming module's contract"; PDC-21 names "the acceptance spec template (open decisions with evidence)").
- Translations flagged (K-07): prototype numbers ("#7", "#8", "#11") and the stakeholder and vendor references in the PDC-05 and PDC-21 accounts are not landed. No persona name. "Part A" (PDC-05's name for the made-up-data part) is not used.
- Minimal-form note: two sentences, as the assignment allows ("One or two sentences"). Placed under "Core Responsibilities" because that table already has the row "**Risk Identification** | Flag unknowns, dependencies, blockers" (line 55) — an unanswered question is such an unknown — and because §1 is the only part of this playbook that describes the Architect's whole position in the pipeline, including the module contract (line 37: "Architect: reconciled module + ACCEPTANCE_SPEC + QAM"). A paragraph is used, not two new table rows, because drafting rule 11 says a table never carries a rule alone.

## Row ARCH-02
- Contributing IDs: IN-2026-12-24-019 (D-13, pointer)
- Placement: `02_PIPELINE_AGENTS/ARCHITECT_PLAYBOOK.md`:56 — under heading "### Core Responsibilities" (heading at line 46); lands immediately after Row ARCH-01's paragraph (one blank line between) and before "### What the Architect Does NOT Do" (line 58). If Row ARCH-01 is struck, the anchor is line 56 itself.
- Anchor (exact text at BASE, quoted; the whole of line 56): "| **Handoff Prep** | Package everything Designer needs to start |"
- Operation: INSERT-AFTER
- Proposed text (exact; everything between the markers lands as written):
<<<BEGIN
When a Director decision gates part of the work, the Architect asks once, with the options, a recommendation, what each option costs and what proceeds meanwhile (`QA_PLAYBOOK.md` §4).
END>>>
- Span marking: ENGINEER-PROPOSED as a whole (a one-sentence shortening of D-13). Words taken verbatim from D-13: "When a Director decision gates part of the work, the seat asks once", "the options", "a recommendation", "what each option costs", "what proceeds meanwhile". Changed: "the seat" → "the Architect"; the four-item list is folded into the sentence; "in plain words" is dropped from the first item; the sentences "Unrelated work continues. The seat does not re-ask in every message." are left to the home document.
- Translations flagged (K-07): "the seat" → "the Architect" (this document speaks to one seat). The evidence line (a decision "asked four times") is not landed. Seat word for the human: "Director" is kept. It is the intake's word and it is live in this section's pipeline block (line 35: "Director approves scope and releases each assignment.") and at line 91. The table that follows the insertion point says "Human (Tony Stark)" (line 65); that live wording is not touched and not copied.
- Minimal-form note: one sentence, at the same insertion point as Row ARCH-01, so the document receives one hunk. The full rule — including "Unrelated work continues" — is stated once, in `QA_PLAYBOOK.md` §4.

## Existing text on the same subject
| Path:line | Quote | Relation (AGREES / SILENT / CONFLICTS) | Note |
|---|---|---|---|
| `02_PIPELINE_AGENTS/ARCHITECT_PLAYBOOK.md`:55 | "| **Risk Identification** | Flag unknowns, dependencies, blockers |" | SILENT | Unknowns are flagged; nothing says how an unknown that could change the build is settled. Row ARCH-01 attaches here. |
| `02_PIPELINE_AGENTS/ARCHITECT_PLAYBOOK.md`:145 | "unresolved answers route into the APP_BRIEF Planning State as ❓" | AGREES | An open question is recorded, not guessed. A prototype is one way to close it. |
| `02_PIPELINE_AGENTS/ARCHITECT_PLAYBOOK.md`:216 | "the **Planning State** table (🔒 Decision / ⚠️ Assumption / ❓ Open Question)" | AGREES | Same idea as PDC-21's register of decisions and marked baselines. The template itself lives in `ARCHITECT_QUESTIONNAIRE.md`, which is not one of my documents; no change proposed there. |
| `02_PIPELINE_AGENTS/ARCHITECT_PLAYBOOK.md`:306 | "- [ ] No TBDs in critical sections" | AGREES | A build decision resting on an unanswered question is a TBD in a critical section. |
| `02_PIPELINE_AGENTS/ARCHITECT_PLAYBOOK.md`:37 | "Designer: UI_SPEC + applicable visual artifacts -> Architect: reconciled module + ACCEPTANCE_SPEC + QAM" | AGREES | The Architect owns the module contract into which prototype findings are carried. This is the only place the playbook names that duty; see Open question 3. |
| `02_PIPELINE_AGENTS/ARCHITECT_PLAYBOOK.md`:95 | "Recon is **Phase 0 of the APP_FACTORY_BLUEPRINT lifecycle** and Stage 0 of FFM authoring." | SILENT — name collision | PDC-03 calls the Engineer's contract challenge in a prototype "Stage 0". Rows ARCH-01 and ARCH-02 do not use the term, so nothing here needs disambiguating; the collision is reported in the `ENGINEER_PLAYBOOK.md` draft. |
| `02_PIPELINE_AGENTS/ARCHITECT_PLAYBOOK.md`:83–105 | "Recon Mode — Mandatory Before Authoring ... recon first, author second." | AGREES | Candidate A says "Do not prototype what a recon read can settle". Recon stays first; a prototype is for what recon cannot answer. |
| `02_PIPELINE_AGENTS/ARCHITECT_PLAYBOOK.md`:65 | "| Make product decisions | Human (Tony Stark) |" | AGREES with D-13 and PDC-21 | The Architect does not make the decision; D-13 says how the Architect asks for it. PDC-21's ruling ("Business decisions go to a written register, never settled by engineering") points the same way. Live persona wording; not touched. |
| `02_PIPELINE_AGENTS/ARCHITECT_PLAYBOOK.md`:91 | "Route genuine conflicts to the Director." | SILENT | Says where a conflict goes, not how the question is put. |
| `02_PIPELINE_AGENTS/ARCHITECT_PLAYBOOK.md`:99–105 and :126–132 | "No Recon Report? Stop." and "No Vibe Design? Stop. ... **Do NOT proceed without visual alignment**" | SILENT (no conflict) | These are stops for a missing input, not for a pending decision. D-13's "Unrelated work continues" is not carried into this document, so no reader is told to continue past these stops. |
| `02_PIPELINE_AGENTS/ARCHITECT_PLAYBOOK.md`:310–319 | "Human (Tony Stark) confirms: - [ ] Hero statement accurately captures vision ..." | SILENT | The approval checklist; it is a full review, not a single gating decision. |
| `03_BUILD_METHODOLOGY/QA_PLAYBOOK.md`:173–181 | "## Operator / Final Approver ... The Operator: owns product judgment, approves scope, accepts or rejects risk" | SILENT at BASE | §4 of `QA_PLAYBOOK.md` is where D-13 lands in full. It says "Operator"; D-13 and this row say "Director". `01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md`:37 makes the two the same human responsibility. Seat-word choice in §4 belongs to the `QA_PLAYBOOK.md` rows. |

## "prototype" hits in this document
| Path:line | Quote | Disposition (CONSISTENT / pointer proposed in Row n) |
|---|---|---|
| — | No hit. Searched, case-insensitive: "prototyp", "proof of concept", "proof-of-concept", "proofs of concept", "PoC", "spike", "experiment". | Nothing to disposition. A pointer is newly proposed in Row ARCH-01. |

## Open questions for the Engineer
1. **Placement.** No section of this playbook is about open questions or decisions as such; the document is mainly about producing the APP_BRIEF (line 7). I chose §1 "Core Responsibilities". Two other anchors would work: (a) §5, after line 218 ("Use it as-is; do not fork it. ..."), next to the Planning State sentence; (b) §7, as a new sub-heading after the "Approval States" table (line 328). Both are narrower in subject than §1.
2. **The index clause cites PDC-20.** The assignment allocates PDC-01, PDC-05 and PDC-21 to this pointer. "Keeps the prototype index" is supported by PDC-20 (IN-2026-12-24-103) and by Candidate A, not by the three allocated `rule` fields. Either add PDC-20 to this row's contributing IDs (as drafted in the Version History row) or strike the clause.
3. **"the consuming module's contract".** This playbook names the module contract only in the pipeline block (line 37). If the Operator finds the clause reaches beyond what this document describes, sentence 2 can end at "by dependency".
4. **Ruling K-02 ("QA Lead drafts; Architect freezes").** The Architect's duty to freeze each prototype contract is an Operator ruling and is not mentioned in the pointer, because the assignment did not list it and the pointer is capped at two sentences. If wanted, sentence 2 can read: "In that method the Architect keeps the prototype index, freezes each prototype's contract, splits each prototype into parts by dependency, and carries the findings and open decisions into the consuming module's contract." — the added four words would be ENGINEER-PROPOSED from ruling K-02.
5. **Pointers depend on other rows.** `PROTOTYPING_PLAYBOOK.md` does not exist at BASE; it is created by this run. D-13 is not in `QA_PLAYBOOK.md` §4 at BASE (lines 171–229 hold seat duties only). If either row is struck at Gate 2, the matching row here goes with it.
6. **Header "Pairs with" line (line 4) is not changed.** It lists `ARCHITECT_QUESTIONNAIRE, RECON_QUESTIONNAIRE, DESIGNER_PLAYBOOK, APP_FACTORY_BLUEPRINT`. Adding `PROTOTYPING_PLAYBOOK` or `QA_PLAYBOOK` would ripple into MANIFEST; not proposed.
7. **Not changed, by choice:** "The Architect's Checklist" (lines 595–601) and §9 "Anti-Patterns to Avoid". A reader could expect a prototype step in the checklist; the pointer paragraph is the smaller change.

## Engineer review (Claudy) — changes made to the helper draft

- Reviewed. No change to the helper's proposed text. ARCH-01's index clause ("keeps the prototype index") restates `PROTOTYPING_PLAYBOOK.md` §2 and §3.

## Revision after the Director's Gate 2 policy rulings

- **Ruling SA-2 (mandatory regression):** this document gains one pointer row, Row ARCH-03, in `C_REGRESSION.md`.
- **Version History row:** the row above now holds the final text, with the regression sentence and IN-2026-12-24-111 merged in.
