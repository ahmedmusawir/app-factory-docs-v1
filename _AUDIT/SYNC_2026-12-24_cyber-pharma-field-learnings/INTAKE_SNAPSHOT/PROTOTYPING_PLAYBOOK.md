# PROTOTYPING PLAYBOOK
## Prototypes — Answering One Question with Evidence Before a Module Is Built

> **Version:** 0.1 (candidate) · **Date:** 2026-12-24 · **Status:** Candidate for DocSet intake. Not doctrine until the Director rules and DocSet Sync lands it in the Hub
> **Proposed tier:** 3 — Build Methodology · **Proposed home:** `03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md`
> **Pairs with:** `SOFTWARE_FACTORY_PLAYBOOK.md`, `ARCHITECT_PLAYBOOK.md`, `ENGINEER_PLAYBOOK.md`, `QA_PLAYBOOK.md`, `QAM_PLAYBOOK.md`, `HANDOFF_PACKAGE_PLAYBOOK.md`, `TESTING_PLAYBOOK.md`, `RECON_QUESTIONNAIRE.md`, the APBM and ABM playbooks
> **Owner:** Stark Industries App Factory
> **Provenance:** Written by the QA Lead seat from the Cyber Pharma pre-Phase 5 prototype campaign: twelve prototypes, 30 November to 24 December 2026. Sources are the contracts, closure records and Director rulings under `LABS/PROTOTYPES/`, the campaign journal `QA_CAMPAIGN_JOURNAL_PROTOTYPES_P7.md` and the doctrine journal `CYPH_P7_PROTOTYPES_QA_DOCTRINE_JOURNAL.md`. Persona names are replaced by seats. Where a rule was ruled by the Director it says so; where it is practice that worked, it says that.

---

## 1. What a Prototype Is

A **prototype** answers one explicit question with evidence, before a build module depends on the answer. It is cheap to run, private, and thrown away as code. What it leaves behind is a finding, a set of expected results, and a list of decisions somebody must make.

A prototype is **not** a module. It has no module identity, no QAM, no Gate Q and no Gate D. It ships nothing. It approves nothing for DEV, QA or production. **Prototype code is not product code**: it needs deliberate review and hardening before any product use.

Success means the question is answered honestly. "It cannot be done yet, and here is exactly why" is a successful prototype.

**Stop when the question is answered.** A prototype that keeps growing has become an unplanned module.

## 2. When to Prototype

Prototype when a build module would otherwise rest on a guess about:

- an outside system: its fields, limits, access rules, history;
- a calculation or rule whose exact behaviour is disputed or unproven;
- data whose real shape, quality or rights are unknown;
- a design choice that is expensive to reverse once built;
- reuse of something already built, where what it really does is unverified.

Do not prototype what a recon read can settle, or what the contract can simply decide.

For a large application, run prototypes as a **campaign** before the phase that consumes them. The Architect keeps one **prototype index**:

| Column | Content |
|---|---|
| Number | Fixed once. Never renumbered |
| Name | `PROTO-<TOPIC>` |
| Question | One sentence |
| Evidence required | What would answer it |
| Feeds | The module that consumes the answer |
| State | Section 11 vocabulary |

Fix the numbers at the start. In the source campaign one prototype was called #8 in its signed records and #12 in the index, and every later record had to explain it.

## 3. Seats and Ownership

| Seat | Owns |
|---|---|
| **Director** | Authorization. Rulings. The release of any real data. All Git. Every contact with stakeholders and outside parties |
| **Architect** | The index. The initiation brief for each prototype. Architectural review of the closure. Carry-forward into module contracts |
| **QA Lead** | Preparation. The contract. Independent expected results. The Engineer's prompts. Independent verification. Rework. The technical verdict and the closure record |
| **Engineer** | The Stage 0 challenge. The build. Self-verification. The handoff package. Facts and counts |
| **QA Executor** | Used only when an independent exercise needs a second, uninformed performer. Not routine |

