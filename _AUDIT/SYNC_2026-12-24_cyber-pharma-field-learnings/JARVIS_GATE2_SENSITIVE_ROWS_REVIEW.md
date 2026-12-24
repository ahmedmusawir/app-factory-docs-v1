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

~~~~
For a genuine product defect: Lead disposition → Architect ruling/bounded repair instruction → Engineer repairs approved paths on the QA line → Director commits → Executor re-pins and performs Q4. Retest covers the repair diff, affected ACs and the full required regression suite. Carry forward only evidence whose applicability is demonstrated and whose original SHA/attempt remains visible. Live validation that the governing policy reserves for the final repaired candidate runs on that candidate. Preserve all prior attempts.
~~~~

Line 161, what the Executor may already repair alone:

~~~~
Maintain one coherent run. Repair disposable QA helpers within the authorized lane, preserving the failed attempt and verifying the corrected instrument. Never weaken assertions, add hidden retries, skip tests, or change product code to obtain green. An isolated product FAIL is recorded and unaffected checks continue unless the plan's stop conditions require otherwise.
~~~~

Template set, `_templates/QAM/QAM_ENTRY.md` line 73, the retest state:

~~~~
| `RELEASED FOR Q4` | QA Executor | Verify, in order: the repaired candidate's identity against the Director's commit receipt; the QA Lead's retest-scope approval in `QAM_APPROVAL.md` §4 and the matching scope in `QAM_TEST_PLAN.md` §7; the Director's release reference. Then re-pin, run the Q4 scope (repair diff + affected ACs + full required regression suite), build the Q4 package, record `Q4 COMPLETE — AWAITING ADJUDICATION`. |
~~~~

**4. Exact originally proposed wording** (from the journal, presented at the first Gate 2 report):

~~~~
**Standing authority during a retest.** At release of a retest the QA Lead may grant, with the Director's approval: (a) QA-instrument and file-hygiene problems on QA-only test material are fixed, recorded and reported at the end; (b) any sandbox effects limit may be raised once by up to half its value, recorded with before, after and why. Hard lines that still stop the run: any real-money effect; any write outside the approved QA target and the provider sandbox; any change to product code, the candidate or the contract; a secret that is not QA-only test material leaving the machine; evidence that cannot be saved with integrity; no sign-in at all.
~~~~

