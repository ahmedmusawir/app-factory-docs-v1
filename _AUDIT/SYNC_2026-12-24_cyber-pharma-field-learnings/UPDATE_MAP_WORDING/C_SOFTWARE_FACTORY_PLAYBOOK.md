# DRAFT touch-list rows — SOFTWARE_FACTORY_PLAYBOOK
- Path: `01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md`
- Live header at BASE: `> **Version:** 1.4 · **Date:** 2026-10-18 · **Status:** Active` (line 3)
- Proposed version: 1.4 → 1.5   (pattern seen in its Version History: one minor step per change set — 1.0 → 1.1 → 1.2 → 1.3 → 1.4, lines 941–945. Version 1.3, which added §2.5, was also a minor step.)
- Version History order in this document: newest-first (evidence: 1.4 at line 941, 1.3 at line 942, 1.2 at line 943, 1.1 at line 944, 1.0 at line 945; table header at lines 939–940)
- Proposed Version History row (exact text, in the document's own row format; INSERT as the first data row, directly under line 940):
  `| 1.5 | <EXECUTION-DATE> | Factory DocSet sync (run SYNC_2026-12-24_cyber-pharma-field-learnings): §2.5 gains one lab per module as the default operating practice, with a definition of "lab" and Director discretion, and a one-sentence pointer that agreement between AI seats does not establish business-domain correctness (full rule in QA_PLAYBOOK §11); §2 "Phase Vocabulary" gains a one-sentence note that prototypes precede the phase that consumes them and are not modules (full method in PROTOTYPING_PLAYBOOK). No existing text changed; no item or section renumbered. IDs: IN-2026-12-24-026 (D-20), IN-2026-12-24-084 (PDC-01; Operator ruling K-02), IN-2026-12-24-106 (PDC-23) |`

Lint self-check of the proposed text (by reading): no versioned filename or "<DOC> vX.Y" reference; no retired term; header form unchanged; plain UTF-8 punctuation only.

This is a Tier 1 document. Three insertions are proposed: one rule of four sentences and two pointers of one sentence each. Nothing live is replaced, moved or renumbered.

## Row SFP-01
- Contributing IDs: IN-2026-12-24-026 (D-20)
- Placement: `01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md`:212 — under heading "## 2.5 Module Identity & QA Handoff  *(Factory-wide — governs BIM, FIX, FEAT, and all future module types)*" (heading at line 189). Line 212 is the last paragraph of §2.5. The new paragraph lands between line 212 and the horizontal rule at line 214, with one blank line before and after.
- Anchor (exact text at BASE, quoted; first and last words of line 212): "The Director commits and pushes the completed engineering candidate on the numbered product branch, then creates `qa/<module-branch>` at that exact commit. ... Preserve product, execution, evidence and closeout identities separately."
- Operation: INSERT-AFTER
- Proposed text (exact; everything between the markers lands as written):
<<<BEGIN
One lab per module is the default operating practice. A lab is a working conversation or workspace dedicated to one module. The lab normally follows its module through closeout. Preparation and execution of subsequent modules belong in their respective labs unless the Director authorizes another arrangement. Early requirements and handoff information may be recorded without prematurely initiating the next module.
END>>>
- Span marking:
  - "**One lab per module.**": INTAKE-VERBATIM (D-20, the entry title, used as a bold lead-in).
  - "A lab is one working conversation or workspace dedicated to one module.": ENGINEER-PROPOSED (definition. The live document does not use or define "lab" — searched, no hit in this file. It is the Operator's working word; the source journals use it for a named working conversation, for example "later labs (007B, ABM007_FINAL)" and "the lab \"QA: ... PROTOTYPES\"". Written as its own short sentence so that D-20's three sentences stay verbatim. See Open question 2.)
  - "A lab works its own module to closeout. Preparing the next module happens in the next module's lab unless the Director says otherwise. Early QA requirements for the next module may be written down and handed over, but no kickoff prompts are sent from the current lab.": INTAKE-VERBATIM (D-20), the whole `rule` field, three sentences, unchanged.
- Translations flagged (K-07): none in the rule. Seat word: "Director" is the intake's word and is the word of the two paragraphs just above the insertion point (lines 210 and 212). The numbered lists earlier in §2.5 say "Operator" (lines 204, 206, 207, 208); line 37 of this document makes Operator a contextual name for the Director. No seat is renamed. No provenance clause is placed in the body; the Version History row carries the intake ID.
- Minimal-form note: one paragraph of four short sentences, appended after the last paragraph of §2.5. It is **not** added as a numbered item, although the allocation suggested "a new item", for these reasons, each checked on disk:
  1. §2.5 holds two numbered lists: "Module Identity" items 1–5 (lines 195–199) and "QA Handoff — the `ACCEPTANCE_SPEC.md` Contract" items 1–6 (lines 203–208).
  2. Other doctrine cites "§2.5 item 6" for the docs-only QA waiver (`_SKILLS/factory-docs-update/_shared/templates/UPDATE_MAP.md`:17: "Docs-only QA waiver recorded per SOFTWARE_FACTORY_PLAYBOOK §2.5 item 6"). That citation is unambiguous today only because the first list stops at 5. A sixth item in "Module Identity" would create a second "item 6".
  3. A seventh item in the second list would file a lab rule under the `ACCEPTANCE_SPEC.md` contract, which is not its subject.
  An unnumbered paragraph beside the branch paragraph (line 212, which already speaks of "one active writer") avoids both problems and renumbers nothing.

## Row SFP-02
- Contributing IDs: IN-2026-12-24-084 (PDC-01, pointer; wording bound by Operator ruling K-02)
- Placement: `01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md`:185 — under heading "### Phase Vocabulary — One Canonical Map" (heading at line 169), inside "## 2. The Build Phases" (line 122). Line 185 is the block-quoted note that closes the sub-section. The new block-quoted note lands between line 185 and the horizontal rule at line 187, with one blank line between the two notes.
- Anchor (exact text at BASE, quoted; the whole of line 185): "> **Phase 0 — Recon precedes everything:** no Phase 1 planning until the target repo is ground-truthed per `RECON_QUESTIONNAIRE.md` and the Recon Report is consumed (see APP_FACTORY_BLUEPRINT, Phase 0)."
- Operation: INSERT-AFTER
- Proposed text (exact; everything between the markers lands as written):
<<<BEGIN
> **Prototypes precede the phase that consumes them:** a prototype answers one question with evidence before a build module depends on the answer; it is not a module, and it is verified against its contract without full QAM certification (see `PROTOTYPING_PLAYBOOK.md`).
END>>>
- Span marking: ENGINEER-PROPOSED as a whole (a one-sentence pointer in the form of the note at line 185). Sources of each part:
  - "Prototypes precede the phase that consumes them": the allocation's own summary of this pointer; Candidate A (`INTAKE_SNAPSHOT/PROTOTYPING_PLAYBOOK.md`) line 34: "run prototypes as a **campaign** before the phase that consumes them".
  - "a prototype answers one question with evidence before a build module depends on the answer": Candidate A line 14, "A **prototype** answers one explicit question with evidence, before a build module depends on the answer." — "explicit" and the comma dropped.
  - "it is not a module": PDC-01 `rule`, "A prototype is not a module". See Open question 3.
  - "verified against its contract without full QAM certification": the Operator's ruling K-02, "Lightweight contract-based prototype verification without full QAM certification." The last four words are the Operator's, exact.
- Translations flagged (K-07): none (no campaign detail). PDC-01's further words "no module identity, no QAM, no Gate Q, no Gate D" are **not** used: `GATE1_APPROVAL_AND_RULINGS_2026-12-24.md` §2 records that phrasing as the Engineer's proposal "for the Operator to confirm or narrow" and makes "without full QAM certification" the governing wording.
- Minimal-form note: one sentence, in the sub-section the entry itself names ("`SOFTWARE_FACTORY_PLAYBOOK.md` phase vocabulary"). It copies the form of the existing note at line 185 and adds no row to the mapping table (lines 173–183), so the table's statement "Nothing is renumbered by this note" (line 171) stays true. The method is stated once, in `PROTOTYPING_PLAYBOOK.md`.
  - Alternative considered, not proposed: the heading of §2.5 (line 189) says the section "governs BIM, FIX, FEAT, and all future module types"; a reader could take a prototype for a future module type. The same sentence could sit at the end of §2.5 instead. I kept it in Phase Vocabulary because the entry names that home; "it is not a module" in the sentence answers the §2.5 reading from where it stands.

## Row SFP-03
- Contributing IDs: IN-2026-12-24-106 (PDC-23, pointer)
- Placement: `01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md`:208 — under sub-heading "### QA Handoff — the `ACCEPTANCE_SPEC.md` Contract" (line 201), inside §2.5 (heading at line 189). Line 208 is item 6, the last item of the numbered list. The new sentence lands as its own unnumbered paragraph between line 208 and the paragraph at line 210, with one blank line before and after. It is not indented and is not part of item 6.
- Anchor (exact text at BASE, quoted; the whole of line 208): "6. **Gate Q is mandatory for all code-bearing modules.** Only documentation-only / non-runtime changes may receive a recorded Operator QA waiver."
- Operation: INSERT-AFTER
- Proposed text (exact; everything between the markers lands as written):
<<<BEGIN
Agreement between AI seats does not establish business-domain correctness; technical closure and business validation are separate statuses (full rule: `QA_PLAYBOOK.md` §11).
END>>>
- Span marking:
  - "Agreement between AI seats does not establish business-domain correctness": ENGINEER-PROPOSED (PDC-23's `rule` says "Record these three sentences in the Factory's QA doctrine"; the first of the three is in the entry's account: "agreement between AI seats does not establish pharmacy-domain correctness". One word translated — see below. Capital "A" added.)
  - "technical closure and business validation are separate statuses": INTAKE-VERBATIM (PDC-23), lower-cased at the start because it follows a semicolon.
  - "(full rule: `QA_PLAYBOOK.md` §11)": ENGINEER-PROPOSED (pointer).
- Translations flagged (K-07): "pharmacy-domain correctness" → "business-domain correctness" (named in drafting rule 3 and in `PHASE_1_SCOPE_AND_DECISIONS.md` §5.4). Not landed here: the other two of the three sentences (that the Director's visual approval does not establish calculation correctness; that disagreements are not settled by majority) and the account of the Director declining to act as domain reviewer — their home is `QA_PLAYBOOK.md` §11.
- Minimal-form note: one sentence, placed directly after the list whose item 5 (line 207) sets the verdict authority chain, so the reader meets it where "QA owns the verdict" is stated. Placing it after the list, not inside item 5, leaves every numbered item byte-identical and the "item 6" citation intact.
  - Alternative considered, not proposed: put this sentence after line 212 together with Row SFP-01, so that §2.5 receives one hunk instead of two. Smaller diff, but it separates the sentence from the verdict item it qualifies.

## Existing text on the same subject
| Path:line | Quote | Relation (AGREES / SILENT / CONFLICTS) | Note |
|---|---|---|---|
| `01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md` (whole file) | no hit for "lab" or "labs" as a word | SILENT | D-20's subject is new to this document. Elsewhere in the Hub the word appears only informally: `04_REFERENCE_MANUALS/STRIPE_SUBSCRIPTIONS_PLAYBOOK.md`:473 "a separate mini-lab", `05_DESIGN_SYSTEM/GLOBAL_DESIGN_SYSTEM_HANDBOOK.md`:138 "so future labs are fast", `05_DESIGN_SYSTEM/THEME_LIBRARY.md`:7 "Designer (me, in future labs)". None defines it; none conflicts with the proposed definition. |
| `01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md`:212 | "with separate writable lanes and one active writer during repair or measurement" | SILENT | About writers on a branch, not about conversations. Nearest neighbour to D-20; this is the anchor. |
| `01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md`:39 | "Record each stage's parent, entry artifacts, exit evidence and approver in the module contract." | SILENT | Module-level records; nothing on which conversation does the work. (The live line uses a typographic apostrophe in "stage's".) |
| `03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md`:99 | "there must be no long custom kickoff prompt containing missing operating rules" | AGREES | Other document. Same wariness about kickoff prompts as D-20's last sentence; different rule. |
| `01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md`:171 | "The factory uses one canonical project-phase map ... Nothing is renumbered by this note." | AGREES | Row SFP-02 adds no phase and no table row. |
| `01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md`:39 | "Keep lifecycle axes separate: Blueprint phases describe the Factory pipeline; SFP implementation phases describe build disciplines; FFM sub-phases and Frontend Build Phase stages describe execution within a module; roadmap phases describe product scope." | SILENT | Lists four axes; prototypes are on none of them. Consistent with "not a module". |
| `01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md`:189 | "*(Factory-wide — governs BIM, FIX, FEAT, and all future module types)*" | SILENT — a reader could misapply it | If a prototype were read as a future module type, all of §2.5 would bind it. Row SFP-02's "it is not a module" prevents that reading, if the Operator confirms those words (Open question 3). |
| `01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md`:208 | "**Gate Q is mandatory for all code-bearing modules.** Only documentation-only / non-runtime changes may receive a recorded Operator QA waiver." | AGREES only if "not a module" is confirmed; otherwise **CONFLICTS** with ruling K-02 | A prototype bears code. If it counted as a module, this item would demand Gate Q, and the only waiver is for documentation-only changes — while K-02 rules "prototype verification without full QAM certification". The conflict is avoided only by the statement that a prototype is not a module. Reported, not resolved. |
| `03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md`:14 | "**Every new Factory module MUST contain a complete, module-specific `QAM/` from initial authoring.** This applies to RRM, FFM, BIM, TRM, FIX, FEAT, ABM, APBM and future module types." | Same condition as the row above | Other document; already listed as conflict 2 in `PHASE_1_SCOPE_AND_DECISIONS.md` §6.1 and sent to K-02. |
| `01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md`:207 | "QA owns the verdict — Factory vocabulary exactly: **PASS / PASS WITH FOLLOW-UP FINDINGS / PASS WITH KNOWN RISK / FAIL / BLOCKED.** The **Operator holds final adjudication and release authority.**" | SILENT — tension to note | PDC-23 introduces two "statuses" (technical closure; business validation). Item 5 says the verdict vocabulary is "exactly" five words. The pointer calls them statuses, not verdicts, so the letter of item 5 is kept; the full rule in `QA_PLAYBOOK.md` §11 must keep them apart from the five verdicts. Open question 5. |
| `01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md`:37 | "A seat defines responsibility; a persona or model name does not grant permission." | AGREES | Authority does not come from which model holds a seat; PDC-23 adds that agreement among such seats is not proof of a business rule. |
| `01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md`:124 | "Module QA certification, broader review completion and deployed-system Gate D remain distinct." | AGREES | The document already keeps separate claims separate; PDC-23 adds one more separation. |
| `03_BUILD_METHODOLOGY/RRM_PLAYBOOK.md`:71 | "Both reviewers agreeing is not proof; one reviewer finding something alone is not a reason to dismiss it." | AGREES | Other document; the same principle for reviewers. |
| `01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md`:431 | "the Engineer supplies engineering results, the QA Executor derives independent checks, and the QA Lead approves and grades them" | AGREES | Independence of checks is live doctrine; PDC-23 says independence among AI seats still does not settle a business rule. |

## "prototype" hits in this document
| Path:line | Quote | Disposition (CONSISTENT / pointer proposed in Row n) |
|---|---|---|
| — | No hit. Searched, case-insensitive: "prototyp", "proof of concept", "proof-of-concept", "proofs of concept", "PoC", "spike", "experiment". | Nothing to disposition. A pointer is newly proposed in Row SFP-02. |

## Open questions for the Engineer
1. **D-20's own status is "Standing (project practice)".** Landing it in the Tier 1 constitution makes one project's practice Factory law. The allocation places it here and the Operator approved the scope at Gate 1; I flag it so the Operator sees the status label beside the wording at Gate 2.
2. **The definition of "lab".** Drafted: "A lab is one working conversation or workspace dedicated to one module." Three points the Operator should confirm, none settled by the intake: (a) Is a lab tied to a seat? The journals name labs by seat ("QA: ... PROTOTYPES"; the file name "CAMPAIGN_JOURNAL_APBM007A_QA_LAB"), which suggests each seat may have its own lab for a module. The drafted definition allows that; the title "One lab per module" could be read as forbidding it. (b) "conversation or workspace" — is "workspace" wanted, or only "conversation"? (c) The prototype campaign ran twelve prototypes in one lab; D-20 speaks of modules only, and a prototype is not a module, so there is no contradiction, but the Operator may want to say so in `PROTOTYPING_PLAYBOOK.md`.
3. **"it is not a module" (Row SFP-02).** These are PDC-01's words. The Operator's ruling K-02 uses different words ("without full QAM certification") and the rulings record says the "not a module ... no Gate Q, no Gate D" phrasing is still to be confirmed or narrowed. If the Operator narrows it, Row SFP-02 must follow, and the item-6 conflict in the table above comes back. If the words are struck from this row, the sentence reads: "a prototype answers one question with evidence before a build module depends on the answer, and it is verified against its contract without full QAM certification".
4. **Three hunks or two.** Rows SFP-01 and SFP-03 could be one hunk after line 212 (see the alternative under Row SFP-03). I kept them apart for subject. For a constitutional document the Operator may prefer the smaller diff.
5. **"Statuses" beside "verdict vocabulary exactly" (line 207).** The pointer does not add a verdict word. Whoever drafts `QA_PLAYBOOK.md` §11 should make sure the full rule does not either, or item 5 here will need an Operator ruling.
6. **"AI seats".** The phrase is from the entry's account of the Director's ruling. This document defines seats by responsibility, not by who holds them (line 37). The phrase is kept because changing it would change the ruling's meaning; flagged in case the Operator prefers "seats held by AI agents".
7. **Pointers depend on other rows.** `PROTOTYPING_PLAYBOOK.md` does not exist at BASE. PDC-23's full rule is not in `QA_PLAYBOOK.md` §11 ("# 11. Verdict Model", line 626) at BASE. If either row is struck at Gate 2, the matching row here goes with it.
8. **Not changed, by choice:** the header "Pairs with" line (line 4); the Table of Contents (lines 12–27); §13 checklists; the Summary. MANIFEST's description of this document (MANIFEST.md:21, "Module Identity & QA Handoff (Factory-wide, §2.5)") still fits.
9. **Citations of §2.5 elsewhere are unaffected:** `03_BUILD_METHODOLOGY/RRM_PLAYBOOK.md`:77 ("`SOFTWARE_FACTORY_PLAYBOOK.md` §2.5"), `03_BUILD_METHODOLOGY/BIM_PLAYBOOK.md`:179 (repeats item 6's sentence), `_SKILLS/factory-docs-update/_shared/templates/UPDATE_MAP.md`:17 ("§2.5 item 6"). No item moves.

## Engineer review (Claudy) — changes made to the helper draft

- Reviewed. No change to the helper's proposed text.
- **Constitutional document (blast radius ← 11).** Three one-paragraph additions; no existing item is renumbered, so the citation "§2.5 item 6" used elsewhere in doctrine and in the sync skill stays exact.
- SFP-02 depends on ruling K-02 being read as "a prototype is not a module". Live line 208 says "Gate Q is mandatory for all code-bearing modules"; a prototype has code. The note is consistent only because a prototype is not a module. This is point 3.1 of the playbook's reconciliation record.
- SFP-01 defines "lab" in one sentence (`E`). The word is not in the live document. Strike the definition, or the whole row, if "lab" should not enter the constitution.

## Amendments under the Director's Gate 2 conditional approval with the Architect's review reply, 2026-12-24 (`GATE2_CONDITIONAL_APPROVAL_2026-12-24.md`)

- **SFP-01 — AMENDED.** The block now holds the approved replacement text, word for word. It replaces the journal's wording (D-20) and the Engineer's definition sentence. Marking: the whole paragraph is the approval's wording. The span notes inside Row SFP-01 above describe the superseded text. The approval adds: "This is an organizational default with Director discretion, not an absolute restriction on parallel engineering." Placement and operation are unchanged (INSERT-AFTER line 212).
- **SFP-02, SFP-03 — CONFIRMED** without change.