Two rules hold the seats apart:

- **The Engineer writes facts and counts. The QA Lead writes what they mean.** Recommendations and the closure are never the Engineer's.
- **Business decisions belong to people.** No seat settles one by engineering, and agreement between AI seats does not establish that a business rule is right.

After the Director has ruled on a prototype's scope, the QA Lead coordinates the Engineer directly through the Director and returns to the Director only for: a real-data release, a genuine business decision, a material scope change, or a safety finding. *(Ruled in the source campaign.)*

## 4. Lifecycle

| Stage | Owner and action | Exit evidence |
|---|---|---|
| **Initiation** | Architect writes the brief. Director authorizes | The brief: question, scope, parts, constraints, deliverables |
| **Preparation** | QA Lead recovers every source, reconciles older documents against later rulings, lists what earlier prototypes already settle, and lists the decisions needed | Prep record |
| **Rulings** | Director rules on the prep's decisions | Rulings recorded, in the Director's words |
| **Contract** | QA Lead writes the contract, builds the fixtures, and produces independent expected results (section 6) | Contract, QA inputs package with checksum |
| **Stage 0** | Engineer reads everything and challenges the contract before building | Stage 0 report |
| **Build** | Engineer builds, self-verifies, runs the controls, packages | Handoff candidate, sidecar, clean-extraction transcript |
| **Verification** | QA Lead verifies independently on a separate machine (section 10) | Verdict |
| **Rework** *(conditional)* | One consolidated assignment. Engineer repairs. QA Lead re-verifies | New candidate, re-verification |
| **Closure** | QA Lead issues the closure record. Architect reviews. Director accepts for storage | Closure record; Director's disposition |
| **Storage** | Director stores the close-out set privately | Archival inventory in the closure |
| **Carry-forward** | Architect moves findings, fixtures and decisions into the consuming module's contract | Phase mapping in the closure |

The order **prep → rulings → contract → Stage 0 → build** is the method. Skipping preparation is what produces a contract that contradicts an earlier ruling.

## 5. The Contract

One document, self-contained, saved unchanged inside the handoff. It states:

1. **The question**, and what the prototype can and cannot show.
2. **Parts**, split by what each depends on (section 7), and which are released.
3. **Boundaries**: data, network, tools, repositories, credentials, commits.
4. **What is already settled**, with its source, and what stays open.
5. **The rules**, exact enough that two people building separately get the same bytes.
6. **Experimental baselines**: every point the records do not decide, marked, with its register entry.
7. **Required runs and output files**, with column order and row order.
8. **Acceptance criteria**, each with an identifier.
9. **Controls**: the wrong-expectation control and the named planted defects.
10. **The handoff's contents.**
11. **Stops**: the conditions under which the Engineer stops and reports.
12. **A glossary.**

Three rules for the author, each learned from a failure:

- **Cite only what the Engineer has been given.** If the contract names a document, that document is inside the QA inputs package. Twice in the source campaign a contract pointed at a document the Engineer never had.
- **State where each fact was read.** A contract that asserts something about a machine, a file or an earlier ruling names the source.
- **Say it once.** Two sentences about the same rule will eventually disagree. Most Stage 0 findings were this.

## 6. Independent Expectations

The QA Lead produces the answers **before** the Engineer builds, by a separate route.

| Element | What it is | Why |
|---|---|---|
| **Reference program** | The QA Lead's own implementation of the contract. Never shipped | Two independent builds agreeing is the evidence |
| **Anchor** | The reference is first checked against results already banked by an earlier prototype | A new reference can be wrong too |
| **Expected files** | Issued with the contract, one per required output | The Engineer knows the target exactly |
| **Hidden set** | A second data set with other values and the same kinds of case. Not issued | Shows the build was not fitted to the issued answers |
| **Wrong-expectation control** | One expected value changed in a copy must fail the suite | Shows the comparison can fail |
| **Planted defects** | Named bugs, each planted in a copy and shown to fail a named criterion | Shows each test can catch what it exists to catch |
| **Fixture hashes first** | The Engineer records every fixture and expected hash before any code runs | Shows nothing was edited to fit |