**5. Exact revised wording** (the Director's ruling 15, its two lists set as sentences):

~~~~
**Standing authority of the QA Executor.** Within an existing authorized QA campaign, the QA Executor may autonomously: retest accepted defects following repairs; run required regression suites; execute approved automated and manual checks; run approved Playwright tests; restart the isolated QA runtime; use approved QA credentials; and collect and organize QA evidence. Repeated Director authorization is unnecessary for these previously approved activities within their original scope and operating limits. Standing authority does not permit: application implementation changes; unauthorized application repository Git mutations; expansion of the approved test scope; production access; new external side effects; unapproved financial transactions; changes to Director or Engineer runtimes; bypassing credential or data restrictions; overriding explicit stop conditions; or self-certification or QA Lead adjudication. Standing authority expires with the campaign or earlier explicit revocation.
~~~~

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

~~~~
Release to Architect closeout requires the accepted product verdict, required cleanup, durable records committed and the governed clean-tree condition. The Architect then directs bounded Engineer closeout; the Director commits, merges and pushes. Verify documentation-only successors before extending the recorded identity. Gate Q does not certify a deployed revision; Gate D is separately scoped and authorized when required.
~~~~

`03_BUILD_METHODOLOGY/RRM_PLAYBOOK.md` line 113 (Director ruling RUL-03):

~~~~
**Sequence for every module with a `QAM/` (Director ruling RUL-03; `QAM_PLAYBOOK.md` §14):** accepted product verdict (QA Lead) → required cleanup under QA Lead authority, with records (credential and temporary auth-state hygiene; closing owned QA processes and browser contexts; authorized removal of disposable execution debris; retention of durable evidence, required attempts and useful helpers) → durable records committed (Director) → Architect closeout instruction → bounded Engineer closeout → Director merge of `qa/<module-branch>` into `main`. Product Gate Q, cleanup acceptance and Gate D remain separate claims. Verify that cleanup changed no product, test, configuration or contract bytes; a product change found at cleanup returns through QA, never buried in cleanup or closeout.
~~~~

**4. Exact originally proposed wording** (from the journal):

~~~~
A certificate covers its exact candidate only. A product change after certification goes one of two ways: (A) merge the certified bytes, and the change follows as a separate follow-up with a short independent check; or (B) the change merges with the module under a written Director acceptance that names the changes and commits, and states that they are not QA-certified. The closeout records which route was used. The QA Lead recommends; the Director decides.
~~~~

**5. Exact revised wording** (the Director's ruling 16; the first sentence is the journal's):

~~~~
A certificate covers its exact candidate only. Do not represent an uncertified successor as the original QA-certified candidate. There is one narrow exception, for genuinely cosmetic, non-functional changes after QA certification — for example typographical corrections, purely presentational adjustments and non-functional documentation corrections. It requires all of these: the exact change is identified and recorded; an impact assessment confirms non-functional scope; appropriate targeted verification is completed; accessibility, usability and layout implications are considered where applicable; explicit written Director acceptance; the original certified candidate remains identifiable; and the subsequent candidate and the permitted difference are recorded accurately. Functional changes require appropriate QA retesting and an updated certification disposition. This includes changes affecting business logic, authentication and authorization, payments, data handling, database behavior, infrastructure, security, functional UI behavior, and configuration affecting runtime behavior. There is no broad Director waiver permitting arbitrary functional changes to bypass QA. A small cosmetic correction must not automatically trigger an entire new QA campaign: apply proportional verification.
~~~~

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

~~~~
Canonical destination: `QAM/HANDOFFS/<MODULE>_<PHASE>_REVIEW_<ATTEMPT>.zip`. Return its absolute upload path, count, SHA-256 and exact decision requested. A byte-identical convenience copy in the Director's Downloads folder is allowed when requested; the module copy remains canonical. Never nest previous ZIPs by default.
~~~~

Line 220:

~~~~
The Lead defines the smallest durable evidence package sufficient for certification, reproduction and audit. Retain failed attempts and useful helpers when justified; remove disposable generated debris. Record precise paths and exclusions. Check current state before cleanup: already absent is verified absent, not newly deleted. Protected recovery/session files require their own authority.
~~~~

**4. Exact originally proposed wording.** Identical to field 5. This row was not changed by the rulings.

**5. Exact revised wording** (the whole row; item 5 is the sensitive line):

~~~~
Cleanup runs after the verdict and before closeout, in this order:

1. Scan every retained file and ZIP for credential values, while the source still exists.
2. Delete the QA credential file.
3. Close owned browsers and processes.
4. Remove disposable debris; keep evidence, helpers and receipts.
5. Move review ZIPs to a private archive outside the repository, keeping receipts in the repository.
6. List every retained fixture and provider object by ID.
7. Prove the cleanup changed only QA paths.

The Executor prepares the records commit kit for the Director (`ENGINEER_PLAYBOOK.md` §17). The cleanup report lists residue by object type with the reason. Every provider object QA created carries the run identifier from creation (§8), including secondary objects such as payment methods and simulated clocks. Ownership is never inferred from a general tag.

When a live journey leaves a real broken state, QA does not clean it up or repair it by hand. It is retained by ID. After the repair, the product's own operator recovery path is exercised on it, with read-only provenance checks first and an idempotent rerun after.
~~~~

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

~~~~
Maintain one coherent run. Repair disposable QA helpers within the authorized lane, preserving the failed attempt and verifying the corrected instrument. Never weaken assertions, add hidden retries, skip tests, or change product code to obtain green. An isolated product FAIL is recorded and unaffected checks continue unless the plan's stop conditions require otherwise.
~~~~

Lines 171 to 180, the stop table:

~~~~
| Stop | Trigger |
|---|---|
| STOP-IDENTITY | Wrong branch/candidate, unexpected product change or HEAD moved |
| STOP-CONTRACT | Grading depends on unresolved conflicting requirements or authority |
| STOP-ENV | Required target/data/tool/service unavailable or target mismatch |
| STOP-AUTH | Missing/invalid permitted credentials, unexpected identity, or auth outside authorization |
| STOP-AUTHORITY | Required action exceeds approved mutations, cost, data, Git or write-lane scope |
| STOP-INSTRUMENT | Measurement/helper control is untrustworthy; evidence cannot establish the claim |
| STOP-EVIDENCE | Evidence cannot be saved or exported with integrity |
| STOP-PRIVACY | Secret/protected-data exposure or unsafe retained artifact |
~~~~

Line 182:

~~~~
Do not use a stop as a reason to hide completed evidence. Supply a safe partial package when possible; withhold unsafe exports. Resume from preserved state after resolution rather than silently repeating the campaign.
~~~~

Template set, `_templates/QAM/QAM_TEST_PLAN.md` line 47 (section 5, "Stop conditions for execution"):

~~~~
The `STOP-*` table in `QAM_PLAYBOOK` §11 applies. Module-specific triggers: `<<…>>`. An isolated product FAIL is recorded and unaffected checks continue unless a trigger here says otherwise.
~~~~

**4. Exact originally proposed wording.** Identical to field 5. This row was not changed by the rulings.

**5. Exact revised wording.**

~~~~
A product failure, of any severity, is a finding: record it, mark dependent checks BLOCKED with the finding ID, and continue all unaffected work. Only the eight stop types above stop work, and only the affected items unless isolation is impossible. A decision the Executor would otherwise ask the Lead for mid-run is taken conservatively inside the approved plan and logged as a Lead-review item for ratification. Example: an authority boundary — a fixture script that would touch real identities — blocks that item, not the run.

A stop record names one stop type and the one thing needed to resume. The QA Lead's reply resolves that and nothing else. Findings in a partial package are acknowledged as received, not classified.

A declined check is recorded as BLOCKED with the Executor's reason. The QA Lead may clarify once. After a second refusal the QA Lead plans other evidence or carries the question as an open risk, and does not reword the request to get it through.
~~~~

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

~~~~
For sensitive systems:

- synthetic or de-identified test data by default,
- never paste secrets into reports,
- redact tokens,
- redact emails where required,
- redact patient data,
- avoid PHI screenshots,
- verify audit logging without exposing protected content,
- store QA artifacts only in approved locations,
- test least privilege,
- test negative access,
- verify service-role credentials never reach browser code,
- treat unexpected cross-tenant access as Critical until disproven.
~~~~

**4. Exact originally proposed wording.** Identical to field 5. Not changed by the rulings.

**5. Exact revised wording** (both paragraphs; the second is the sensitive one):

~~~~
For any link that carries a secret: QA counts occurrences in every log the request passes through, in both run modes, using a sink that stores no secret. The release record names each place it can land. Before real customer data, the hosting platform's logs and anything connected to them are checked.

Where a module or a prototype must analyse a real source file, the release gate in `PROTOTYPING_PLAYBOOK.md` applies: no real source is analysed before its written release, and no value from it leaves the private workspace.
~~~~

The gate it points to, from the proposed `PROTOTYPING_PLAYBOOK.md` section 7.3:

~~~~
### 7.3 The release gate for a real source

No real source is analysed until all of these are done, in this order:

1. **Source confirmation**, or a written Director exception bound to the exact file by SHA-256. An exception is recorded as an exception, never as a confirmation nobody gave.
2. **Private placement**: the file sits in a private scratch folder outside every repository, under its original name. Never copied, moved, renamed or edited.
3. **A counts-only privacy scan** by a program. Nobody looks at the file. The scan reports counts and line numbers, never values. If a privacy scan is required, authorize that limited read separately.
4. **The Director reviews** the flagged lines himself.
5. **A written release** by the Director, in a file that carries the SHA-256.
6. **The program enforces it.** Every program that reads the source checks the release file and the file's hash first, and refuses with a fixed message otherwise. The refusal is demonstrated on stand-ins.

The Engineer never creates or edits the release file; the Director writes it. A transfer, manual inspection or prior approval for a different file confers no broader permission. If access happened early, stop affected work, record the deviation and assess exposure. Never backdate permission.
~~~~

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

~~~~
Use sparingly.

Requires explicit Operator acceptance when the risk is meaningful.

## FAIL

An acceptance criterion fails, a regression is introduced, or a release-blocking defect exists.

## BLOCKED

QA cannot issue a verdict because required evidence, access, setup, data, credentials, decisions, or environments are unavailable.
~~~~

**4. Exact originally proposed wording.** Identical to field 5. Not changed by the rulings.

**5. Exact revised wording.**

~~~~
**Technical closure is not business validation.** Agreement between AI seats does not establish business-domain correctness. The Operator's visual approval does not establish calculation correctness. Disagreements are not settled by majority. Technical closure and business validation are separate statuses.

**Prototype results are not verdicts.** A prototype is verified against its contract and closes with the separate disposition set in `PROTOTYPING_PLAYBOOK.md`. A prototype disposition is never a Gate Q verdict, and PARTIAL is not a verdict in this model.
~~~~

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

~~~~
The Director commits and pushes the completed engineering candidate on the numbered product branch, then creates `qa/<module-branch>` at that exact commit. Engineer performs approved repairs and QA Executor independently tests on that same QA branch, with separate writable lanes and one active writer during repair or measurement. The QA branch continues to final integration; do not transfer work back or abandon it as the normal workflow. After the QA Lead’s verdict and required cleanup, the Architect issues closeout instructions, Engineer performs bounded closeout, and the Director performs final commits, merge and push. Preserve product, execution, evidence and closeout identities separately.
~~~~

Line 185:

~~~~
> **Phase 0 — Recon precedes everything:** no Phase 1 planning until the target repo is ground-truthed per `RECON_QUESTIONNAIRE.md` and the Recon Report is consumed (see APP_FACTORY_BLUEPRINT, Phase 0).
~~~~

Line 208:

~~~~
6. **Gate Q is mandatory for all code-bearing modules.** Only documentation-only / non-runtime changes may receive a recorded Operator QA waiver.
~~~~

**4. Exact originally proposed wording.** Identical to field 5. Not changed by the rulings.

**5. Exact revised wording.**

SFP-01:

~~~~
**One lab per module.** A lab is one working conversation or workspace dedicated to one module. A lab works its own module to closeout. Preparing the next module happens in the next module's lab unless the Director says otherwise. Early QA requirements for the next module may be written down and handed over, but no kickoff prompts are sent from the current lab.
~~~~

SFP-02:

~~~~
> **Prototypes precede the phase that consumes them:** a prototype answers one question with evidence before a build module depends on the answer; it is not a module, and it is verified against its contract without full QAM certification (see `PROTOTYPING_PLAYBOOK.md`).
~~~~

SFP-03:

~~~~
Agreement between AI seats does not establish business-domain correctness; technical closure and business validation are separate statuses (full rule: `QA_PLAYBOOK.md` §11).
~~~~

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

~~~~
### 10.9 Field Notes — Menu Highlight and Password Show/Hide (November 2026)

These are dated field notes, not standing rules. Recorded November 2026 (APBM-007A), on one project, from engineering proof only; the changes behind them were merged under a Director acceptance and were not QA-certified. The instruction sentences record the practice that project adopted. Verify each note against current provider documentation (here, the component library's and the browser's) before relying on it.

**Menu highlight.** A menu component's internal selection state follows the mouse and keyboard and survives navigation. Drive the "current" style from the route. For menu items, hover is an outline only. Keep a visible keyboard focus ring.

**Password show/hide.** Chrome moves the cursor to the start when an input's type is toggled, so restore the selection range. The toggle is `type="button"` with `aria-pressed` and a changing label.

---
~~~~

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

~~~~
| Doctrine Hub synchronization (`app-factory-docs-v1`) | Run branch, commits and the one authorized push inside the Hub only | Director-only Git mutations for this sync (RUL-15); read-only Git inspection is allowed. Historical Hub exceptions do not override this assignment | RULED (Operator ruling 2026-08-05, reconfirmed 2026-09-14; cited, not restated) |
~~~~

**4. Exact originally proposed wording.** None. At the first Gate 2 report this line was recorded as drift and left alone, pending decision K-14.

**5. Exact revised wording** (replaces the whole table row):

~~~~
| Doctrine Hub synchronization (`app-factory-docs-v1`) | Branch preparation, staging, commits and approved branch publication inside the Hub only; publication remains subject to Gate 4 approval | The designated Sync Engineer, performing the Git operations authorized by the governing sync skill. The Director exclusively creates the pull request and performs the merge. No agent pushes directly to `main`. This exception must never be generalized to application engineering or QA execution | RULED (Operator ruling 2026-08-05, reconfirmed 2026-09-14; Director ruling K-14, 2026-12-24, which ends the Director-only assignment made for the October 2026 synchronization under RUL-15) |
~~~~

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

~~~~
RUL-10 (2026-10-16) approves the common requirements below, without granting new deployment authority: Record the identity chain repository → commit → build or image → deployed revision → environment → route/domain as applicable. Preserve the tested-product equivalence check through documentation-only successors (proved from the complete diff, not from a commit message). Do not generalize "redeploy runs the last phase only" without checking changed configuration, secrets, permissions, migrations and deployment prerequisites. A traffic rollback plus Git revert does not restore data or external effects; every deployment names a rollback or recovery plan suited to the changed surfaces, its operator and its evidence.
~~~~

**4. Exact originally proposed wording** (first Gate 2 report):

~~~~
Where the certified candidate is deployed before closeout, the deployed build must be provably the certified product. There are two recorded ways. Either the durable records are committed first and the documentation-only successor is proved from the complete diff (`DEPLOYMENT_PLAYBOOK.md` §5); or exactly the certified commits are deployed and the durable records are committed once, after deployed verification, behind a path guard that refuses any path outside the records folders, with a diff proving that no product file differs from the certified commit. The certificate's conditions say which way is used.
~~~~

**5. Exact revised wording.**

~~~~
Where deployment comes before closeout, two procedures are permitted. The existing procedure commits the durable records first and proves the documentation-only successor from the complete diff (`DEPLOYMENT_PLAYBOOK.md` §5). The alternative procedure deploys the exact certified commits before the permitted post-deployment records are completed. It is flexibility in record-completion timing, not permission to bypass QA, release controls, security requirements or Director authority. Its conditions are mandatory: the exact QA-certified deployment candidate; the required pre-deployment approvals; the Director's deployment authorization; the required pre-deployment checks; deployment identity and target established before deployment; traceability preserved throughout; outstanding deployment records completed immediately after deployment; and no release declared fully closed until its required records are complete. Under the alternative the records are committed once, behind a path guard that refuses any path outside the records folders, with a diff proving that no product file differs from the certified commit. The certificate's conditions say which procedure is used.
~~~~

**6. to 9. Practical change, authority, limits and conflicts.** The Director asked for a precise reconciliation with RUL-03 and RUL-10. It is reproduced here in full from the map:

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

**10. Supporting evidence and sources.** Journal entry QDC-13, marked RULED in its journal; the executed records show the amendment it cites was written by the proposing seat. That finding was put to the Director, who approved both procedures with eight mandatory conditions (ruling K-15).

**11. My recommendation.** CONFIRM.

**12. Unresolved decision for the Director.** None. One point for your eye: where reaching the deployment source means the certified commits arrive on `main` before the records commit, the alternative moves RUL-03's merge step ahead of its records step, for the product bytes only. The ruling authorizes it; the eighth condition keeps the release open until the records are complete.

### Additional row C — the mandatory Director walkthrough (Row QAM-S1)

**1. Row ID.** QAM-S1 (`IN-2026-12-24-110`). Source: decision candidate DC-001 in the executed campaign journal of the final module; Director ruling SA-1.

**2. Canonical document and section.** `03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md`, section 10, after line 165. Template rows TPL-11a and TPL-11b (section 4 of this document).

**3. Exact existing governing wording.**

~~~~
Human judgment remains available. Automate repetitive role/tab/filter/viewport/theme coverage where feasible. Declare required human checks beforehand and group independent ones near the end. If authentication, MFA or a required decision is a prerequisite, request it when needed; never fake an unattended run. Count those touches accurately.
~~~~

**4. Exact originally proposed wording.** The same paragraph, ending at "No shot is added." It was presented as a proposal (Scope Amendment 01), not as a landing row.

**5. Exact revised wording.**

~~~~
**A human walkthrough is part of every QAM.** Every new QAM shall include a QA Lead-approved, risk-based human walkthrough within Q2 before product certification. The QA Lead shall bound the Director's effort, select checks requiring human judgment, and define actions, expected results, fixtures, permitted effects and sanitized evidence. Independent automated findings and human findings shall enter one adjudicated register and consolidated repair/retest cycle. Required human checks left incomplete shall remain BLOCKED or PENDING and shall not be represented as passed. The QA Lead retains certification authority. Gate D remains separately scoped verification of actual deployed revisions and external configuration. Automated fixture authentication shall not be represented as proof of the normal login, email or handoff paths. No shot is added. The walkthrough runs on QA-prepared instructions with expected results. Its record holds the Director's actual observations, the classification of each finding, its repair and retest routing, and the Director's recorded disposition. It is completed before final certification and closure. Technical verification alone does not constitute business validation.
~~~~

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

~~~~
The Director starts from the approved current `main` baseline under project Git discipline. The Engineer performs Plan Mode inspection and reports conflicts before writes; the Director approves the plan and checkpoint progression; the Engineer implements only allowed work, verifies it, and logs changes, commands, outcomes, limitations and affected ACs. The Engineer may inspect Git read-only; the Director performs every Git mutation. Existing context-specific cloud restrictions remain in force; this document grants no new cloud permission.
~~~~

**4. Exact originally proposed wording.**

~~~~
The kit changes no Git authority: the Engineer prepares and rehearses it, and Git mutations in the project's repositories remain with the Director (`DEPLOYMENT_PLAYBOOK.md` §3).
~~~~

**5. Exact revised wording.**

~~~~
The kit changes no Git authority. The Engineer may rehearse and verify the proposed Git commands in disposable, isolated clones; such rehearsals must not mutate the real application repository or its remotes. Git mutations in the real application repository remain Director-only (`DEPLOYMENT_PLAYBOOK.md` §3).
~~~~

**6. to 9.** The journal asks the Engineer to rehearse the commit kit. Live doctrine makes the Engineer read-only in Git. The Director resolved it: rehearsal is allowed only in disposable, isolated clones and must not touch the real repository or its remotes. No conflict remains.

**10. Sources.** D-07; ruling K-17.

**11. My recommendation.** CONFIRM.

**12. Unresolved decision for the Director.** None.

### Additional row F — optional direct QA Lead routing (Row QAM-02)

Ruled at Gate 1 (K-04: "Preserve default routing with explicitly activated direct QA Lead routing"). It is listed because it concerns your seat. Exact wording:

~~~~
**Direct QA Lead routing — optional, off unless activated.** The default routing in §11 stands: Lead disposition, then the Architect's ruling and bounded repair instruction. The Director may activate direct routing for one named module by a written ruling recorded in that module's rulings lane; it does not carry to the next module. While it is active, the QA Lead issues the bounded repair instruction to the Engineer after Q2 adjudication (§11), and the Architect stays copied. Its limits: the QA Lead states required behaviour and bounds, never the code. The Engineer lists every changed file. The Executor reads the full diff against that list before retesting. The QA Lead scopes repairs to adjudicated findings and never repairs product code. A question about what the product should do, as opposed to a defect against the written contract, still goes to the Director, who may recall the Architect. The Architect still owns the contract. Disclosed trade-off: the QA Lead scopes a repair and later certifies it; independence rests on the Executor's retest and the diff check.
~~~~

The default chain in line 188 is not edited. The option is per module, starts after Q2 adjudication, and keeps you copied. Evidence narrowed it: the journals said "after Q1"; the executed rulings log says "After Q2 adjudication" and "for `ABM007_FINAL` only". **Recommendation:** CONFIRM. **Unresolved:** none.

### Additional row G — the authority label of the template set (Row TPL-R4) and the prototyping playbook's opening (ruling K-21)

**Template label.** Ruling K-18: "Director approval must not be represented as independent QA Lead acceptance. Do not claim QA Lead review until that review actually occurs." The label on all 28 files of set v0.4 will read:

~~~~
TEMPLATE SET v0.4 — SET v0.3 ACCEPTED BY THE QA LEAD WITH EXACT AMENDMENTS (2026-10-14), AMENDMENTS ARCHITECT-VERIFIED; v0.4 ADDITIONS APPROVED BY THE DIRECTOR AT GATE 2 OF DOCSET SYNC SYNC_2026-12-24, NOT REVIEWED BY THE QA LEAD; INSTALLED BY DOCSET SYNC.
~~~~

**Prototyping playbook, section 1** (new canonical document, version 1.0, Active). Ruling K-21: "No full QAM. No Gate Q. No Gate D.", with an explicit list of what the lightweight verification includes. The section now reads:

~~~~
## 1. What a Prototype Is

A **prototype** answers one explicit question with evidence, before a build module depends on the answer. It is cheap to run, private, and thrown away as code. What it leaves behind is a finding, a set of expected results, and a list of decisions somebody must make.

A prototype is **not** a module. It has no module identity, no QAM, no Gate Q and no Gate D. It is verified against its contract by an independent seat (sections 6 and 11): lightweight, contract-based verification without full QAM certification. That verification is explicit: a defined experimental objective, a frozen contract, success and failure criteria, appropriate isolation, authorized data and execution boundaries, verification evidence, results and a disposition, and transfer into subsequent engineering when relevant. It ships nothing. It approves nothing for DEV, QA or production. **Prototype code is not product code**: it needs deliberate review and hardening before any product use.

This playbook supplements the Factory's existing module and handoff rules. It replaces none of them. Every new Factory module still includes its complete module-specific QAM from authoring (`QAM_PLAYBOOK.md` §1). Never infer a waiver from a past lab's staffing. The live-operation and data-release controls of sections 7 and 8 apply in full, independently of this lightweight verification.

Success means the question is answered honestly. "It cannot be done yet, and here is exactly why" is a successful prototype.

**Stop when the question is answered.** A prototype that keeps growing has become an unplanned module.
~~~~

**Recommendation:** CONFIRM both. **Unresolved:** none.

---

## 4. The proposed regression doctrine, in full

This section reproduces the regression wording file exactly. Text between the fence lines is the exact text that would land.

### Touch-list rows — mandatory regression (ruling SA-2) and the walkthrough record (ruling SA-1)

> Part of the UPDATE MAP for `SYNC_2026-12-24_cyber-pharma-field-learnings` (map §C). Authored by Claudy after the Gate 2 policy rulings (`GATE2_POLICY_RULINGS_2026-12-24.md`). Placements verified against `bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a`.
> **Marking:** `R` = DIRECTOR-RULED (the Director's own words from the ruling) · `REF` = REFERENCE-VERBATIM (the Architect's DC-002 wording, admitted by ruling SA-2) · `E` = ENGINEER-PROPOSED (approve or strike).
> **Intake ID:** IN-2026-12-24-111 (regression; minted by ruling SA-2). Walkthrough rows carry IN-2026-12-24-110 (ruling SA-1).

#### 0. Final structure and rationale (ruling SA-2: "Present the final proposed structure and rationale")

**What exists today (verified at BASE, as the ruling requires).**

| Existing piece | Where | What it provides |
|---|---|---|
| Regression Doctrine | `QA_PLAYBOOK.md` §19 (heading L1147; rules L1151–L1162) | Ten rules: defects earn protection, full required regression before Gate Q, flaky tests are defects, assertions never weakened, pre-existing failures proven and separated |
| Gate Q check | `QA_PLAYBOOK.md:710` | "Full required regression suite passes." |
| QA plan template | `QA_PLAYBOOK.md:1238` | "## 8. Regression Scope — Existing behaviors that must remain green." |
| Test layers and the manual smoke "Regression Spot-Check" | `TESTING_PLAYBOOK.md` Principle 1.1 (L106); L541 | The four test layers; a spot-check block in the manual smoke test |
| Plan rule | `QAM_PLAYBOOK.md:141` | Each plan must "Specify … regression scope" |
| Retest rule | `QAM_PLAYBOOK.md:188` | "Retest covers the repair diff, affected ACs and the full required regression suite." |
| Standing requirement SR-11 (locked) | `_templates/QAM/QAM_RISK_REQUIREMENTS.md:32` | "Regression scope: required regression suite named by the plan; carried-forward evidence shows its applicability and original SHA/attempt" |
| One row in the test plan | `_templates/QAM/QAM_TEST_PLAN.md:28–33` | "## 3. Required board and regression scope" with a single "Regression suite" row |
| Evidence lane | `_templates/QAM/evidence/README.md:14` | `evidence/regression/<attempt>/` |

**Finding.** The doctrine exists and is sound. What is missing is a place where a module writes down what it must protect, how each protected item is covered, and what happened. Today that is one table row and an evidence folder. No existing artifact is equivalent to a plan, a coverage matrix or a results record.

**Proposed structure — the Director's, adopted as proposed:**

```
QAM/
    REGRESSION/
        REGRESSION_PLAN.md       drafted by the QA Executor in Q1; approved by the QA Lead with the test plan
        REGRESSION_MATRIX.md     one row per protected feature or workflow; status filled in Q2 and Q4
        REGRESSION_RESULTS.md    what ran, on which candidate, with what outcome; final disposition by the QA Lead
```

**Why three files in their own folder, and not an extension of existing files.** They mirror the set's existing rhythm — plan (`QAM_TEST_PLAN.md`), matrix (`AC_EVIDENCE_MATRIX.md`), report (`QAM_EXECUTION_REPORT.md`) — so no new habit is needed. Regression is about behavior the module did NOT set out to change, so it does not fit a matrix keyed by this module's acceptance criteria. A separate folder lets the next module start from the last one's matrix, which is how coverage compounds.

**What is extended, not duplicated.**

- The test plan's existing regression row stays and gains one pointer sentence (Row TPL-12b).
- Evidence stays in the existing `evidence/regression/<attempt>/` lane. No new evidence folder.
- SR-11 is untouched: "required regression suite named by the plan" is exactly what the regression plan's §4 does.
- `QA_PLAYBOOK.md` §19 remains the doctrine. `QAM_PLAYBOOK.md` operationalizes it. No Regression Playbook is created.
- The application's test suite is named and pointed to, never copied into the QAM.

**Reconciliation with DC-002** (ruling: "If DC-002 contains additional requirements, reconcile them explicitly").

| DC-002 sentence (Architect's proposed wording) | Covered by the ruling? | Where it lands |
|---|---|---|
| "Every code-bearing module QAM shall identify applicable persistent core regression, change-specific regression and the required human walkthrough." | Yes — plan §3 (critical workflows = core), §2 (impacted = change-specific); walkthrough by SA-1 | Row QAM-R2; Row QAM-S1 |
| "Q1 shall map changes and dependency risks to coverage and record gaps, justified evidence reuse and exclusions for QA Lead approval." | Yes, except "justified evidence reuse" — ADDITIONAL | Row QAM-R2, one sentence marked `REF` |
| "Q2 shall execute the approved coverage against the bound candidate and target, preserving failures and separate human evidence." | Yes | Row QAM-R3 |
| "Accepted defects shall receive an appropriate regression check or a documented reason for manual coverage." | Yes ("whenever practical"); DC-002 adds "or a documented reason" — ADDITIONAL | Row QAM-R4, marked `REF` |
| "Required flaky or blocked tests shall not silently become passing evidence." | Partly ("never silently remove or skip failing tests") — ADDITIONAL for flaky and blocked | Row QAM-R2, principle list, marked `REF` |
| "Durable test assets, fixtures, credentials, provider effects and ownership shall be governed explicitly." | ADDITIONAL | Row QAM-R2, one sentence marked `REF` |
| "Gate Q and deployed Gate D remain distinct." | Already live (`QAM_PLAYBOOK.md:222`) | no text |
| QA Lead's strategy of 24 November (tiers, a target register, timing goals) | Product strategy, with provisional estimates the source itself calls "not measured results" | NOT landed (ruling K-07) |
| Module ruling AM-17: "reusable passing scripts listed for keeping before cleanup" | ADDITIONAL | Row QAM-R2 last sentence; `REGRESSION_RESULTS.md` §9 |

---

#### Part 1 — QAM_PLAYBOOK rows

##### Row QAM-R1 — §5: the regression component in the package table

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** `03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md` L76, under `## 5. Package structure and ownership` (heading L59)
- **Anchor (exact, L76):** "| `QAM/QAM_EXECUTION_REPORT.md` and `AC_EVIDENCE_MATRIX.md` | Executor measurements and per-AC evidence |"
- **Operation:** APPEND-TABLE-ROW (one row directly below L76)

~~~~
| `QAM/REGRESSION/REGRESSION_PLAN.md`, `REGRESSION_MATRIX.md` and `REGRESSION_RESULTS.md` | The regression component: Executor drafts the plan and matrix in Q1, QA Lead approves them with the test plan, Executor records results in Q2 and Q4 |
~~~~

- **Span marking:** `E` (states the structure the Director proposed).

##### Row QAM-R2 — §8: the regression component

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** L141 area, under `## 8. Shot 1 — Q1 recon and test plan` (heading L124) — directly after the "effects envelope" sub-section of Row QAM-09 and before live L143 ("Return one Q1 ZIP …"). If Row QAM-09 is struck, directly after Row QAM-08's list; if both are struck, after L141.
- **Anchor (exact, end of L141):** "Identify what cannot yet be tested."
- **Operation:** INSERT-AFTER (new sub-heading, three paragraphs, a list, one paragraph)

~~~~
### The regression component

Regression verification is mandatory within every QAM. Every QAM contains a dedicated regression component, `QAM/REGRESSION/`, with three files: `REGRESSION_PLAN.md`, `REGRESSION_MATRIX.md` and `REGRESSION_RESULTS.md`. It puts the Regression Doctrine of `QA_PLAYBOOK.md` §19 and the test layers of `TESTING_PLAYBOOK.md` into practice; it does not restate them.

The application owns its durable automated tests. The QAM owns the regression plan, coverage mapping, execution evidence and certification disposition. Do not duplicate the application's entire automated test suite inside each QAM. Regression coverage must compound as the application grows across successive modules.

In Q1 the Executor drafts the regression plan and matrix with the test plan, and the QA Lead approves them together. The plan defines the existing functionality requiring preservation, the impacted systems and dependencies, the critical workflows, the existing automated test suites, the required manual regression checks, the relevant historical defects, the test environment and prerequisites, the execution responsibilities, and the required coverage with justified exclusions. The matrix gives traceable coverage: a regression identifier, the existing feature or workflow, its risk and impact, the test method, the expected result, the associated automated test or manual procedure, an evidence reference, and a status and disposition. Evidence reused from an earlier run is justified in the plan, with its original candidate.

These principles are mandatory:

- New functionality must work.
- Existing functionality must remain protected.
- Run all applicable required existing test suites.
- Protect critical workflows even where the immediate change appears unrelated.
- Include cross-application regression where relevant.
- Preserve regression protection for previously confirmed defects whenever practical.
- Add durable regression tests for newly discovered defects whenever practical.
- Never weaken assertions merely to obtain a pass.
- Never silently remove or skip failing tests.
- Required flaky or blocked tests shall not silently become passing evidence.
- Separate proven pre-existing failures from newly introduced regressions.
- Unavailable coverage must be disclosed.
- An empty regression matrix is not evidence of successful regression testing.
- A new project with no existing suite must still document its baseline and applicable coverage.

Durable test assets, fixtures, credentials, provider effects and ownership shall be governed explicitly. Reusable passing QA scripts are listed for keeping before cleanup, so the next module can start from them.
~~~~

- **Span marking:** sub-heading `E`. Paragraph 1: sentence 1 `R` ("Regression verification is mandatory within every future QAM", with "future" dropped because the playbook already says which modules it governs, L16); sentence 2 `R` ("Every QAM must contain a dedicated regression component" + the proposed structure) recast — `E`; sentence 3 `E` (implements "Use the existing QA_PLAYBOOK regression doctrine and TESTING_PLAYBOOK as the governing foundation" and "The QAM_PLAYBOOK must operationalize that doctrine"). Paragraph 2 `R`, four sentences verbatim. Paragraph 3: sentence 1 `E` (who and when, following live §8–§9); sentences 2–3 `R` (the ruling's "Must define" and "Must provide" lists, recast as sentences); sentence 4 `REF`-derived (DC-002 "justified evidence reuse") — `E`. Lead-in "These principles are mandatory:" `R` ("MANDATORY REGRESSION PRINCIPLES"). List: thirteen items `R` verbatim; item 10 ("Required flaky or blocked tests …") `REF` verbatim (DC-002). Last paragraph: sentence 1 `REF` verbatim (DC-002); sentence 2 `REF`-derived (module ruling AM-17: "reusable passing scripts listed for keeping before cleanup") — `E`.
- **Relation to live text:** agrees with `QAM_PLAYBOOK.md:141` ("Specify … regression scope"), `:188` and `QA_PLAYBOOK.md` §19. It adds an obligation: a module without the three files is no longer a conforming pack (Row QAM-R6).
- **Not carried:** the product-level strategy of 24 November (tiers, target register, timing goals).

##### Row QAM-R3 — §10: Q2 executes the regression plan

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** L163, under `## 10. Shot 2 — Q2 continuous QA` (heading L155)
- **Anchor (exact, end of L163):** "No self-certification."
- **Operation:** INSERT-AFTER (one paragraph)

~~~~
Q2 executes the approved regression coverage against the bound candidate and target, preserving failures and separate human evidence, and records the outcome in `REGRESSION/REGRESSION_RESULTS.md`: the verified candidate identity, the execution environment, the results with pass, fail, blocked and skipped counts, manual verification outcomes, pre-existing failures with supporting proof, newly introduced regressions, and the evidence locations.
~~~~

- **Span marking:** "Q2 shall execute the approved coverage against the bound candidate and target, preserving failures and separate human evidence" `REF` (DC-002) with "shall execute" → "executes"; the list after the colon `R` (the ruling's "Must record" list).

##### Row QAM-R4 — §11: regression at retest

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** L188, under `## 11. Stops, findings and repairs` — directly after the block of Row QAM-17 (operation A). If that row is struck, directly after L188.
- **Anchor (exact, end of L188):** "Preserve all prior attempts."
- **Operation:** INSERT-AFTER (one paragraph)

~~~~
A retest reruns the required regression and appends its repairs and retest outcomes to `REGRESSION/REGRESSION_RESULTS.md`. Accepted defects shall receive an appropriate regression check or a documented reason for manual coverage; the durable test belongs to the application, and the matrix gains the row that names it.
~~~~

- **Span marking:** sentence 1 `E` (joins live L188, "the full required regression suite", to the results file; "repairs and retest outcomes" is `R`). Sentence 2 first clause `REF` verbatim (DC-002); second clause `R`-derived ("The application owns its durable automated tests") — `E`.

##### Row QAM-R5 — §14: regression and the certificate

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** L222, under `## 14. Cleanup, certification and closeout` — directly after the block of Row QAM-22. If that row is struck, directly after L222.
- **Anchor (exact, end of L222):** "Product Gate Q, pilot-process evaluation, cleanup acceptance and Gate D remain separate claims."
- **Operation:** INSERT-AFTER (one paragraph)

~~~~
Required regression must be completed before Gate Q. New unresolved regressions affecting required behavior block certification. The certificate states the final regression disposition from `REGRESSION/REGRESSION_RESULTS.md`.
~~~~

- **Span marking:** sentences 1–2 `R` verbatim. Sentence 3 `R`-derived ("Final regression disposition"; "The QAM owns … certification disposition") — `E`.
- **Relation to live text:** agrees with `QA_PLAYBOOK.md:1155` ("full required regression runs before Gate Q") and `:659` (FAIL: "a regression is introduced"). The five verdicts are unchanged.

##### Row QAM-R6 — §18: a conforming pack carries both

- **Contributing IDs:** IN-2026-12-24-111, IN-2026-12-24-110
- **Placement:** L255, under `## 18. Definition of a conforming module pack` (heading L253)
- **Anchor (exact, end of L255):** "and the Director never has to assemble an ad hoc QA package."
- **Operation:** INSERT-AFTER (one sentence, same paragraph)

~~~~
 A conforming pack also carries the regression component (`QAM/REGRESSION/`, §8) and a planned human walkthrough within Q2 (§10).
~~~~

- **Span marking:** `E` (consequence of rulings SA-1 and SA-2 for the definition).

---

#### Part 2 — pointers in other canonical documents (ruling: "appropriate cross-references and consistency across QAM, QA, Testing, Engineering, Architecture, Handoff and other genuinely impacted doctrine")

##### Row QA-07 — QA_PLAYBOOK §19: the regression component

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** `03_BUILD_METHODOLOGY/QA_PLAYBOOK.md` L1166, under `# 19. Regression Doctrine` (heading L1147), end of section, before the `---` at L1168
- **Anchor (exact, L1166):** "Not merely larger."
- **Operation:** INSERT-AFTER (one paragraph)

~~~~
Every module's QAM carries a dedicated regression component — a plan, a coverage matrix and results (`QAM_PLAYBOOK.md` §8). The application owns its durable automated tests. The QAM owns the regression plan, coverage mapping, execution evidence and certification disposition. An empty regression matrix is not evidence of successful regression testing. A new project with no existing suite must still document its baseline and applicable coverage. New unresolved regressions affecting required behavior block certification.
~~~~

- **Span marking:** sentence 1 `E` (pointer). Sentences 2–6 `R` verbatim.
- **Relation to live text:** the ten existing rules (L1151–L1162) are unchanged; none is repeated.

##### Row TEST-02 — TESTING_PLAYBOOK: who owns what

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** `03_BUILD_METHODOLOGY/TESTING_PLAYBOOK.md` L621, end of `## 3.2 Tests that pass for the wrong reason` — directly after the block of Row TEST-01. If that row is struck, directly after L621.
- **Anchor (exact, L621):** "If a test needed a paragraph to explain what it doesn't cover, it's probably weak by design."
- **Operation:** INSERT-AFTER (one paragraph)

~~~~
**Regression across modules.** The application owns its durable automated tests; they live with the code and grow with it. Each module's QAM owns the regression plan, the coverage mapping and the execution evidence, and names these suites without copying them (`QAM_PLAYBOOK.md` §8). A defect found in QA earns a durable test here whenever practical.
~~~~

- **Span marking:** lead-in `E`. Sentence 1 first clause `R`; "they live with the code and grow with it" `E`. Sentence 2 `R`-derived — `E`. Sentence 3 `R`-derived ("Add durable regression tests for newly discovered defects whenever practical") — `E`.

##### Row ENG-03 — ENGINEER_PLAYBOOK §17: the Engineer's part

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** `02_PIPELINE_AGENTS/ENGINEER_PLAYBOOK.md` L1385, under `## 17. Handoff Protocol to Operations` (heading L1381) — directly after the block of Row ENG-02. If that row is struck, after Row ENG-01; if both are struck, after L1385.
- **Operation:** INSERT-AFTER (one paragraph)

~~~~
**Regression.** The engineering handoff names the existing automated suites and the command that runs each one, so QA can build the module's regression plan (`QAM_PLAYBOOK.md` §8). When the Engineer repairs a defect, the repair adds a durable regression test to the application whenever practical, and never weakens an assertion merely to obtain a pass.
~~~~

- **Span marking:** lead-in `E`. Sentence 1 `E` (the Engineer's input to "Existing automated test suites"). Sentence 2 `R`-derived (two principles) — `E`.

##### Row ARCH-03 — ARCHITECT_PLAYBOOK: the contract names what must be preserved

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** `02_PIPELINE_AGENTS/ARCHITECT_PLAYBOOK.md` L56, under `### Core Responsibilities` (heading L46) — directly after the paragraph of Row ARCH-02. If that row is struck, after Row ARCH-01; if both, after L56.
- **Operation:** INSERT-AFTER (one paragraph)

~~~~
A module contract names the existing functionality that must be preserved, so the module's regression plan can map it (`QAM_PLAYBOOK.md` §8).
~~~~

- **Span marking:** `E` (the Architect's input to "Existing functionality requiring preservation").

##### Row RRM-06 — RRM_PLAYBOOK §8: where a repair module's regression lives

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** `03_BUILD_METHODOLOGY/RRM_PLAYBOOK.md` L97, under `## 8. QA Handoff and Verification (the QAM interface)` (heading L91)
- **Anchor (exact, end of L97):** "A closed reviewer session does not invalidate the report or require resuming the same model instance."
- **Operation:** INSERT-AFTER (one sentence, same paragraph)

~~~~
 The module's regression plan, coverage matrix and results live in `QAM/REGRESSION/` (`QAM_PLAYBOOK.md` §8).
~~~~

- **Span marking:** `E` (pointer). L97 already says "Required regression establishes that protected existing behavior still works."

##### Documents checked for regression and NOT changed

| Document | Regression text at BASE | Why no change |
|---|---|---|
| `02_PIPELINE_AGENTS/HANDOFF_PACKAGE_PLAYBOOK.md` | none | Its subject is the design-to-engineering package; regression is not part of it. The ruling's "Handoff" is served by the engineering handoff template (Row TPL-12e). |
| `03_BUILD_METHODOLOGY/BIM_PLAYBOOK.md` (4 mentions), `BUG_FIX_PLAYBOOK.md` (14), `FEAT_PLAYBOOK.md` (2), `FRONTEND_BUILD_PHASE_PLAYBOOK.md` (1) | baseline-first regression; "full required regression suite passed" | Consistent. Every module type instantiates the QAM (`QAM_PLAYBOOK.md:14`), so the component reaches them through it. Stated once. |
| `01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md` (1), `APP_FACTORY_BLUEPRINT.md` (1) | general mentions | Consistent; a constitutional document is not touched without need (D14). |
| `_templates/QAM/QAM_RISK_REQUIREMENTS.md:32` (SR-11) | locked standing requirement | Consistent as written; locked. |
| `_templates/QAM/QAM_ENTRY.md` | read order L56 | The regression files are reached from `QAM_TEST_PLAN.md` §3 (Row TPL-12b); the dispatch table needs no new state. |

---

#### Part 3 — template set rows (part of template set v0.4; ruling K-18: "Include the additional regression requirements … within the same coordinated template revision")

**Three NEW template files** — full text in `PROPOSED_CONTENT/03_BUILD_METHODOLOGY/_templates/QAM/REGRESSION/`:

| New file | Lands at |
|---|---|
| `REGRESSION_PLAN.md` | `03_BUILD_METHODOLOGY/_templates/QAM/REGRESSION/REGRESSION_PLAN.md` |
| `REGRESSION_MATRIX.md` | `03_BUILD_METHODOLOGY/_templates/QAM/REGRESSION/REGRESSION_MATRIX.md` |
| `REGRESSION_RESULTS.md` | `03_BUILD_METHODOLOGY/_templates/QAM/REGRESSION/REGRESSION_RESULTS.md` |

Set v0.3 has 25 files. Set v0.4 has 28. New files have no archive (nothing is superseded); the 25 files of v0.3 are archived as a set before any is changed.

##### Row TPL-12a — `README.md`: the files table

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** `03_BUILD_METHODOLOGY/_templates/QAM/README.md` L41, under `## 2. The files, their owners and when they are written` (heading L25)
- **Anchor (exact, start of L41):** "| `QAM_EXECUTION_REPORT.md` · `AC_EVIDENCE_MATRIX.md` | QA Executor | Q2 (and Q4 retest) | §10 |"
- **Operation:** APPEND-TABLE-ROW (two rows directly below L41)

~~~~
| `REGRESSION/REGRESSION_PLAN.md` · `REGRESSION/REGRESSION_MATRIX.md` | QA Executor drafts; QA Lead amends and approves with the test plan | Q1 → approval; matrix status in Q2 and Q4 | §8 |
| `REGRESSION/REGRESSION_RESULTS.md` | QA Executor records; QA Lead records the final regression disposition | Q2 (and Q4 retest) | §10, §11, §14 |
~~~~

- **Span marking:** `E`.

##### Row TPL-12b — `QAM_TEST_PLAN.md` §3: pointer from the existing regression row

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** `03_BUILD_METHODOLOGY/_templates/QAM/QAM_TEST_PLAN.md` L33, under `## 3. Required board and regression scope` (heading L28)
- **Anchor (exact, L33):** "| Regression suite `<<name>>` | `<<…>>` | `<<nearest regressions to the changed behavior>>` | `evidence/regression/` |"
- **Operation:** INSERT-AFTER (a blank line, then one paragraph, before live L35)

~~~~

The regression row above names the required suite. What this module must protect, how each item is covered and what happened are in `REGRESSION/REGRESSION_PLAN.md`, `REGRESSION/REGRESSION_MATRIX.md` and `REGRESSION/REGRESSION_RESULTS.md`. The plan and the matrix are approved together with this plan.
~~~~

- **Span marking:** `E`. The existing row is not edited (extend, do not duplicate).

##### Row TPL-12c — `QAM_EXECUTION_REPORT.md` §8: regression line

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** `03_BUILD_METHODOLOGY/_templates/QAM/QAM_EXECUTION_REPORT.md` L76, last row of the table under `## 8. Metrics (playbook §17; measured separately)` (heading L65) — below the rows of TPL-10a and TPL-10b if they land
- **Operation:** APPEND-TABLE-ROW

~~~~
| Regression — counts and outcome are in `REGRESSION/REGRESSION_RESULTS.md` (matrix rows: pass · fail · blocked · skipped · not run) | NOT RECORDED |
~~~~

- **Span marking:** `E`.

##### Row TPL-12d — `QAM_CERTIFICATION.md` §2: final regression disposition

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** `03_BUILD_METHODOLOGY/_templates/QAM/QAM_CERTIFICATION.md` L33, under `## 2. Basis` (heading L25) — below the block of Row TPL-06 if it lands
- **Anchor (exact, start of L33):** "Known risk accepted (if `PASS WITH KNOWN RISK`): NOT RECORDED"
- **Operation:** INSERT-AFTER (one line)

~~~~
Final regression disposition (from `REGRESSION/REGRESSION_RESULTS.md` §10): NOT RECORDED. New unresolved regressions affecting required behavior block certification.
~~~~

- **Span marking:** sentence 1 `E`; sentence 2 `R` verbatim.

##### Row TPL-12e — `HANDOFFS/ENGINEERING_HANDOFF.md` §2: the existing suites

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** `03_BUILD_METHODOLOGY/_templates/QAM/HANDOFFS/ENGINEERING_HANDOFF.md` L19, under `## 2. Commands (exact, with working directory)` (heading L15) — after the closing code fence at L19
- **Operation:** INSERT-AFTER (a blank line, then one paragraph and a table)

~~~~

Existing automated suites, for the module's regression plan (CLAIM — QA runs them itself):

| Suite | Command (working dir) | Result at handoff (CLAIM) | Durable tests added or changed by this module |
|---|---|---|---|
| `<<…>>` | `<<…>>` | `<<…>>` | `<<paths / none>>` |
~~~~

- **Span marking:** `E`.

##### Row TPL-12f — `QAM_PACKAGING.md` §3: inclusion list

- **Contributing IDs:** IN-2026-12-24-111
- **Placement:** `03_BUILD_METHODOLOGY/_templates/QAM/QAM_PACKAGING.md` L30, in the table under `## 3. Inclusion list (explicit; per phase)` (heading L15)
- **Anchor (exact, L30):** "| `QAM_EXECUTION_REPORT.md`, `AC_EVIDENCE_MATRIX.md`, `FINDINGS.md` | — | ✔ | partial, as safe |"
- **Operation:** APPEND-TABLE-ROW (one row directly below L30)

~~~~
| `REGRESSION/REGRESSION_PLAN.md`, `REGRESSION/REGRESSION_MATRIX.md` (drafts in Q1; bound in Q2); `REGRESSION/REGRESSION_RESULTS.md` (Q2 / Q4) | ✔ plan and matrix | ✔ | partial, as safe |
~~~~

- **Span marking:** `E`.

##### Row TPL-11a — `QAM_TEST_PLAN.md`: the Director walkthrough plan (ruling SA-1)

- **Contributing IDs:** IN-2026-12-24-110
- **Placement:** `03_BUILD_METHODOLOGY/_templates/QAM/QAM_TEST_PLAN.md` L65, after the last row of the table under `## 8. Amendments (QA Lead)` (heading L61) — below the new §9 of Row TPL-03a if it lands; the section number follows (§10 with TPL-03a, §9 without)
- **Operation:** INSERT-AFTER (a blank line, then the block)

~~~~

## 10. Director walkthrough (mandatory; within Q2, before certification)

Risk-based and bounded by the QA Lead. The checks below need human judgment; repeatable checks stay automated. Expected effort for the Director: `<<minutes>>`, in `<<one session / n sessions>>`, planned for `<<when in Q2>>`.

| # | Check that needs human judgment | Prepared instruction (one plain action) | Expected result | Fixtures and permitted effects | Sanitized evidence to keep |
|---|---|---|---|---|---|
| W-01 | `<<…>>` | `<<…>>` | `<<…>>` | `<<…>>` | `<<…>>` |

Technical verification alone does not constitute business validation. Automated fixture authentication is not proof of the normal sign-in, email or handoff paths.
~~~~

- **Span marking:** heading and lead paragraph `E` (from DC-001: "risk-based", "The QA Lead shall bound the Director's effort, select checks requiring human judgment, and define actions, expected results, fixtures, permitted effects and sanitized evidence"). Table columns `R`/`REF` (ruling SA-1: "QA-prepared walkthrough instructions", "Expected results"; DC-001 list). Last paragraph: sentence 1 `R` verbatim; sentence 2 `REF` (DC-001) with "shall not be represented as" → "is not".

##### Row TPL-11b — `QAM_EXECUTION_REPORT.md` §5: the walkthrough record (ruling SA-1)

- **Contributing IDs:** IN-2026-12-24-110
- **Placement:** `03_BUILD_METHODOLOGY/_templates/QAM/QAM_EXECUTION_REPORT.md` L47, under `## 5. Human checks and Director touches (declared beforehand; counted)` (heading L41)
- **Anchor (exact, L47):** "Actual sign-in counts per role: NOT RECORDED."
- **Operation:** INSERT-AFTER (a blank line, then the block)

~~~~

Director walkthrough record (plan §10). A required check left incomplete stays BLOCKED or PENDING; it is never shown as passed.

| # | Expected result | Director's actual observation (his words; screenshot reference) | Executor's read-only verification (MATCH / MISMATCH) | Finding ID and proposed class | Repair and retest routing |
|---|---|---|---|---|---|
| W-01 | `<<from the plan>>` | NOT RECORDED | NOT RUN | | |

Director's recorded disposition of the walkthrough (source, date): NOT RECORDED.
~~~~

- **Span marking:** lead sentence `REF`-derived (DC-001: "Required human checks left incomplete shall remain BLOCKED or PENDING and shall not be represented as passed") — `E` for the recast. Table columns `R` (ruling SA-1: "Expected results", "Actual Director observations", "Findings classification", "Repair and retest routing"); the Executor column from Row QAM-14. Last line `R` ("Recorded Director disposition").

##### Consequences for the set-level rows in `C_QAM_TEMPLATES.md`

- **TPL-R4 (the label):** Variant B is final, as ruling K-18 requires ("Director approval must not be represented as independent QA Lead acceptance. Do not claim QA Lead review until that review actually occurs."). Exact text: `TEMPLATE SET v0.4 — SET v0.3 ACCEPTED BY THE QA LEAD WITH EXACT AMENDMENTS (2026-10-14), AMENDMENTS ARCHITECT-VERIFIED; v0.4 ADDITIONS APPROVED BY THE DIRECTOR AT GATE 2 OF DOCSET SYNC SYNC_2026-12-24, NOT REVIEWED BY THE QA LEAD; INSTALLED BY DOCSET SYNC.` Variants A and C are withdrawn.
- **TPL-R2 (the README's v0.4 line)** is replaced by this text (`E`):

~~~~
> **Set v0.4 (<EXECUTION-DATE>).** DocSet Sync `SYNC_2026-12-24_cyber-pharma-field-learnings` added fields and checklist lines to eleven files — `QAM_PREFLIGHT.md`, `QAM_RISK_REQUIREMENTS.md` (§2 only), `QAM_TEST_PLAN.md`, `QAM_APPROVAL.md`, `FINDINGS.md`, `QAM_CERTIFICATION.md`, `QAM_CLEANUP_REPORT.md`, `QAM_MANIFEST.md`, `QAM_EXECUTION_REPORT.md`, `QAM_PACKAGING.md` and `HANDOFFS/ENGINEERING_HANDOFF.md` — and three new files under `REGRESSION/`. The set now has 28 files. Not changed: the standing requirements QAM-SR v1.0 (`QAM_RISK_REQUIREMENTS.md` §1). The additions were approved by the Director at Gate 2 of that sync. They have not been reviewed by the QA Lead; this line is updated when that review happens. Set v0.3 is archived at `_ARCHIVE/QAM_TEMPLATES_v0_3/`.
~~~~

- **TPL-R5 (per-file notes)** gains two files: `QAM_EXECUTION_REPORT.md` — "Set v0.4 (<EXECUTION-DATE>) adds the walkthrough record in §5 and three metric rows in §8."; `QAM_PACKAGING.md` — "Set v0.4 (<EXECUTION-DATE>) adds the regression files to the inclusion list in §3." The notes for `QAM_TEST_PLAN.md` and `QAM_CERTIFICATION.md` and `HANDOFFS/ENGINEERING_HANDOFF.md` each gain "; regression pointer" at the end, and `QAM_TEST_PLAN.md` also "; §10 Director walkthrough".
- **§1.2 of `C_QAM_TEMPLATES.md` (credential file outside repositories):** WITHDRAWN. Ruling K-13 rejected the relocation. The five spans and Row QAM-18 do not land, and the locked SR-5 stands as written.

---

## 5. The three regression templates, complete

Each lands under `03_BUILD_METHODOLOGY/_templates/QAM/REGRESSION/`. `<EXECUTION-DATE>` is filled in on the day of execution.

### 5.1 `REGRESSION_PLAN.md`

~~~~
# REGRESSION_PLAN — `<<MODULE_ID>>`

> TEMPLATE SET v0.4 — SET v0.3 ACCEPTED BY THE QA LEAD WITH EXACT AMENDMENTS (2026-10-14), AMENDMENTS ARCHITECT-VERIFIED; v0.4 ADDITIONS APPROVED BY THE DIRECTOR AT GATE 2 OF DOCSET SYNC SYNC_2026-12-24, NOT REVIEWED BY THE QA LEAD; INSTALLED BY DOCSET SYNC. Template `QAM/REGRESSION/REGRESSION_PLAN.md` v0.4 (<EXECUTION-DATE>), new in set v0.4, from `QAM_PLAYBOOK.md` §8 (the regression component) and `QA_PLAYBOOK.md` §19 (Regression Doctrine). Owner: QA Executor drafts in Q1; QA Lead amends and approves it together with `QAM_TEST_PLAN.md`. Read-only for the Engineer.

This plan says what existing behavior this module must not break, and how that will be proven. New functionality must work; existing functionality must remain protected. The application owns its durable automated tests. This QAM owns the regression plan, the coverage mapping, the execution evidence and the certification disposition. Do not copy the application's test suite into this folder: name the suites and point to them.

| Field | Value |
|---|---|
| Plan status | `DRAFT (Q1)` → `AMENDED PER QA LEAD` → `BOUND` (approved with the test plan; SHA-256 recorded in `QAM_APPROVAL.md`) |
| Drafted by / at | `<<QA Executor seat>>` / `<<YYYY-MM-DD HH:MM TZ>>` |
| Candidate the plan was drafted against | `<<full SHA, or PENDING>>` |
| Kind of project | `<<existing application with suites>>` / `<<new project with no existing suite — §9 applies>>` |

## 1. Existing functionality requiring preservation

What worked before this module and must still work after it. Start from the contract's preserved-behavior and protected-path statements; add what recon found.

| # | Existing feature or workflow | Why it must be preserved (contract clause, ruling or recon finding) | Critical workflow? |
|---|---|---|---|
| 1 | `<<…>>` | `<<…>>` | `<<Y / N>>` |

## 2. Impacted systems and dependencies

What this module's changes touch, directly or through a dependency. Include other applications where the change crosses an application boundary.

| Changed area (from the Engineer's change inventory) | Systems, services, data and applications that depend on it | Regression risk |
|---|---|---|
| `<<…>>` | `<<…>>` | `<<…>>` |

Cross-application regression: `<<which other application(s), and which of their workflows are in scope / none — reason>>`.

## 3. Critical workflows

Workflows protected in every module, even where the immediate change appears unrelated.

| # | Critical workflow | Role(s) | How it is checked (automated suite · manual procedure) |
|---|---|---|---|
| 1 | `<<…>>` | `<<…>>` | `<<…>>` |

## 4. Existing automated test suites

Every applicable required existing suite is run. The suites live in the application; this table names them.

| Suite | Owner (application · path) | Command (working dir) | Required for this module? | If not required: justified exclusion |
|---|---|---|---|---|
| `<<…>>` | `<<…>>` | `<<…>>` | `<<Y / N>>` | `<<…>>` |

## 5. Required manual regression checks

| # | Check | Procedure (one action set per row) | Expected result | Who performs it |
|---|---|---|---|---|
| 1 | `<<…>>` | `<<…>>` | `<<…>>` | `<<QA Executor / Director walkthrough>>` |

## 6. Relevant historical defects

Previously confirmed defects whose regression protection must stay in place, and whether a durable test already guards each one.

| Defect (finding ID · module) | What went wrong | Durable regression test (application path) or manual check | Still guarded? |
|---|---|---|---|
| `<<…>>` | `<<…>>` | `<<…>>` | `<<Y / N — reason>>` |

## 7. Test environment and prerequisites

| Item | Value |
|---|---|
| Target and how it is resolved (the same approved QA target as `QAM_ENTRY.md` §4) | `<<…>>` |
| Build mode | `<<production builds from the bound candidate>>` |
| Fixtures, roles and data needed | `<<…>>` |
| Permitted effects (within the module's effects limits) | `<<…>>` |
| Prerequisites only the Director can supply | `<<… / none>>` |

## 8. Execution responsibilities

| Activity | Seat |
|---|---|
| Draft this plan and the matrix | QA Executor (Q1) |
| Approve, amend, bind | QA Lead (with the test plan) |
| Run the required suites and manual checks; record results | QA Executor (Q2; again at Q4 after a repair) |
| Manual checks that need human judgment | Director, inside the Q2 walkthrough |
| Add or repair durable tests in the application | Engineer, under a ruled repair or the module's own scope |
| Final regression disposition | QA Lead (in the certificate) |

## 9. Required coverage and justified exclusions

| Coverage required | Covered by (matrix IDs) | Not covered — reason, owner and where it is disclosed |
|---|---|---|
| `<<…>>` | `<<R-…>>` | `<<… / none>>` |

Unavailable coverage is disclosed here, never left blank. A new project with no existing suite still records its baseline: what exists today, what was checked by hand, and what coverage this module adds.

Baseline for a new project (only if the "Kind of project" field says so): `<<what exists · what was checked · what this module adds>>`.

## 10. Amendments (QA Lead)

| # | Exact edit (before → after) | Supplied by / date | Applied by / date |
|---|---|---|---|
| none | | | |
~~~~

### 5.2 `REGRESSION_MATRIX.md`

~~~~
# REGRESSION_MATRIX — `<<MODULE_ID>>`

> TEMPLATE SET v0.4 — SET v0.3 ACCEPTED BY THE QA LEAD WITH EXACT AMENDMENTS (2026-10-14), AMENDMENTS ARCHITECT-VERIFIED; v0.4 ADDITIONS APPROVED BY THE DIRECTOR AT GATE 2 OF DOCSET SYNC SYNC_2026-12-24, NOT REVIEWED BY THE QA LEAD; INSTALLED BY DOCSET SYNC. Template `QAM/REGRESSION/REGRESSION_MATRIX.md` v0.4 (<EXECUTION-DATE>), new in set v0.4, from `QAM_PLAYBOOK.md` §8 (the regression component) and `QA_PLAYBOOK.md` §19 (Regression Doctrine). Owner: QA Executor (rows drafted in Q1 from `REGRESSION_PLAN.md`; Status and Evidence filled in Q2 and Q4). The QA Lead approves the rows with the plan and records the dispositions.

One row for each existing feature or workflow this module must keep working. Every row traces to `REGRESSION_PLAN.md` (its section and row). **An empty matrix is not evidence of successful regression testing:** a module with nothing to protect says so in the plan's §9 and still records its baseline here.

| Regression ID | Existing feature or workflow (plan § and row) | Risk and impact if it breaks | Test method (automated · manual · walkthrough) | Expected result | Associated automated test (application path and test name) or manual procedure (plan §5 row) | Evidence reference | Status | Disposition (QA Lead) |
|---|---|---|---|---|---|---|---|---|
| `R-<<nnn>>` | `<<…>>` | `<<…>>` | `<<…>>` | `<<…>>` | `<<…>>` | `evidence/regression/<<attempt>>/<<file>>` | NOT RUN | NOT RECORDED |

**Status values** (QA Executor's observation): `NOT RUN` · `PASS` · `FAIL` · `BLOCKED` (with the finding or stop that blocks it) · `SKIPPED` (only with a reason approved in the plan's §9 — a failing test is never silently removed or skipped).

**Disposition values** (QA Lead): `PROTECTED` (passed on the bound candidate) · `PRE-EXISTING FAILURE — PROVEN` (with the proof reference in `REGRESSION_RESULTS.md` §6) · `NEW REGRESSION` (with its finding ID in `FINDINGS.md`) · `NOT COVERED — DISCLOSED` (with the plan §9 row).

Rules for this matrix:

- An assertion is never weakened merely to obtain a pass.
- A regression ID, once issued, is not reused for a different feature.
- When a new defect is found and repaired, a row is added for it, naming the durable test that now guards it, or the recorded reason it is covered by hand.
- Coverage compounds: the next module starts its matrix from this one.
~~~~

### 5.3 `REGRESSION_RESULTS.md`

~~~~
# REGRESSION_RESULTS — `<<MODULE_ID>>` (Q2 attempt `<<n>>` / Q4 retest `<<n>>`)

> TEMPLATE SET v0.4 — SET v0.3 ACCEPTED BY THE QA LEAD WITH EXACT AMENDMENTS (2026-10-14), AMENDMENTS ARCHITECT-VERIFIED; v0.4 ADDITIONS APPROVED BY THE DIRECTOR AT GATE 2 OF DOCSET SYNC SYNC_2026-12-24, NOT REVIEWED BY THE QA LEAD; INSTALLED BY DOCSET SYNC. Template `QAM/REGRESSION/REGRESSION_RESULTS.md` v0.4 (<EXECUTION-DATE>), new in set v0.4, from `QAM_PLAYBOOK.md` §10 and §11 (execution and retest), §14 (certification) and `QA_PLAYBOOK.md` §19 (Regression Doctrine). Owner: QA Executor records §1–§9; the QA Lead records §10. Append a new dated block for each attempt; earlier attempts are preserved.

Required regression is completed before Gate Q. Nothing here is a verdict: the Gate Q verdict is the QA Lead's, in `QAM_CERTIFICATION.md`.

## 1. Verified candidate identity

| Item | Value |
|---|---|
| Candidate (full SHA; every repository of the candidate) | NOT RECORDED |
| Bound plan identity (`REGRESSION_PLAN.md` SHA-256, as approved) | NOT RECORDED |
| HEAD at execution, and its classification if it differs from the candidate | NOT RECORDED |

## 2. Execution environment

| Item | Value |
|---|---|
| Target, and how it was resolved | NOT RECORDED |
| Build mode and build identity of what was served | NOT RECORDED |
| Runtime and tool versions | NOT RECORDED |
| Started / ended | NOT RECORDED |

## 3. Test execution results (automated suites)

| Suite | Command (working dir) | Exit code | Passed | Failed | Blocked | Skipped | Evidence |
|---|---|---|---|---|---|---|---|
| `<<…>>` | `<<…>>` | NOT RUN | | | | | `evidence/regression/<<attempt>>/` |

## 4. Pass, fail, blocked and skipped counts

| | Pass | Fail | Blocked | Skipped | Not run | Total (= rows in `REGRESSION_MATRIX.md`) |
|---|---|---|---|---|---|---|
| Matrix rows | NOT RECORDED | | | | | |

Every skipped or not-run row names its approved reason (plan §9). A total that does not equal the matrix row count is a defect in this report.

## 5. Manual verification outcomes

| Matrix ID | Performed by | Observation (what was seen) | Result | Evidence |
|---|---|---|---|---|
| `R-<<nnn>>` | `<<QA Executor / Director (walkthrough)>>` | NOT RECORDED | NOT RUN | |

## 6. Pre-existing failures, with supporting proof

A failure is pre-existing only when proof shows it on the baseline, before this module's changes.

| Matrix ID or suite test | Failure | Proof it existed before this module (baseline SHA · command · output reference) | Owner of the follow-up |
|---|---|---|---|
| none recorded | | | |

## 7. Newly introduced regressions

| Matrix ID | What regressed | Finding ID (`FINDINGS.md`) | Affects required behavior? |
|---|---|---|---|
| none recorded | | | |

A new unresolved regression affecting required behavior blocks certification.

## 8. Repairs and retest outcomes

| Finding ID | Repair candidate (SHA) | Retest attempt | Result | Durable regression test added (application path) or recorded reason for manual coverage |
|---|---|---|---|---|
| none recorded | | | | |

## 9. Evidence locations

| Kind | Path |
|---|---|
| Suite output and logs | `evidence/regression/<<attempt>>/` |
| Manual and walkthrough evidence | NOT RECORDED |
| Reusable passing QA scripts listed for keeping before cleanup | NOT RECORDED |

## 10. Final regression disposition (QA Lead)

NOT RECORDED — one of: `REGRESSION COMPLETE — NO NEW REGRESSION` · `REGRESSION COMPLETE — NEW REGRESSIONS REPAIRED AND RETESTED` · `REGRESSION INCOMPLETE` (names what is missing; certification waits) · `NEW REGRESSION UNRESOLVED` (blocks certification).

Coverage not available, as disclosed in the plan §9: NOT RECORDED.
~~~~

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
