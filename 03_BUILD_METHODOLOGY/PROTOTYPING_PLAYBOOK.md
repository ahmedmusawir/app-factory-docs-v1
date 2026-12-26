# PROTOTYPING PLAYBOOK
## Prototypes — Answering One Question with Evidence Before a Module Is Built

> **Version:** 1.1 · **Date:** 2026-12-26 · **Status:** Active
> **Tier:** 3 — Build Methodology · **Pairs with:** `SOFTWARE_FACTORY_PLAYBOOK.md`, `ARCHITECT_PLAYBOOK.md`, `ENGINEER_PLAYBOOK.md`, `QA_PLAYBOOK.md`, `QAM_PLAYBOOK.md`, `TESTING_PLAYBOOK.md`
> **Owner:** Stark Industries App Factory
> **Provenance:** Merged by DocSet Sync `SYNC_2026-12-24_cyber-pharma-field-learnings` from two candidate playbooks received on 2026-12-24, both preserved as received in that run's intake snapshot. One was written by the QA Lead seat from a twelve-prototype campaign on a production project, 30 November to 24 December 2026. The other was written for the Architect seat. The six points on which they disagreed were reconciled under Director rulings K-02 and K-21 of 2026-12-24. Persona names are replaced by seats. Where a rule was ruled by the Director during the source campaign it says "(Ruled.)"; where it is practice that worked, it carries no mark.

---

## 1. What a Prototype Is

A **prototype** answers one explicit question with evidence, before a build module depends on the answer. It is cheap to run, private, and thrown away as code. What it leaves behind is a finding, a set of expected results, and a list of decisions somebody must make.

A prototype is **not** a module. It has no module identity, no QAM, no Gate Q and no Gate D. It is verified against its contract by an independent seat (sections 6 and 11): lightweight, contract-based verification without full QAM certification. That verification is explicit: a defined experimental objective, a frozen contract, success and failure criteria, appropriate isolation, authorized data and execution boundaries, verification evidence, results and a disposition, and transfer into subsequent engineering when relevant. It ships nothing. It approves nothing for DEV, QA or production. **Prototype code is not product code**: it needs deliberate review and hardening before any product use.

This playbook supplements the Factory's existing module and handoff rules. It replaces none of them. Every new Factory module still includes its complete module-specific QAM from authoring (`QAM_PLAYBOOK.md` §1). Never infer a waiver from a past lab's staffing. The live-operation and data-release controls of sections 7 and 8 apply in full, independently of this lightweight verification.

Success means the question is answered honestly. "It cannot be done yet, and here is exactly why" is a successful prototype.

**Stop when the question is answered.** A prototype that keeps growing has become an unplanned module.

## 2. When to Prototype

**Start here.** Name the decision, the person who owns it and the module that will use it. Write down what you would do differently if the result went the other way. If neither outcome changes the build, skip the experiment.

Prototype when a build module would otherwise rest on a guess about:

- an outside system: its fields, limits, access rules, history;
- a calculation or rule whose exact behaviour is disputed or unproven;
- data whose real shape, quality or rights are unknown;
- a design choice that is expensive to reverse once built;
- reuse of something already built, where what it really does is unverified.

Do not prototype what a recon read can settle, or what the contract can simply decide. Decide how much work the question deserves:

| Situation | Smallest useful action | Exit |
|---|---|---|
| Existing evidence answers the exact question | Check its version, assumptions and permitted reuse | Link it to the consuming requirement |
| An ordinary implementation choice can be reversed cheaply | Resolve in engineering recon | Record the choice in engineering recon |
| A calculation, external dependency or irreversible design choice could undermine several features | Run a bounded prototype before committing the affected design | Transfer evidence and remaining decisions |
| Access or a commercial decision is missing | Split independent and dependent work | Finish offline work and state what unlocks each deferred claim |
| The business owner must choose between valid outcomes | Demonstrate consequences on agreed examples | Record the alternatives and obtain a ruling before product acceptance |

Run one experiment or a campaign as needed. For a large application, run prototypes as a **campaign** before the phase that consumes them. A campaign can span product phases. The Architect keeps one **prototype index**:

| Column | Content |
|---|---|
| Name | `PROTO-<TOPIC>`. Permanent. This is the prototype's identity |
| Number | Display order. Fixed in every signed record once used; never reused |
| Question | One sentence |
| Evidence required | What would answer it |
| Feeds | The module that consumes the answer |
| State | Section 12 vocabulary |