Before issuing, the QA Lead runs the planted defects against her own reference and fixtures. A defect the fixtures cannot catch is a hole in the fixtures.

Where the Engineer works on real data the QA Lead may not show, she computes the real expected results privately and compares on delivery. **Expected results for real data are never shipped.**

## 7. Data Rules

### 7.1 Synthetic first

Every prototype starts on made-up data. Made-up values are unmistakable: invented names, identifiers that belong to nothing, dates outside the working period.

### 7.2 Split by dependency

| Part | Typical content | Depends on |
|---|---|---|
| **A** | The rules, on made-up data | Nothing |
| **B** | The quality of a real source | A real source and its release |
| **C** | Real data through the Part A rules, or a real system | Access, a sample, or a contract |

Each part is graded and can be closed alone. **A part that waits on an outside party never holds up a part that does not.** *(Ruled.)*

Never ask the Director to chase a stakeholder for something a fixture can model.

### 7.3 The release gate for a real source

No real source is analysed until all of these are done, in this order:

1. **Source confirmation**, or a written Director exception bound to the exact file by SHA-256. An exception is recorded as an exception, never as a confirmation nobody gave.
2. **Private placement**: the file sits in a private scratch folder outside every repository, under its original name. Never copied, moved, renamed or edited.
3. **A counts-only privacy scan** by a program. Nobody looks at the file. The scan reports counts and line numbers, never values.
4. **The Director reviews** the flagged lines himself.
5. **A written release** by the Director, in a file that carries the SHA-256.
6. **The program enforces it.** Every program that reads the source checks the release file and the file's hash first, and refuses with a fixed message otherwise. The refusal is demonstrated on stand-ins.

The Engineer never creates, edits or reads the release file's meaning into anything; the Director writes it.

### 7.4 Nothing real leaves

No value from a real source appears in a repository, a package, a report, a log or the console. Allowed: counts, row identifiers by line number, and vocabulary the contract lists.

A **sanitization check** runs over every file of every package: each distinct real value is searched for, and the check reports only the file, the line and the column the value came from. Scope it to the new files and the package; a closed package cannot be changed and scanning it only produces noise.

No patient information in any prototype. A hit that looks like one is a stop.

### 7.5 Collecting from a public source

- Record the permission as what it is. Keep these apart: verbal and relayed; a reproduction of written correspondence; an authenticated original. Keep the **activities** apart too: a one-time download, recurring collection, archive collection, commercial use, redistribution. Permission for one does not establish another.
- Fix the request plan before the run: every address, the count, the spacing, the size limits, the time window. No retries, no redirects followed, one run.
- Keep a ledger of every request, and hash every file on arrival.
- An unexpected response is a stop, never a workaround.

### 7.6 Exploratory numbers

A number from an early look is labelled exploratory until the contract's own rules reproduce it. When the formal number differs, report both and say why.

## 8. Environment and Isolation

- A dedicated prototype repository. Code stays untracked. **No commit and no push without the Director.**
- If that repository is public, nothing private ever enters it: no handoff ZIP, no raw source, no product source.
- Stores, outputs, raw files and package builds live in a private scratch folder outside every repository.
- No product database, no DEV or QA database, no env file, no credentials, no cloud commands.
- **The smallest environment that answers the question.** A scripting language's standard library is the default. A database is used only when the question is about database behaviour, and then: dedicated, local, throwaway, a non-superuser role, scripts that refuse every other database by name. *(The Director's isolation waiver conditions.)*
- **Network use is proven, not promised**: blocked, counted at zero, with a deliberate attempt refused and counted first.
- No installation without the Director.
- **A fresh Engineer session for each prototype.** A reused session carries the last prototype's assumptions.

## 9. The Handoff Package

