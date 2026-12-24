# JARVIS — Gate 2 Sensitive Rows Review

> **Campaign:** Factory Doctrine Synchronization, December 2026 — Cyber Pharma Field Learnings
> **Run ID:** `SYNC_2026-12-24_cyber-pharma-field-learnings` · **Route:** LARGE · **Baseline commit:** `bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a`
> **Prepared by:** Claudy, Sync Engineer seat · **Date:** 2026-12-24
> **For:** Jarvis, Chief Architect seat — review required by the Director before final Gate 2 approval
> **Standing of this document:** review material. Nothing in it is adopted. No canonical document has been changed. Nothing has been committed or published.

---

## 0. How to read this document

**What is asked of you.** The Director ruled on policy on 2026-12-24 and said: "This is approval of the policy decisions below, NOT final approval of the revised UPDATE MAP." He requires your review of eight sensitive rows before he approves the map. For each row, please answer one of three things:

- **CONFIRM** — the revised wording may land as written.
- **AMEND** — give the exact replacement words.
- **STRIKE** — the row, or the named part of it, does not land.

Section 6 holds a reply form you can fill in.

**This document is self-contained.** Every row quotes the live wording, the wording first proposed, and the wording now proposed, in full. You do not need the repository open. Quoted live wording was pulled by script from the baseline commit. Quoted proposed wording was pulled by script from the wording files. Nothing was retyped.

**Each row has the same twelve fields:** (1) row ID; (2) canonical document and section; (3) exact existing governing wording; (4) exact originally proposed wording; (5) exact revised wording; (6) practical change; (7) existing and proposed authority; (8) trigger conditions and limitations; (9) conflicts with existing doctrine; (10) supporting evidence and sources; (11) my recommendation; (12) unresolved decision for the Director.

**Marking used in the wording files.** `V` = the intake journal's own words. `E` = the Engineer's proposed words. `R` = the Director's own words from a ruling. `REF` = the Architect's own words from the executed campaign records (decision candidates DC-001 and DC-002).

**Contents.**

1. Status of the eight rows at a glance
2. The eight original sensitive rows — full review
3. Additional sensitive rows introduced by this revision
4. The proposed regression doctrine, in full
5. The three regression templates, complete
6. Reply form

**Where the evidence comes from.** Ten intake documents (four doctrine journals from live module runs, two candidate prototyping playbooks, and their covers). Eight as-issued reference packages and two archives of executed project records, read only, kept outside Git. The claim check of the journals against the executed records found: first build journal, 20 entries — 11 corroborated, 7 partly, 2 not evidenced, 0 contradicted; second QA journal, 22 entries — 16 corroborated, 6 partly; third QA journal, 21 entries — 7 corroborated, 13 partly, 1 not evidenced; prototype journals — not checkable, because no prototype records were supplied. Details: `REFERENCE_INDEX.md` Part B.

---

## 1. Status of the eight rows at a glance

| # | Row | Subject | What happened at the policy rulings | My recommendation |
|---|---|---|---|---|
| 1 | QAM-17, second paragraph | Standing authority of the QA Executor | REWRITTEN in the Director's words (ruling 15). The journal's wider grant is gone. | CONFIRM. One reading to settle (retest release). |
| 2 | QAM-23, first paragraph | Product changes after certification | REWRITTEN in the Director's words (ruling 16). The "merge uncertified under Director acceptance" route is gone. | CONFIRM. One gap to settle (who assesses, who verifies). |
| 3 | QAM-21, item 5 | Review ZIPs leave the repository at cleanup | No ruling. Unchanged. | CONFIRM, or AMEND with one clarifying clause. |
| 4 | QAM-15 | Only the eight stop types stop a run | No ruling. Unchanged. **A template line conflicts with it.** | AMEND the template line too, or soften the row. Your call. |
| 5 | QA-06, second paragraph | The real-source release gate reaches modules | No ruling. Unchanged. Ruling K-21 supports data-release controls. | CONFIRM. |
| 6 | QA-03 | Technical closure is not business validation | No ruling. Unchanged. Ruling SA-1 uses nearly the same sentence. | CONFIRM. |
| 7 | SFP-01, SFP-02, SFP-03 | Three additions to a constitutional document | No ruling. Unchanged. SFP-02 agrees with ruling K-21. | CONFIRM SFP-02 and SFP-03. SFP-01 is the debatable one. |
| 8 | UIUX-01 | The only change in the design-system tier | No ruling. Unchanged. | CONFIRM as dated field notes, or STRIKE with no side effect. |

---

## 2. The eight original sensitive rows — full review

### Sensitive row 1 — standing authority of the QA Executor

**1. Row ID.** QAM-17, operation A, second paragraph. Intake entry QDB-03 (`IN-2026-12-24-043`).

**2. Canonical document and section.** `03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md`, section 11 "Stops, findings and repairs". New paragraph after line 188.

**3. Exact existing governing wording.**

Line 188, the repair chain:

{{BASE 03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md 188}}

Line 161, what the Executor may already repair alone:

{{BASE 03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md 161}}

Template set, `_templates/QAM/QAM_ENTRY.md` line 73, the retest state:

{{BASE 03_BUILD_METHODOLOGY/_templates/QAM/QAM_ENTRY.md 73}}

**4. Exact originally proposed wording** (from the journal, presented at the first Gate 2 report):

{{LIT QAM17_OLD}}

**5. Exact revised wording** (the Director's ruling 15, its two lists set as sentences):

{{PARA C_QAM_PLAYBOOK.md QAM-17 1 2}}

**6. Practical change.** Today the playbook does not say whether the Executor needs a fresh go-ahead each time it repeats an activity that was already approved. The journal reports one retest that "stopped twice in one morning" over housekeeping matters. With this paragraph, inside a campaign that is already authorized, the Executor retests repaired defects, reruns regression, runs approved checks, restarts its own QA runtime, uses the approved QA credentials and organizes evidence without asking again. It gains nothing new: scope, effects, credentials, Git and adjudication stay exactly where they are.

**7. Existing and proposed authority.**

| | Existing | Proposed |
|---|---|---|
| Starting a retest | Director commits the repair; Executor re-pins and performs Q4 (line 188). The template state `RELEASED FOR Q4` implies a release. | Director still commits the repair. No repeated Director authorization is needed for the retest itself. |
| Repairing QA's own helpers | Executor, inside the authorized lane (line 161) | Unchanged |
| Widening scope, limits or effects | Not the Executor's | Explicitly not permitted |
| Adjudication and certification | QA Lead | Unchanged; "self-certification or QA Lead adjudication" is on the not-permitted list |

**8. Trigger conditions and limitations.** Applies only "within an existing authorized QA campaign", and only to "previously approved activities within their original scope and operating limits". Ten things are excluded by name. It "expires with the campaign or earlier explicit revocation". The journal's two extra powers — fixing QA-only hygiene problems under a grant, and raising one sandbox effects limit once by up to half — are NOT landed.

**9. Conflicts with existing doctrine.**

- **Retest release (a tension, not a contradiction).** The template dispatch table has a state `RELEASED FOR Q4`. The ruling says repeated Director authorization is unnecessary for retests of accepted defects. Recommended reading: the Director's commit of the repair, and the QA Lead's approval of the retest scope, remain; a separate release message for the retest is no longer required inside an authorized campaign. No template state is changed in this run.
- **A tool is named.** "approved Playwright tests" is the Director's wording. The playbook names no other test tool. Kept verbatim. Alternative: "approved browser tests".
- **No conflict** with line 161 (helper repair), with the stop table, or with Row QAM-15: "overriding explicit stop conditions" is on the not-permitted list.

**10. Supporting evidence and sources.** Journal entry QDB-03, whose own status line reads "RULED (18 November, for the rest of that retest; reused in the next round)" — a ruling given for one retest. The second QA journal as a whole: 16 of 22 entries corroborated by the executed records, 6 partly, none contradicted. The Director's ruling 15, verbatim in `GATE2_POLICY_RULINGS_2026-12-24.md`.

**11. My recommendation.** CONFIRM as revised. Keep the Director's word "Playwright".

**12. Unresolved decision for the Director.** Does standing authority remove the separate Director release for each retest (my reading above), or does the `RELEASED FOR Q4` step stay as a Director action? If it stays, one clause is added: "a retest still starts on the Director's release".

---

### Sensitive row 2 — product changes after certification

**1. Row ID.** QAM-23, first paragraph. Intake entry D-17 (`IN-2026-12-24-023`).

**2. Canonical document and section.** `03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md`, section 14 "Cleanup, certification and closeout". New paragraph after line 224.

**3. Exact existing governing wording.**

Line 224:

{{BASE 03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md 224}}

`03_BUILD_METHODOLOGY/RRM_PLAYBOOK.md` line 113 (Director ruling RUL-03):

{{BASE 03_BUILD_METHODOLOGY/RRM_PLAYBOOK.md 113}}

**4. Exact originally proposed wording** (from the journal):

{{LIT QAM23P1_OLD}}

**5. Exact revised wording** (the Director's ruling 16; the first sentence is the journal's):

{{PARA C_QAM_PLAYBOOK.md QAM-23 1 1}}

**6. Practical change.** Today any product change after a certificate goes back through QA, and only documentation-only successors may extend the recorded identity. The journal proposed two routes, one of which let a named functional change merge uncertified under a written Director acceptance. That route is gone. What lands is one narrow exception: a genuinely cosmetic, non-functional change may follow a certificate with targeted checks and the Director's written acceptance, and it is recorded as a different candidate. Every functional change is retested and gets an updated certification disposition.

**7. Existing and proposed authority.**

| | Existing | Proposed |
|---|---|---|
| Changing the product after certification | Returns through QA (RUL-03) | Functional: returns through QA, always. Cosmetic: the narrow exception. |
| Accepting a cosmetic successor | Not provided for | The Director, in writing, after seven requirements are met |
| Waiving QA for a functional change | Not provided for | Expressly refused: "There is no broad Director waiver" |
| Certification | QA Lead | Unchanged |

**8. Trigger conditions and limitations.** Only "genuinely cosmetic, non-functional changes after QA certification". All seven requirements apply together. Nine kinds of change are named as functional and can never use the exception. Proportion works both ways: "A small cosmetic correction must not automatically trigger an entire new QA campaign."

**9. Conflicts with existing doctrine.**

- **RUL-03** says "a product change found at cleanup returns through QA, never buried in cleanup or closeout." The exception is consistent if the "appropriate targeted verification" is done by QA. The ruling does not say who does it.
- **Line 224** says "Verify documentation-only successors before extending the recorded identity." A cosmetic change to the interface is not documentation-only. The revised text handles this by never extending the identity: "Do not represent an uncertified successor as the original QA-certified candidate", and "the subsequent candidate and the permitted difference are recorded accurately".
- **The boundary** between "purely presentational adjustments" and "functional UI behavior" needs judgment. The impact assessment is where that judgment is recorded.

**10. Supporting evidence and sources.** Journal entry D-17. Its own note says the first module "used B for U-1 to U-3", that is, three interface changes merged under a Director acceptance without QA certification; the executed records show that module's certificate as "GATE Q: PASS WITH KNOWN RISK", 16 November 2026. The first build journal as a whole: 11 of 20 corroborated, 7 partly. The Director's ruling 16, verbatim in `GATE2_POLICY_RULINGS_2026-12-24.md`.

**11. My recommendation.** CONFIRM as revised.

**12. Unresolved decision for the Director.** Who performs the impact assessment and the targeted verification? The ruling does not name seats and I have added none. Suggested: the QA Lead confirms the non-functional scope; the QA Executor performs the targeted verification; the Director accepts in writing. If agreed, one sentence is added and marked as ruled.

---

### Sensitive row 3 — review ZIPs leave the repository at cleanup

**1. Row ID.** QAM-21, item 5 of the cleanup list. Intake entry D-16 (`IN-2026-12-24-022`), the cleanup-sequence part.

**2. Canonical document and section.** `03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md`, section 14. New list after line 220. Linked template row: TPL-07b (`QAM_CLEANUP_REPORT.md`).

**3. Exact existing governing wording.**

Line 208 (section 13, review packages):

{{BASE 03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md 208}}

Line 220:

{{BASE 03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md 220}}

**4. Exact originally proposed wording.** Identical to field 5. This row was not changed by the rulings.

**5. Exact revised wording** (the whole row; item 5 is the sensitive line):

{{BLOCK C_QAM_PLAYBOOK.md QAM-21 1}}

**6. Practical change.** Today a review ZIP's canonical home is inside the module's `QAM/HANDOFFS/` folder, and nothing says what happens to it at cleanup. In the field, review ZIPs were committed to Git. With item 5, at cleanup the ZIPs move to a private archive outside the repository, and the repository keeps the receipts: path, count and SHA-256.

**7. Existing and proposed authority.** Existing: "The Lead defines the smallest durable evidence package" (line 220) — a judgment by the QA Lead. Proposed: a fixed rule for one kind of file. Who keeps the private archive is not stated.

**8. Trigger conditions and limitations.** Only at cleanup, after the verdict and before closeout. Only review ZIPs. Receipts stay in the repository, so an archived ZIP can still be proven identical by its hash. Credential deletion (item 2) agrees with live line 218 and with ruling K-13: the QA credential file stays inside the project during the campaign and is deleted at cleanup.

**9. Conflicts with existing doctrine.** Line 208 says "the module copy remains canonical". After cleanup, under item 5, the module copy is no longer there. Line 208 governs the campaign; item 5 governs what remains afterwards. That is my reading, and a reader could miss it. The rest of D-16's sequence is not sensitive. D-16's other rule — the credential file outside repositories — was REJECTED by the Director (ruling K-13) and does not land.

**10. Supporting evidence and sources.** Journal entry D-16, partly corroborated: the executed records show review ZIPs committed to Git in an earlier module; the journal attributes the credential part to an Executor mistake. The Director's standing position for this Hub is that ZIP packages stay outside Git.

**11. My recommendation.** CONFIRM, with one clarifying clause to remove the line 208 tension. Suggested item 5: "Move review ZIPs to a private archive outside the repository, keeping receipts in the repository; from then on the receipt is the record." If you strike item 5, template row TPL-07b is struck with it and items 6 and 7 renumber.

**12. Unresolved decision for the Director.** Where the private archive lives and who keeps it. Suggested: the Director's own storage, named in the cleanup report.

---

### Sensitive row 4 — only the eight stop types stop a run

**1. Row ID.** QAM-15, first paragraph (with Row QAM-01). Intake entries D-01 and D-02 (`IN-2026-12-24-007`, `-008`), QDB-02, QDC-07.

**2. Canonical document and section.** `03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md`, section 11. Three new paragraphs after line 182.

**3. Exact existing governing wording.**

Line 161 (section 10), last sentence is the one narrowed:

{{BASE 03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md 161}}

Lines 171 to 180, the stop table:

{{BASERANGE 03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md 171 180}}

Line 182:

{{BASE 03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md 182}}

Template set, `_templates/QAM/QAM_TEST_PLAN.md` line 47 (section 5, "Stop conditions for execution"):

{{BASE 03_BUILD_METHODOLOGY/_templates/QAM/QAM_TEST_PLAN.md 47}}

**4. Exact originally proposed wording.** Identical to field 5. This row was not changed by the rulings.

**5. Exact revised wording.**

{{BLOCK C_QAM_PLAYBOOK.md QAM-15 1}}

**6. Practical change.** Today a test plan may carry its own stop conditions, and a product failure can stop the run if the plan says so. The journal reports that a QA Lead instruction to "stop on any high-severity finding" contradicted the playbook, caused a stop, and was withdrawn in a process reset. With this row, a product failure of any severity is recorded as a finding, the checks that depend on it are marked BLOCKED, and everything else continues. Only the eight stop types stop work. The Executor takes small mid-run decisions conservatively and logs them for the QA Lead to ratify afterwards.

**7. Existing and proposed authority.**

| | Existing | Proposed |
|---|---|---|
| Adding a stop condition | The plan may ("unless the plan's stop conditions require otherwise") | A plan applies the eight types; it does not add others |
| Mid-run questions | Executor asks the QA Lead | Executor decides conservatively inside the approved plan; the QA Lead ratifies afterwards |
| A stop reply | Not specified | Resolves the one stop and nothing else |

**8. Trigger conditions and limitations.** "Only the affected items unless isolation is impossible." The conservative decision must stay "inside the approved plan". The eight stop types are untouched, and they already cover authority, privacy, environment and evidence. Ruling 15 separately forbids the Executor from "overriding explicit stop conditions".

**9. Conflicts with existing doctrine.**

- **Line 161** ends "unless the plan's stop conditions require otherwise". Not edited; narrowed by this row.
- **A genuine conflict in the template set.** `QAM_TEST_PLAN.md` line 47 invites "Module-specific triggers" and repeats "unless a trigger here says otherwise". If this row lands as written, that template line contradicts the playbook. No template row was drafted for it, because no intake entry names it.
- **Effect limits.** Row QAM-09 (the effects envelope) sets hard limits on live effects. Reaching one is an instance of STOP-AUTHORITY ("Required action exceeds approved mutations, cost, data"), so it remains a stop.

**10. Supporting evidence and sources.** Journal entries D-01 and D-02; the as-issued pack for the second module contains the "QA Lead process reset" record that both cite. QDB-02 and QDC-07 are from the two later QA journals.

**11. My recommendation.** Land the row, and close the template conflict in the same revision with one added template row. Suggested replacement for `QAM_TEST_PLAN.md` line 47: "The `STOP-*` table in `QAM_PLAYBOOK` §11 applies. Module-specific triggers, each named as an instance of one of the eight stop types: `<<…>>`. A product FAIL, of any severity, is recorded as a finding and unaffected checks continue."

**12. Unresolved decision for the Director.** Choose one: (a) land the row and the template amendment above; (b) land the row and leave the template line, accepting the contradiction until the QA Lead's next template review; (c) soften the row so a plan may still add stop conditions with the QA Lead's written reason. I recommend (a).

---

### Sensitive row 5 — the real-source release gate reaches modules

**1. Row ID.** QA-06, second paragraph. Intake entry PDC-11 (`IN-2026-12-24-094`), as a pointer.

**2. Canonical document and section.** `03_BUILD_METHODOLOGY/QA_PLAYBOOK.md`, section 29 "Security, Privacy, and Evidence Handling". New paragraphs after line 1488.

**3. Exact existing governing wording.** Lines 1475 to 1488:

{{BASERANGE 03_BUILD_METHODOLOGY/QA_PLAYBOOK.md 1475 1488}}

**4. Exact originally proposed wording.** Identical to field 5. Not changed by the rulings.

**5. Exact revised wording** (both paragraphs; the second is the sensitive one):

{{BLOCK C_QA_PLAYBOOK.md QA-06 1}}

The gate it points to, from the proposed `PROTOTYPING_PLAYBOOK.md` section 7.3:

{{PBSECTION ### 7.3}}

**6. Practical change.** Today QA doctrine says "synthetic or de-identified test data by default" and has no written gate for the day a real customer file must be analysed. With this paragraph, the same gate applies to a module as to a prototype: no real source is analysed before the Director's written release, the program checks the release and the file's hash before it reads, and no value from the file leaves the private workspace.

**7. Existing and proposed authority.** Existing: real-data targets are "module-specific approvals" (`QAM_PLAYBOOK.md` line 139), with no stated form. Proposed: the Director writes the release file; "The Engineer never creates or edits the release file". No authority moves; the form of the Director's release becomes fixed.

**8. Trigger conditions and limitations.** Only "where a module or a prototype must analyse a real source file". A module that uses synthetic data is unaffected. A release "covers only its stated people, target, data, time and limits".

**9. Conflicts with existing doctrine.** None found. It extends a rule proposed for prototypes to modules, by a pointer. Ruling K-21 says: "Preserve applicable live-operation and data-release controls independently of the lightweight QA model." The project-specific paragraph that follows line 1488 in the live document is not touched.

**10. Supporting evidence and sources.** Journal entry PDC-11, status "RULED for one file … Proposed as the standard"; its rule reads "The six steps of the playbook's section 7.3, in order, for any real source in any prototype or module". The prototype journals could not be checked against executed records: none were supplied.

**11. My recommendation.** CONFIRM. Protected data is the highest-risk area in this campaign, and the gate costs nothing when no real file is used.

**12. Unresolved decision for the Director.** None, unless you prefer the gate to stay prototype-only; then the second paragraph is struck and nothing else changes.

---

### Sensitive row 6 — technical closure is not business validation

**1. Row ID.** QA-03. Intake entry PDC-23 (`IN-2026-12-24-106`); PDC-16 as a pointer.

**2. Canonical document and section.** `03_BUILD_METHODOLOGY/QA_PLAYBOOK.md`, section 11 "Verdict Model". Two new paragraphs after line 663.

**3. Exact existing governing wording.** Lines 653 to 663, the last three verdict definitions:

{{BASERANGE 03_BUILD_METHODOLOGY/QA_PLAYBOOK.md 653 663}}

**4. Exact originally proposed wording.** Identical to field 5. Not changed by the rulings.

**5. Exact revised wording.**

{{BLOCK C_QA_PLAYBOOK.md QA-03 1}}

**6. Practical change.** No verdict is added or removed. Two statements are recorded. First: when the AI seats agree, that proves consistency, not that the business result is right; and the Operator approving what a screen looks like does not prove a calculation. Second: a prototype closes with its own disposition, never with a Gate Q verdict.

**7. Existing and proposed authority.** QA owns the verdict; the Operator accepts meaningful risk. Both unchanged. The row limits what may be claimed from an approval; it gives no one new authority.

**8. Trigger conditions and limitations.** Statements of principle. No procedure is attached here. The procedure that follows from them is the mandatory Director walkthrough (ruling SA-1, Row QAM-S1), which ends with the Director's own sentence: "Technical verification alone does not constitute business validation."

**9. Conflicts with existing doctrine.** None. One point of care: this row says "The Operator's visual approval does not establish calculation correctness", and ruling SA-1 makes a Director walkthrough mandatory. They fit together: the walkthrough is human judgment on behaviour; it is not proof of a calculation. Neither text claims otherwise.

**10. Supporting evidence and sources.** Journal entry PDC-23, which reports the Director's own three statements and asks that they be recorded "in the Factory's QA doctrine". One translation: "pharmacy-domain correctness" became "business-domain correctness". Not checkable against executed records (prototype journal).

**11. My recommendation.** CONFIRM.

**12. Unresolved decision for the Director.** Not for this run: who validates a business calculation when the Director is not the domain expert. The journal raises it; no intake entry answers it. Parked.

---

### Sensitive row 7 — three additions to a constitutional document

**1. Row ID.** SFP-01, SFP-02, SFP-03. Intake entries D-20 (`IN-2026-12-24-026`), PDC-01 (`-084`), PDC-23 (`-106`).

**2. Canonical document and section.** `01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md`: section 2.5 after line 212 (SFP-01); section 2 "Phase Vocabulary" after line 185 (SFP-02); section 2.5 after line 208 (SFP-03). Version 1.4 to 1.5.

**3. Exact existing governing wording.**

Line 212:

{{BASE 01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md 212}}

Line 185:

{{BASE 01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md 185}}

Line 208:

{{BASE 01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md 208}}

**4. Exact originally proposed wording.** Identical to field 5. Not changed by the rulings.

**5. Exact revised wording.**

SFP-01:

{{BLOCK C_SOFTWARE_FACTORY_PLAYBOOK.md SFP-01 1}}

SFP-02:

{{BLOCK C_SOFTWARE_FACTORY_PLAYBOOK.md SFP-02 1}}

SFP-03:

{{BLOCK C_SOFTWARE_FACTORY_PLAYBOOK.md SFP-03 1}}

**6. Practical change.** SFP-01: a working conversation dedicated to one module finishes that module and does not send kickoff prompts for the next one. SFP-02: the constitution now says, in one sentence, what a prototype is and where its rules are. SFP-03: the constitution carries a one-sentence pointer to the principle in sensitive row 6.

**7. Existing and proposed authority.** SFP-01 restricts what the seats in one lab may start; the Director may say otherwise. SFP-02 and SFP-03 change no authority.

**8. Trigger conditions and limitations.** Each is one short paragraph. No list item is renumbered; the citation "section 2.5 item 6" used elsewhere stays valid.

**9. Conflicts with existing doctrine.** None found. Two points of care. (a) "Lab" is the Director's working word; no canonical document defines it today, so SFP-01 adds a one-sentence definition, which is mine. (b) SFP-02 agrees with ruling K-21 ("A prototype is not a standard implementation module. No full QAM. No Gate Q. No Gate D.").

**10. Supporting evidence and sources.** D-20 (first build journal), status "Standing (project practice)"; the entry gives a rule and no evidence line. PDC-01 with Director rulings K-02 and K-21. PDC-23 as in row 6.

**11. My recommendation.** CONFIRM SFP-02 and SFP-03. SFP-01 is a working habit placed in a constitutional document; it lands cleanly, but it is the one row here that could equally live in `ARCHITECT_PLAYBOOK.md`, or not land at all. If SFP-01 and SFP-03 are both struck, the document still changes for SFP-02.

**12. Unresolved decision for the Director.** Is "lab" to become a defined Factory term? If not, strike SFP-01.

---

### Sensitive row 8 — the only change in the design-system tier

**1. Row ID.** UIUX-01. Intake entries T-13 and T-14 (`IN-2026-12-24-039`, `-040`).

**2. Canonical document and section.** `05_DESIGN_SYSTEM/UI_UX_BUILDING_MANUAL.md`, new sub-section 10.9 before the closing line "End of Manual" (line 1800). Version 1.5 to 1.6.

**3. Exact existing governing wording.** There is none on password show and hide. On menus and focus, the manual has these lines (quoted in the wording file): line 439 "- Active link highlighting"; line 1709 "Don't rely solely on hover; provide visible focus states:"; line 1793 "- Rely solely on hover states" (under "Don't").

**4. Exact originally proposed wording.** Identical to field 5. Not changed by the rulings.

**5. Exact revised wording.**

{{BLOCK C_UI_UX_BUILDING_MANUAL.md UIUX-01 1}}

**6. Practical change.** Two dated field notes are added: drive a menu's "current" style from the route, and restore the cursor when a password field is toggled. They are labelled as notes from one project, from engineering proof only.

**7. Existing and proposed authority.** None changes. The notes are not rules.

**8. Trigger conditions and limitations.** The opening paragraph says the notes are "dated field notes, not standing rules", that the changes behind them "were merged under a Director acceptance and were not QA-certified", and that each must be verified against current provider documentation before use.

**9. Conflicts with existing doctrine.** None found. Two tensions noted in the wording file: live button examples fill on hover, while the note says "for menu items, hover is an outline only" (a menu, not a button); and the component registry says not to author a custom login form, so the password note must not be read as leave to fork the kit form.

**10. Supporting evidence and sources.** T-13 and T-14, single observations with engineering proof only. This is the weakest evidence of the eight rows, and the text says so.

**11. My recommendation.** CONFIRM as dated field notes. Striking it has no effect on any other row and removes the whole design-system tier from this campaign.

**12. Unresolved decision for the Director.** Whether observations that were never QA-certified belong in a design-system manual at all, even when labelled.

---

## 3. Additional sensitive rows introduced by this revision

These rows did not exist, or read differently, at the first Gate 2 report. They touch authority, certification, Git or deployment, so they are listed for your review too.

### Additional row A — Git authority for Hub synchronization (new Row DEP-02)

**1. Row ID.** DEP-02. No intake entry; Director ruling K-14.

**2. Canonical document and section.** `03_BUILD_METHODOLOGY/DEPLOYMENT_PLAYBOOK.md`, section 3 matrix, line 38.

**3. Exact existing governing wording.**

{{BASE 03_BUILD_METHODOLOGY/DEPLOYMENT_PLAYBOOK.md 38}}

**4. Exact originally proposed wording.** None. At the first Gate 2 report this line was recorded as drift and left alone, pending decision K-14.

**5. Exact revised wording** (replaces the whole table row):

{{BLOCK C_DEPLOYMENT_PLAYBOOK.md DEP-02 1}}

**6. Practical change.** The live row assigned the Hub's Git work to the Director for the October synchronization and said historical exceptions did not override it. The Director has now ruled that the designated Sync Engineer does this work under the sync skill. The row is brought in line.

**7. Existing and proposed authority.** Existing: Director-only Git mutations in the Hub "for this sync". Proposed: the Sync Engineer prepares the branch, stages, commits and publishes the approved branch after Gate 4; "The Director exclusively creates the pull request and performs the merge"; "No agent pushes directly to `main`".

**8. Trigger conditions and limitations.** Hub only. "This exception must never be generalized to application engineering or QA execution." The seven application rows above it are untouched: every Git mutation in an application repository stays with the Director.

**9. Conflicts with existing doctrine.** The live row itself, which this replaces. `RRM_PLAYBOOK.md` line 89 already says the Hub's Git rules "are separate (`DEPLOYMENT_PLAYBOOK.md` §3)" — consistent.

**10. Supporting evidence and sources.** Director ruling K-14, parts A and B, verbatim in `GATE2_POLICY_RULINGS_2026-12-24.md`. The sync skill's standing ruling of 2026-08-05.

**11. My recommendation.** CONFIRM.

**12. Unresolved decision for the Director.** The status cell cites "Director ruling K-14, 2026-12-24", a campaign decision ID. If the Director prefers a number in the Hub's own series (after RUL-15), it is changed before the freeze.

### Additional row B — the alternative deployment procedure (Row QAM-23, second paragraph; Row DEP-01 pointer)

**1. Row ID.** QAM-23, second paragraph. Intake entry QDC-13 (`IN-2026-12-24-075`); Director ruling K-15.

**2. Canonical document and section.** `03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md`, section 14, after line 224. Pointer in `DEPLOYMENT_PLAYBOOK.md` new section 5.5.

**3. Exact existing governing wording.** `QAM_PLAYBOOK.md` line 224 and `RRM_PLAYBOOK.md` line 113, both quoted in sensitive row 2. And `DEPLOYMENT_PLAYBOOK.md` line 63 (Director ruling RUL-10):

{{BASE 03_BUILD_METHODOLOGY/DEPLOYMENT_PLAYBOOK.md 63}}

**4. Exact originally proposed wording** (first Gate 2 report):

{{LIT QAM23P2_OLD}}

**5. Exact revised wording.**

{{PARA C_QAM_PLAYBOOK.md QAM-23 1 2}}

**6. to 9. Practical change, authority, limits and conflicts.** The Director asked for a precise reconciliation with RUL-03 and RUL-10. It is reproduced here in full from the map:

{{KSECTION ### K.2}}

**10. Supporting evidence and sources.** Journal entry QDC-13, marked RULED in its journal; the executed records show the amendment it cites was written by the proposing seat. That finding was put to the Director, who approved both procedures with eight mandatory conditions (ruling K-15).

**11. My recommendation.** CONFIRM.

**12. Unresolved decision for the Director.** None. One point for your eye: where reaching the deployment source means the certified commits arrive on `main` before the records commit, the alternative moves RUL-03's merge step ahead of its records step, for the product bytes only. The ruling authorizes it; the eighth condition keeps the release open until the records are complete.

### Additional row C — the mandatory Director walkthrough (Row QAM-S1)

**1. Row ID.** QAM-S1 (`IN-2026-12-24-110`). Source: decision candidate DC-001 in the executed campaign journal of the final module; Director ruling SA-1.

**2. Canonical document and section.** `03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md`, section 10, after line 165. Template rows TPL-11a and TPL-11b (section 4 of this document).

**3. Exact existing governing wording.**

{{BASE 03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md 165}}

**4. Exact originally proposed wording.** The same paragraph, ending at "No shot is added." It was presented as a proposal (Scope Amendment 01), not as a landing row.

**5. Exact revised wording.**

{{BLOCK Q_SCOPE_AMENDMENT_01.md QAM-S1 1}}

**6. Practical change.** Today human checks are optional: "Human judgment remains available." With this row, every module's QA includes a planned, bounded walkthrough by the Director inside Q2, before certification, on instructions QA prepares, with what the Director actually saw written down.

**7. Existing and proposed authority.** "The QA Lead retains certification authority." The QA Lead bounds the Director's effort and selects the checks. The Director observes and records a disposition of the walkthrough; that is not a verdict. Gate D stays separate.

**8. Trigger conditions and limitations.** Every new QAM. Risk-based and bounded. "No shot is added." An incomplete required check stays BLOCKED or PENDING.

**9. Conflicts with existing doctrine.** None. It is stricter than the locked standing requirement SR-10 and does not contradict it; SR-10 is not edited.

**10. Supporting evidence and sources.** DC-001, the Architect's own proposed wording, read directly in the executed records (file hash in `REFERENCE_INDEX.md` Part B4); module ruling AM-17. Director ruling SA-1.

**11. My recommendation.** CONFIRM. Sentences 1 to 7 are your own wording, unchanged.

**12. Unresolved decision for the Director.** None.

### Additional row D — mandatory regression (Rows QAM-R1 to QAM-R6 and pointers)

**1. Row ID.** QAM-R1 … QAM-R6, QA-07, TEST-02, ENG-03, ARCH-03, RRM-06, TPL-12a … TPL-12f, three new template files (`IN-2026-12-24-111`). Director override SA-2.

**2. to 5.** The complete doctrine, with every row's placement, anchor and exact wording, is section 4 of this document. The three templates are section 5.

**6. Practical change.** Today a module's regression duty is one row in the test plan and an evidence folder. With these rows, every QAM has a regression folder with a plan, a coverage matrix and a results record; required regression is finished before Gate Q; and a new unresolved regression blocks certification.

**7. Existing and proposed authority.** "The application owns its durable automated tests. The QAM owns the regression plan, coverage mapping, execution evidence and certification disposition." The Executor drafts; the QA Lead approves and records the final regression disposition. No authority moves between seats.

**8. Trigger conditions and limitations.** Every QAM. "Do not duplicate the application's entire automated test suite inside each QAM." "A new project with no existing suite must still document its baseline and applicable coverage." No Regression Playbook is created.

**9. Conflicts with existing doctrine.** None. It puts `QA_PLAYBOOK.md` section 19 into practice and repeats none of its ten rules. The locked SR-11 is consistent and untouched.

**10. Supporting evidence and sources.** Director ruling SA-2 (override of my recommendation to defer). DC-002, your own proposed wording, reconciled line by line in section 4. Live regression references verified at the baseline before drafting.

**11. My recommendation.** CONFIRM. Four sentences are yours (marked `REF`).

**12. Unresolved decision for the Director.** None.

### Additional row E — rehearsal of Git commands (Row ENG-01, closing sentence)

**1. Row ID.** ENG-01, closing sentence. Intake entry D-07; Director ruling K-17.

**2. Canonical document and section.** `02_PIPELINE_AGENTS/ENGINEER_PLAYBOOK.md`, section 17, in the block after line 1385.

**3. Exact existing governing wording.** `03_BUILD_METHODOLOGY/RRM_PLAYBOOK.md` line 85:

{{BASE 03_BUILD_METHODOLOGY/RRM_PLAYBOOK.md 85}}

**4. Exact originally proposed wording.**

{{LIT ENG01_OLD}}

**5. Exact revised wording.**

{{LIT ENG01_NEW}}

**6. to 9.** The journal asks the Engineer to rehearse the commit kit. Live doctrine makes the Engineer read-only in Git. The Director resolved it: rehearsal is allowed only in disposable, isolated clones and must not touch the real repository or its remotes. No conflict remains.

**10. Sources.** D-07; ruling K-17.

**11. My recommendation.** CONFIRM.

**12. Unresolved decision for the Director.** None.

### Additional row F — optional direct QA Lead routing (Row QAM-02)

Ruled at Gate 1 (K-04: "Preserve default routing with explicitly activated direct QA Lead routing"). It is listed because it concerns your seat. Exact wording:

{{BLOCK C_QAM_PLAYBOOK.md QAM-02 1}}

The default chain in line 188 is not edited. The option is per module, starts after Q2 adjudication, and keeps you copied. Evidence narrowed it: the journals said "after Q1"; the executed rulings log says "After Q2 adjudication" and "for `ABM007_FINAL` only". **Recommendation:** CONFIRM. **Unresolved:** none.

### Additional row G — the authority label of the template set (Row TPL-R4) and the prototyping playbook's opening (ruling K-21)

**Template label.** Ruling K-18: "Director approval must not be represented as independent QA Lead acceptance. Do not claim QA Lead review until that review actually occurs." The label on all 28 files of set v0.4 will read:

~~~~
TEMPLATE SET v0.4 — SET v0.3 ACCEPTED BY THE QA LEAD WITH EXACT AMENDMENTS (2026-10-14), AMENDMENTS ARCHITECT-VERIFIED; v0.4 ADDITIONS APPROVED BY THE DIRECTOR AT GATE 2 OF DOCSET SYNC SYNC_2026-12-24, NOT REVIEWED BY THE QA LEAD; INSTALLED BY DOCSET SYNC.
~~~~

**Prototyping playbook, section 1** (new canonical document, version 1.0, Active). Ruling K-21: "No full QAM. No Gate Q. No Gate D.", with an explicit list of what the lightweight verification includes. The section now reads:

{{PBSECTION ## 1.}}

**Recommendation:** CONFIRM both. **Unresolved:** none.

---

## 4. The proposed regression doctrine, in full

This section reproduces the regression wording file exactly. Text between the fence lines is the exact text that would land.

{{INLINE UPDATE_MAP_WORDING/C_REGRESSION.md}}

---

## 5. The three regression templates, complete

Each lands under `03_BUILD_METHODOLOGY/_templates/QAM/REGRESSION/`. `<EXECUTION-DATE>` is filled in on the day of execution.

### 5.1 `REGRESSION_PLAN.md`

{{FILE PROPOSED_CONTENT/03_BUILD_METHODOLOGY/_templates/QAM/REGRESSION/REGRESSION_PLAN.md}}

### 5.2 `REGRESSION_MATRIX.md`

{{FILE PROPOSED_CONTENT/03_BUILD_METHODOLOGY/_templates/QAM/REGRESSION/REGRESSION_MATRIX.md}}

### 5.3 `REGRESSION_RESULTS.md`

{{FILE PROPOSED_CONTENT/03_BUILD_METHODOLOGY/_templates/QAM/REGRESSION/REGRESSION_RESULTS.md}}

---

## 6. Reply form

Copy this block, fill it in, and return it to the Director.

```bash
# JARVIS — GATE 2 SENSITIVE ROWS REVIEW — REPLY
# Run: SYNC_2026-12-24_cyber-pharma-field-learnings
# For each line write CONFIRM, AMEND (then the exact replacement words), or STRIKE.

# Sensitive row 1  QAM-17 second paragraph (standing QA Executor authority):
# Sensitive row 2  QAM-23 first paragraph (post-certification changes):
# Sensitive row 3  QAM-21 item 5 (review ZIPs leave the repository):
# Sensitive row 4  QAM-15 (only the eight stop types stop a run) - choose a, b or c:
# Sensitive row 5  QA-06 second paragraph (release gate reaches modules):
# Sensitive row 6  QA-03 (technical closure is not business validation):
# Sensitive row 7  SFP-01:            SFP-02:            SFP-03:
# Sensitive row 8  UIUX-01 (design-system field notes):

# Additional A  DEP-02 (Hub Git authority row):
# Additional B  QAM-23 second paragraph (alternative deployment procedure):
# Additional C  QAM-S1 (mandatory Director walkthrough):
# Additional D  Regression rows and the three templates:
# Additional E  ENG-01 closing sentence (rehearsal in isolated clones):
# Additional F  QAM-02 (optional direct QA Lead routing):
# Additional G  Template label; prototyping playbook section 1:

# Open readings (answer or leave to the Director):
#  1. Does standing authority remove the separate Director release for each retest?
#  2. Who performs the impact assessment and targeted verification for a cosmetic change?
#  3. Where does the private archive for review ZIPs live, and who keeps it?
#  4. Keep the word "Playwright", or use "approved browser tests"?
#  5. Keep campaign ruling IDs (K-14, K-20) in the Deployment rows, or assign RUL numbers?

# Anything else the Architect wants changed before the Director approves the map:
```

**End of review document.**