Use a permanent name such as PROTO-REPORT-EXPORT and keep old numbers as aliases. Fix the numbers at the start. Signed records that carry a wrong number stand as issued and are explained, not edited. Never overwrite history to match today's tracker.

## 3. Seats and Ownership

| Seat | Owns |
|---|---|
| **Director** | Authorization. Rulings. The release of any real data. All Git. Every contact with stakeholders and outside parties. Effects, exceptions, source handling and retention |
| **Architect** | The index. The initiation brief for each prototype. The build decision, its dependencies and the receiving acceptance test. Validating and freezing the contract. Architectural review of the closure. Carry-forward into module contracts |
| **QA Lead** | Preparation. Drafting the contract. Independent expected results. The Engineer's prompts. Independent verification. Rework. The technical verdict and the closure record |
| **Engineer** | The Stage 0 challenge. The build. Self-verification. The handoff package. Facts and counts |
| **QA Executor** | Assigned only when an independent exercise needs a second, uninformed performer. Not routine |
| **Business owner** | Business meanings. An algorithm that produces a convenient answer does not settle policy |

Three rules hold the seats apart:

- **The Engineer writes facts and counts. The QA Lead writes what they mean.** Recommendations and the closure are never the Engineer's. Self-tests establish readiness.
- **The QA Lead drafts the contract; the Architect validates and freezes it** before implementation. The seat that wrote the contract does not also freeze it.
- **Business decisions belong to people.** No seat settles one by engineering, and agreement between AI seats does not establish that a business rule is right.

A recorded release covers only its stated people, target, data, time and limits. After the Director has ruled on a prototype's scope, the QA Lead coordinates the Engineer directly through the Director and returns to the Director only for: a real-data release, a genuine business decision, a material scope change, or a safety finding. (Ruled.)

## 4. Lifecycle

| Stage | Owner and action | Exit evidence |
|---|---|---|
| **Initiation** | Architect writes the brief. Director authorizes | The brief: question, scope, parts, constraints, deliverables |
| **Preparation** | QA Lead recovers every source, reconciles older documents against later rulings, lists what earlier prototypes already settle, and lists the decisions needed | Prep record |
| **Rulings** | Director rules on the prep's decisions | Rulings recorded, in the Director's words |
| **Contract** | QA Lead drafts the contract, builds the fixtures, and produces independent expected results (section 6). Architect validates and freezes the contract | Frozen contract, QA inputs package with checksum |
| **Stage 0** | Engineer reads everything and challenges the contract before building | Stage 0 report |
| **Build** | Engineer builds, self-verifies, runs the controls, packages | Handoff candidate, sidecar, clean-extraction transcript |
| **Verification** | QA Lead verifies independently on a separate machine (section 11) | Verdict |
| **Rework** *(conditional)* | One consolidated assignment. Engineer repairs. QA Lead re-verifies | New candidate, re-verification |
| **Closure** | QA Lead issues the closure record. Architect reviews. Director accepts for storage | Closure record; Director's disposition |
| **Storage** | Director stores the close-out set privately | Archival inventory in the closure |
| **Carry-forward** | Architect moves findings, fixtures and decisions into the consuming module's contract | Phase mapping in the closure |

The order **prep → rulings → contract → Stage 0 → build** is the method. Skipping preparation is what produces a contract that contradicts an earlier ruling.

**Stage 0** asks Engineering to find contradictions, missing attachments, impossible checks, unsafe effects and unsupported runtime assumptions. Demonstrate readiness on disposable inputs. A defect that makes the expected results wrong is a stop. Resolve material gaps by versioned addendum, preserving the original and listing affected checks. Continue unrelated authorized work. In this playbook Stage 0 means this contract challenge; it is not the recon stage that opens a module run.

## 5. The Contract

One document, self-contained, saved unchanged inside the handoff. It states:

1. **The question**, and what the prototype can and cannot show.
2. **Parts**, split by what each depends on (section 7), and which are released.
3. **Boundaries**: data, network, tools, repositories, credentials, commits.
4. **A time or effort limit**, with both a success exit and a stop condition.
5. **What is already settled**, with its source, and what stays open.
6. **The rules**, exact enough that two people building separately get the same bytes.
7. **Experimental baselines**: every point the records do not decide, marked, with its register entry.
8. **Required runs and output files**, with column order and row order.
9. **Acceptance criteria**, each with an identifier.
10. **Controls**: the wrong-expectation control and the named planted defects.
11. **The handoff's contents.**
12. **Stops**: the conditions under which the Engineer stops and reports.
13. **A glossary.**

Give each test an ID, inputs, exact expected behavior, comparison method, failure signal, evidence location and destination. Specify units, tolerance, missing values, date boundaries and ordering where relevant. Mark exploratory observations separately.

Inventory the actual sources. For each, record identity, checksum or revision, origin, owner, allowed use, location, retention and missing material. For credentials use opaque references only. Never record secret values or credential hashes.

Four rules for the author, each learned from a failure:

- **Cite only what the Engineer has been given.** If the contract names a document, that document is inside the QA inputs package. Verify the recipient has each required artifact. If one is missing, stop dependent checks and continue independent work. A filename in a prompt is insufficient.
- **State where each fact was read.** A contract that asserts something about a machine, a file or an earlier ruling names the source.
- **Say it once.** Two sentences about the same rule will eventually disagree.
- **Name the fixture.** For each rule the contract names the fixture that exercises it, or marks it "not exercised" so the reader knows it is untested.

Use `_PROTOTYPING/templates/CONTRACT.md`, at the Hub root. Maintain one decision register across the campaign. Combine repeated stakeholder questions and show the consequences of each answer.

## 6. Independent Expectations

The QA Lead produces the answers **before** the Engineer builds, by a separate route. Freeze QA expectations before implementation. Record a dated digest and separate public fixtures from hidden probes.

| Element | What it is | Why |
|---|---|---|
| **Reference program** | The QA Lead's own implementation of the contract. Never shipped | Two independent builds agreeing is the evidence |
| **Anchor** | The reference is first checked against results already banked by an earlier prototype | A new reference can be wrong too |
| **Expected files** | Issued with the contract, one per required output | The Engineer knows the target exactly |
| **Hidden set** | A second data set with other values and the same kinds of case. Not issued | Shows the build was not fitted to the issued answers |
| **Wrong-expectation control** | One expected value changed in a copy must fail the suite | Shows the comparison can fail |
| **Planted defects** | Named bugs, each planted in a copy and shown to fail a named criterion | Shows each test can catch what it exists to catch |
| **Fixture hashes first** | The Engineer records every fixture and expected hash before any code runs | Shows nothing was edited to fit |

Use hand-worked examples or an independent program derived from the rule. Reusing the candidate's own function to calculate its expected output defeats this check. Before issuing, the QA Lead runs the planted defects against the reference and the fixtures. A defect the fixtures cannot catch is a hole in the fixtures.

Where the Engineer works on real data the QA Lead may not show, the QA Lead computes the real expected results privately and compares on delivery. **Expected results for real data are never shipped.**

## 7. Data Rules

### 7.1 Synthetic first

Every prototype starts on made-up data. Made-up values are unmistakable: invented names, identifiers that belong to nothing, dates outside the working period.

### 7.2 Split by dependency

Divide work only where evidence or authority changes. A small experiment can have one part.

| Part | Typical content | Depends on |
|---|---|---|
| **A** | The rules, on made-up data | Nothing |
| **B** | The quality of a real source | A real source and its release |
| **C** | Real data through the Part A rules, or a real system | Access, a sample, or a contract |

Each part is graded and can be closed alone. **A part that waits on an outside party never holds up a part that does not.** (Ruled.)

Never ask the Director to chase a stakeholder for something a fixture can model.

### 7.3 The release gate for a real source

No real source is analysed until all of these are done, in this order:

1. **Source confirmation**, or a written Director exception bound to the exact file by SHA-256. An exception is recorded as an exception, never as a confirmation nobody gave.
2. **Private placement**: the file sits in a private scratch folder outside every repository, under its original name. Never copied, moved, renamed or edited.
3. **A counts-only privacy scan** by a program. Nobody looks at the file. The scan reports counts and line numbers, never values. If a privacy scan is required, authorize that limited read separately. That authorization is written by the Director and bound to the file by SHA-256, and the scan program checks it and the file's hash before it reads, and refuses otherwise.
4. **The Director reviews** the flagged lines himself.
5. **A written release** by the Director, in a file that carries the SHA-256.
6. **The program enforces it.** Every program that reads the source checks the release file and the file's hash first, and refuses with a fixed message otherwise. The refusal is demonstrated on stand-ins. The scan in step 3 is the one exception: it runs before the release exists and checks its own authorization instead.