One private ZIP, built outside the repository, with a `.sha256` sidecar and a clean-extraction transcript that reruns everything from the ZIP alone.

| Must contain | Note |
|---|---|
| `00_START_HERE.md` | Status, the question, the answer in about fifteen lines, **what was not met said first** |
| The contract and the QA inputs | Unchanged |
| The model, rules and findings documents | As built, in plain words |
| `FINDINGS.md` | Each finding labelled DOCUMENTED, OBSERVED, INFERRED or UNRESOLVED, and whether it rests on made-up or real data |
| `BUSINESS_DECISIONS_REGISTER.md` | Section 12 |
| A dependency register | What only an outside party can tell us |
| `ENGINEERING_REPORT.md` | What was built, what was hard, what was not done, every criterion with its evidence file |
| `VERDICTS` | Every criterion: PASS, FAIL or NOT RUN, with the reason |
| Scripts, results, evidence | With a README for the scripts |
| `SHA256SUMS.txt` | Every file except itself |

**Statements that must not blur.** Every summary page separates, each with its own status:

1. What the internal design shows.
2. What made-up data shows.
3. What real data or a real outside system shows: often NOT TESTED.
4. Production readiness: NOT ASSESSED.

A result on a source tested against itself, or on made-up data, is never described as an accuracy figure.

## 10. Verification by the QA Lead

On a machine other than the Engineer's, from a clean extraction outside any repository:

1. The ZIP's checksum against the sidecar.
2. A safe listing before extraction: no absolute paths, no parent references, no links.
3. Every file against the manifest.
4. The QA inputs and contract inside the package equal what was issued.
5. **Read the programs before running them.**
6. Compare every result with the expected files.
7. Run the Engineer's program, offline, on the **hidden set**.
8. Rerun the Engineer's suite and controls.
9. Where real data is involved: compare with the private expected results, and run a separate leak check.
10. Spot-check the documents' numbers against the result files.
11. Confirm the package is unchanged by the verification.

State plainly what was not seen. A QA Lead who never saw the real files says so in the closure.

**Every number in a closure's narrative is a number in one of its tables.** In the source campaign a closure described 278 results as silent errors when the evidence showed 258 silent and 20 flagged. The Architect's review caught it.

## 11. Dispositions

| Disposition | Meaning |
|---|---|
| **CLOSED — PASS** / **CLOSED — APPROVED TO STORE** | The question is answered and the package is the record |
| **CLOSED — PARTIAL** | Answered in part. Each unanswered part names what it needs |
| **CLOSED — BLOCKED** | Stopped by a named blocker before the question could be answered. What exists is stored |
| **PAUSED** | Waiting on a named outside input. A restart brief exists |
| **DEFERRED** (a part) | Not attempted, by instruction, until a named condition |
| **TECHNICALLY CLOSED** | Engineering and QA are complete. Business validation is a separate, pending status |

- **A justified PARTIAL is a good outcome. Never manufacture a PASS.** *(Ruled.)*
- Do not upgrade a verdict because one kind of evidence improved. Reclassify each original reason on its own.
- Do not penalize finished work for materials nobody could supply.
- **Reopen by supplement.** A reopened prototype gets an addendum to its contract and a supplemental closure that adds to the earlier one. Closed packages and issued records are never edited. A record found wrong is corrected by a new version that says what changed.

## 12. Business Decisions and Outside Dependencies

- Where the records do not decide a point, the contract sets an **experimental baseline**, marks it, and runs the alternatives as variants so the cost of each choice is visible.
- **`BUSINESS_DECISIONS_REGISTER.md`** lists every decision: the question, the owner, the baseline used, and the evidence. It distinguishes what a stakeholder actually said, quoted, from how the team read it.
- **Questions for a stakeholder carry the count that makes them matter**, and row identifiers where they help. Never real values.
- Questions are **consolidated** across prototypes for one review. They are not sent one at a time.
- A prepared request to an outside party is a draft until the Director sends it. No seat contacts a stakeholder or vendor.
- Historical proposals are not current terms. Invented layouts are never called a vendor's layout.