The Engineer never creates or edits the release file; the Director writes it. A transfer, manual inspection or prior approval for a different file confers no broader permission. If access happened early, stop affected work, record the deviation and assess exposure. Never backdate permission.

### 7.4 Nothing real leaves

No value from a real source appears in a repository, a package, a report, a log or the console. Allowed: counts, row identifiers by line number, and vocabulary the contract lists.

A **sanitization check** runs over every file of every package: each distinct real value is searched for, and the check reports only the file, the line and the column the value came from. Scope it to the new files and the package; a closed package cannot be changed and scanning it only produces noise.

Keep restricted originals, credentials, raw responses, release files and private QA answers outside the shareable bundle. Use an allowlist for evidence exports. If a release check errors, withhold output. Investigate every hit, document false positives without revealing values, and rerun.

No regulated personal data in any prototype. A hit that looks like one is a stop.

### 7.5 Collecting from a public source

- Record the permission as what it is. Keep these apart: verbal and relayed; a reproduction of written correspondence; an authenticated original. Keep the **activities** apart too: a one-time download, recurring collection, archive collection, commercial use, redistribution. Permission for one does not establish another.
- Fix the request plan before the run: every address, the count, the spacing, the size limits, the time window. No retries, no redirects followed, one run.
- Keep a ledger of every request, and hash every file on arrival.
- An unexpected response is a stop, never a workaround.

### 7.6 Exploratory numbers

A number from an early look is labelled exploratory until the contract's own rules reproduce it. When the formal number differs, report both and say why.

## 8. Environment, Isolation and Live Work

- A dedicated prototype repository. Code stays untracked. **No commit and no push without the Director.**
- If that repository is public, nothing private ever enters it: no handoff ZIP, no raw source, no product source.
- Stores, outputs, raw files and package builds live in a private scratch folder outside every repository.
- No product database, no DEV or QA database, no env file, no credentials, no cloud commands.
- **The smallest environment that answers the question.** A scripting language's standard library is the default. A database is used only when the question is about database behaviour, and then: dedicated, local, throwaway, a non-superuser role, scripts that refuse every other database by name.
- **Network use is proven, not promised**: blocked, counted at zero, with a deliberate attempt refused and counted first.
- No installation without the Director.
- **A fresh Engineer session for each prototype.** A reused session carries the last prototype's assumptions. (Ruled.)

Verify the actual target and permissions before writing. A familiar directory name is insufficient isolation.

For live work, record the environment, allowed action, maximum attempts, retry and redirect policy, expiry, stop conditions, owner and permitted output. Test the guard on substitutes first. Fail closed if the target or release differs. Count attempts durably before sending. Stop on an unexpected destination, privacy concern, rejection, rate limit or exhausted allowance per contract. Preserve the stop across restarts. A different environment needs its own authorization. Do not switch automatically. Resume only after the cause and new release are recorded. A remaining budget is not permission.

## 9. Executing and Challenging

- Prove a known baseline first. If it changes, explain the delta before grading new behavior.
- Run the smallest representative positive case, a boundary and a deliberate defect that must fail for the expected reason. A test that fails because a dependency is missing does not catch a calculation defect.
- Use the same implementation across synthetic and permitted source runs. Compare normalized outputs. Explain volatile timestamps or ordering. For asynchronous imports test duplicates, interruption, recovery and preservation of the last valid state.
- For financial work, specify arithmetic, rounding stage and units. Exercise near-boundaries and unresolved inputs. Preserve both the applicable date and the version known when the result was calculated. Retain enough permitted evidence to reproduce the old result.
- For matching, separate identity, classification, unresolved and ambiguous outcomes. Publish numerator, denominator, exclusions and sampling method. Self-matching a directory measures internal consistency. Accuracy needs independently labelled examples.
- For human workflows, exercise the actual recipient application and the entire return path. File creation, readability, user comprehension and successful re-import are distinct claims.
- Stop a comparison when expectations and evidence disagree. Preserve both results. Classify the problem as implementation, contract, fixture, QA checker, environment or open policy. Assign an owner. Correct the faulty side under a new version and rerun affected checks plus regression controls. Consolidate repairs against one candidate where possible.

## 10. The Handoff Package

One private ZIP, built outside the repository, with a `.sha256` sidecar and a clean-extraction transcript that reruns everything from the ZIP alone.

| Must contain | Note |
|---|---|
| `00_START_HERE.md` | Status, the question, the answer in about fifteen lines, **what was not met said first** |
| The contract and the QA inputs | Unchanged |
| The model, rules and findings documents | As built, in plain words |
| `FINDINGS.md` | Each finding labelled DOCUMENTED, OBSERVED, INFERRED or UNRESOLVED, and whether it rests on made-up or real data |
| `BUSINESS_DECISIONS_REGISTER.md` | Section 13 |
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

## 11. Verification by the QA Lead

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

State plainly what was not seen. A QA Lead who never saw the real files says so in the closure. Verify no unexpected writes or disclosures. Where replay is restricted, state the narrower evidence and limit the claim.

**Every number in a closure's narrative is a number in one of its tables.** The Architect's review of a closure is a standing step before the Director's disposition.

## 12. Dispositions

A prototype's result is recorded on four separate dimensions. They are never merged into one word.

| Dimension | Values and interpretation |
|---|---|
| Criterion | PASS with evidence, FAIL on contradiction, NOT RUN with cause, or DEFERRED with dependency and owner. An observation has no grade. |
| Prototype evidence | PASS when all required claims in scope are demonstrated. PARTIAL when useful findings stand but a required claim remains unresolved. FAIL when the tested proposition or a mandatory safety condition fails. BLOCKED when a named blocker stopped the work before the question could be answered. |
| Work status | ACTIVE while work continues. PAUSED if an intended run is stopped pending a named unblock; a restart brief exists. CLOSED when QA records the disposition and all residual items have owners and destinations. A part may be DEFERRED by instruction until a named condition. |
| Permission | Record separately what may be archived, transferred, deployed or tested next. APPROVED TO STORE is a permission, not a result. Technical closure grants no deployment or data rights. |

Business validation is a fifth, separate status. A prototype can be TECHNICALLY CLOSED — engineering and QA complete — while business validation is pending.

These labels describe research completeness only. They are not Gate Q verdicts (`QA_PLAYBOOK.md` §11). PARTIAL is never a QAM verdict.

- **A justified PARTIAL is a good outcome. Never manufacture a PASS.** (Ruled.)
- A failed proposition can be the answer the Architect needed. Preserve every failure even when the investigation is finished.
- Never shrink scope retroactively to manufacture a pass.
- An unexplained safety failure prevents release of affected materials.
- Do not upgrade a verdict because one kind of evidence improved. Reclassify each original reason on its own.
- Do not penalize finished work for materials nobody could supply.
- **Reopen by supplement.** Reopen only for changed evidence, a material defect or newly available scope. A reopened prototype gets an addendum to its contract and a supplemental closure that adds to the earlier one. Closed packages and issued records are never edited. A record found wrong is corrected by a new version that says what changed.

## 13. Business Decisions and Outside Dependencies

- Where the records do not decide a point, the contract sets an **experimental baseline**, marks it, and runs the alternatives as variants so the cost of each choice is visible.
- **`BUSINESS_DECISIONS_REGISTER.md`** lists every decision: the question, the owner, the baseline used, and the evidence. It distinguishes what a stakeholder actually said, quoted, from how the team read it.
- **Questions for a stakeholder carry the count that makes them matter**, and row identifiers where they help. Never real values.
- Questions are **consolidated** across prototypes for one review. They are not sent one at a time.
- A prepared request to an outside party is a draft until the Director sends it. No seat contacts a stakeholder or vendor.
- Historical proposals are not current terms. Invented layouts are never called a vendor's layout.

## 14. Working Through the Director

- Every instruction to the Engineer is **self-contained**: the full prompt in the message, and the same text as a file. Never "paste from my earlier message".
- Every paste-ready block names its recipient.
- Inputs travel as one ZIP with a sidecar into a known folder. The Director confirms the folder's contents; the QA Lead confirms before the prompt is pasted.
- Commands for the Director: one per block, explanation first.
- Where the Director must do something only he can, the QA Lead walks him through it one step at a time.
- Each closure ends with the decisions that are the Director's, and says when none is needed.