## 13. Working Through the Director

- Every instruction to the Engineer is **self-contained**: the full prompt in the message, and the same text as a file. Never "paste from my earlier message".
- Every paste-ready block names its recipient.
- Inputs travel as one ZIP with a sidecar into a known folder. The Director sends a picture of the folder; the QA Lead confirms before the prompt is pasted.
- Commands for the Director: one per block, explanation first.
- Where the Director must do something only he can, the QA Lead walks him through it one step at a time.
- Each closure ends with the decisions that are the Director's, and says when none is needed.

## 14. Storage

The close-out set for each prototype: the handoff ZIP, its sidecar, the clean-extraction transcript, the QA inputs and sidecar, the contract and addenda, the prompts, the prep record, the closure, and the authority documents. The closure carries the inventory with hashes.

- A prototype with parts is stored in parts. A supplemental closure goes in a new part beside the earlier ones.
- Private storage only.
- **Never stored with the set:** a real source file, a release file, credentials.
- Retention of a real source in scratch is a Director decision with a review date.

## 15. Carry-Forward

The closure maps what the prototype gives to the module that takes it:

| From the prototype | Becomes |
|---|---|
| Findings | Requirements or constraints in the module contract |
| Expected files and planted defects | Regression fixtures, once hardened |
| Experimental baselines | Open decisions in the module's contract, with their evidence |
| Architectural carry-forward | Proposed requirements, marked pending business confirmation |
| Dependency register | The checklist for the outside party |
| Code | A working model to read. Not code to copy |

## 16. Anti-Patterns

| Do not | Because |
|---|---|
| Wait for a stakeholder before starting anything | Part A almost never needs them |
| Let the Engineer grade the work | The same assumption is in the build and the test |
| Ship expected results for real data | The private comparison is the independent check |
| Call a self-match or a made-up result "accuracy" | It measures the fixture |
| Settle a business rule to get a green run | The decision silently becomes the product |
| Edit a closed package | Its checksum is the record |
| Fix an ambiguity by picking a reading | Stage 0 exists to surface it |
| Reuse an Engineer session across prototypes | Old assumptions leak |
| Add a database "to be safe" | It adds isolation work and answers nothing |
| Describe permission more strongly than the evidence | It is quoted later as fact |
| Round a discrepancy away | A one-cent difference is a discrepancy |

## 17. Checklists

**Before the contract is issued**

- [ ] Every source recovered, and conflicts with later rulings resolved in writing
- [ ] What earlier prototypes settle is listed and reused
- [ ] Director rulings recorded
- [ ] Every document the contract names is in the QA inputs package
- [ ] Reference checked against a banked result
- [ ] Planted defects each caught by the fixtures
- [ ] Hidden set built
- [ ] QA inputs packed, checksum recorded, expected results reproduced from the packed copy

**Before the prompt is pasted**

- [ ] ZIP and sidecar are in the folder, confirmed by a picture
- [ ] The prompt is self-contained and names its recipient
- [ ] A fresh Engineer session
- [ ] Any release gate is either satisfied or the prompt says to stop at it

**Before the closure is issued**

- [ ] Verification steps 1 to 11 of section 10
- [ ] Every narrative number is in a table
- [ ] Stage 0 points each ruled
- [ ] Findings against the QA Lead recorded as such
- [ ] The statements of section 9 separated
- [ ] Director decisions listed, or "none needed"
- [ ] Archival inventory with hashes

## 18. Version History

| Version | Date | Change |
|---|---|---|
| 0.1 (candidate) | 2026-12-24 | New document proposed for the Hub. Written from the Cyber Pharma pre-Phase 5 prototype campaign. Awaits Director ruling and DocSet Sync. Doctrine candidates behind each rule are in `CYPH_P7_PROTOTYPES_QA_DOCTRINE_JOURNAL.md` |