## 15. Storage

The close-out set for each prototype: the handoff ZIP, its sidecar, the clean-extraction transcript, the QA inputs and sidecar, the contract and addenda, the prompts, the prep record, the closure, and the authority documents. The closure carries the inventory with hashes.

- A prototype with parts is stored in parts. A supplemental closure goes in a new part beside the earlier ones.
- Private storage only.
- **Never stored with the set:** a real source file, a release file, credentials.
- Retention of a real source in scratch is a Director decision with a review date. At close, record actual retention locations, decision owner and review or deletion trigger.

## 16. Carry-Forward

The receiving team must be able to reproduce the finding and understand its limits. The closure maps what the prototype gives to the module that takes it:

| From the prototype | Becomes |
|---|---|
| Findings | Requirements or constraints in the module contract |
| Expected files and planted defects | Regression fixtures, once hardened |
| Experimental baselines | Open decisions in the module's contract, with their evidence |
| Architectural carry-forward | Proposed requirements, marked pending business confirmation |
| Dependency register | The checklist for the outside party |
| Code | A working model to read. Not code to copy |

For each finding write a receiving module, owner, rule or open decision, regression case, prerequisite and deadline relative to a build gate. The receiving Architect acknowledges each item in recon and maps it to the implementation contract and QAM. Escalate unassigned dependencies before promising scope. Revalidate any code reuse against product security, scale, integration and licensing requirements.

Close the campaign review by reconciling the index with original verdicts, listing stopped work, deduplicating business decisions and recording who must supply each missing proof. Report closed counts separately from product readiness. Promote reusable process lessons through Factory sync. Keep client-specific rules in their project.

See `_PROTOTYPING/examples/WORKED_EXAMPLE.md` for a trace from a report prototype to a product test. Use `_PROTOTYPING/templates/CLOSURE.md` and `_PROTOTYPING/templates/REGISTER.csv` for the return. These paths are from the Hub root.

## 17. Anti-Patterns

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

## 18. Checklists

**Before the contract is issued**

- [ ] Every source recovered, and conflicts with later rulings resolved in writing
- [ ] What earlier prototypes settle is listed and reused
- [ ] Director rulings recorded
- [ ] Every document the contract names is in the QA inputs package
- [ ] Reference checked against a banked result
- [ ] Planted defects each caught by the fixtures
- [ ] Hidden set built
- [ ] QA inputs packed, checksum recorded, expected results reproduced from the packed copy
- [ ] Contract validated and frozen by the Architect

**Before the prompt is pasted**

- [ ] ZIP and sidecar are in the folder, confirmed by the Director
- [ ] The prompt is self-contained and names its recipient
- [ ] A fresh Engineer session
- [ ] Any release gate is either satisfied or the prompt says to stop at it

**Before the closure is issued**

- [ ] Verification steps 1 to 11 of section 11
- [ ] Every narrative number is in a table
- [ ] Stage 0 points each ruled
- [ ] Findings against the QA Lead recorded as such
- [ ] The statements of section 10 separated
- [ ] Director decisions listed, or "none needed"
- [ ] Archival inventory with hashes

## 19. Version History

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-24 | New doc entering Hub. Merged from two candidate playbooks received 2026-12-24 (Director ruling K-01), with their six disagreements reconciled under Director rulings K-02 and K-21: a prototype is not a module and is verified against its contract without full QAM certification; the QA Lead drafts and the Architect freezes the contract; the permanent `PROTO-<TOPIC>` name is the identity and numbers are fixed aliases; dispositions are recorded on separate dimensions; the QA Executor is assigned only when needed; landed as 1.0, Active. Project-specific detail generalized. [IN-2026-12-24-005, -006, -084 … -105] |
| 1.1 | 2026-12-26 | Two pointer sentences, in sections 5 and 16, to the contract, closure and register templates and the worked example, now installed at the Hub root under `_PROTOTYPING/templates/` and `_PROTOTYPING/examples/`. The four files were missing on 2026-12-24 (GAP-2026-12-24-05). No rule changed. [IN-2026-12-26-02] |
