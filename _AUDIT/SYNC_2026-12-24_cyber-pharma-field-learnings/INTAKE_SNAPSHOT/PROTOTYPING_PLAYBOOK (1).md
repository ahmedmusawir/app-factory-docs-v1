# Prototyping playbook
**Stark Industries · App Factory · Build methodology · v1.0 · 24 December 2026**

An Architect uses this playbook when an unanswered question could change a build decision. A prototype ends when the team has enough evidence to make that decision or can name exactly what evidence is missing. The receiving team must be able to reproduce the finding and understand its limits.

**Start here.** Name the decision, the person who owns it and the module that will use it. Write down what you would do differently if the result went the other way. If neither outcome changes the build, skip the experiment.

## 1. Decide how much work the question deserves

| Situation | Smallest useful action | Exit |
|---|---|---|
| Existing evidence answers the exact question | Check its version, assumptions and permitted reuse | Link it to the consuming requirement |
| An ordinary implementation choice can be reversed cheaply | Resolve in engineering recon | Record the choice in E1 |
| A calculation, external dependency or irreversible design choice could undermine several features | Run a bounded prototype before committing the affected design | Transfer evidence and remaining decisions |
| Access or a commercial decision is missing | Split independent and dependent work | Finish offline work and state what unlocks each deferred claim |
| The business owner must choose between valid outcomes | Demonstrate consequences on agreed examples | Record the alternatives and obtain a ruling before product acceptance |

Run one experiment or a campaign as needed. A campaign can span product phases. Its sequence numbers are display order. Use a permanent name such as PROTO-REPORT-EXPORT and keep old numbers as aliases. Never overwrite history to match today's tracker.

## 2. Establish responsibility and scope

- **Director** owns effects, exceptions, business escalation, source handling, retention and Git authority. A recorded release covers only its stated people, target, data, time and limits.
- **Architect** defines the build decision, dependencies and receiving acceptance test. Check the existing plan and earlier closures first.
- **QA Lead** specifies measurable criteria, creates independent expectations and judges results. Keep private probes separate from the Engineer's package.
- **Engineer** challenges the contract, implements the experiment and supplies factual results, controls and replay instructions. Self-tests establish readiness.
- **QA Executor** independently challenges and runs the approved plan when assigned. The Lead adjudicates. Preserve the ordinary QAM seat rules and any recorded exceptions.
- **Business owner** resolves business meanings. An algorithm that produces a convenient answer does not settle policy.

PROTO is a naming convention for an experiment. This playbook supplements the Factory's existing module and handoff rules. Every new Factory module includes its complete module-specific QAM from authoring. For ordinary QA, Q1 produces an independent plan and stops. Q2 starts after QA Lead approval of that plan and Director release of that candidate. Keep engineering recon and execution distinct from Q1 and Q2. Never infer a waiver from a past lab's staffing. Product Gate Q and deployed verification at Gate D remain separate.

## 3. Open the contract before building

1. Record the question, alternative designs, smallest decisive input, assumptions, excluded effects and a time or effort limit. Include both a success exit and a stop condition.
2. Inventory the actual sources. For each, record identity, checksum or revision, origin, owner, allowed use, location, retention and missing material. For credentials use opaque references only. Never record secret values or credential hashes. Verify the recipient has each required artifact. If one is missing, stop dependent checks and continue independent work. A filename in a prompt is insufficient.
3. Divide work only where evidence or authority changes. For example, A defines a common model, B exercises invented feeds, C checks a licensed sample. A and B may close while C waits. A small experiment can have one part.
4. Give each test an ID, inputs, exact expected behavior, comparison method, failure signal, evidence location and destination. Specify units, tolerance, missing values, date boundaries and ordering where relevant. Mark exploratory observations separately.
5. Freeze QA expectations before implementation. Use hand-worked examples or an independent program derived from the rule. Record a dated digest and separate public fixtures from hidden probes. Reusing the candidate's own function to calculate its expected output defeats this check.
6. **Stage 0** asks Engineering to find contradictions, missing attachments, impossible checks, unsafe effects and unsupported runtime assumptions. Demonstrate readiness on disposable inputs. Resolve material gaps by versioned addendum, preserving the original and listing affected checks. Continue unrelated authorized work.

The Architect validates and freezes the complete contract, including any QA-authored draft, before implementation. Use templates/CONTRACT.md. Maintain one decision register across the campaign. Combine repeated stakeholder questions and show the consequences of each answer.

## 4. Control data and side effects

Start with invented inputs, no network and disposable local state. Use the smallest runtime that can answer the question. A database is justified when database behavior matters. Verify the actual target and permissions before writing. Keep product credentials and shared stores inaccessible. A familiar directory name is insufficient isolation.

For a controlled source, document the applicable authorization and handling rules first. If a privacy scan is required, authorize that limited read separately. Report counts only. The Director reviews flagged material privately and releases the specific file digest for the specified analysis. A transfer, manual inspection or prior approval for a different file confers no broader permission. If access happened early, stop affected work, record the deviation and assess exposure. Never backdate permission.

For live work, record the environment, allowed action, maximum attempts, retry and redirect policy, expiry, stop conditions, owner and permitted output. Test the guard on substitutes first. Fail closed if the target or release differs. Count attempts durably before sending. Stop on an unexpected destination, privacy concern, rejection, rate limit or exhausted allowance per contract. Preserve the stop across restarts. A different environment needs its own authorization. Do not switch automatically. Resume only after the cause and new release are recorded. A remaining budget is not permission.

Keep restricted originals, credentials, raw responses, release files and private QA answers outside the shareable bundle. Use an allowlist for evidence exports. If a release check errors, withhold output. Investigate every hit, document false positives without revealing values, and rerun. At close, record actual retention locations, decision owner and review or deletion trigger.

## 5. Execute and challenge

- Prove a known baseline first. If it changes, explain the delta before grading new behavior.
- Run the smallest representative positive case, a boundary and a deliberate defect that must fail for the expected reason. A test that fails because a dependency is missing does not catch a calculation defect.
- Use the same implementation across synthetic and permitted source runs. Compare normalized outputs. Explain volatile timestamps or ordering. For asynchronous imports test duplicates, interruption, recovery and preservation of the last valid state.
- For financial work, specify arithmetic, rounding stage and units. Exercise near-boundaries and unresolved inputs. Preserve both the applicable date and the version known when the result was calculated. Retain enough permitted evidence to reproduce the old result.
- For matching, separate identity, classification, unresolved and ambiguous outcomes. Publish numerator, denominator, exclusions and sampling method. Self-matching a directory measures internal consistency. Claims accuracy needs independently labelled claims.
- For human workflows, exercise the actual recipient application and the entire return path. File creation, readability, user comprehension and successful re-import are distinct claims.
- Stop a comparison when expectations and evidence disagree. Preserve both results. Classify the problem as implementation, contract, fixture, QA checker, environment or open policy. Assign an owner. Correct the faulty side under a new version and rerun affected checks plus regression controls. Consolidate repairs against one candidate where possible.

## 6. Independent review and closure

Engineering returns the candidate digest, manifest, runtime, input identities, reproducible commands, expected and actual results, control failures and limitations. Before accepting it, QA verifies archive safety, checksum, manifest and extraction into a clean location. Replay from the delivered files, run a withheld case or independent observation and check the recipient's workflow. Verify no unexpected writes or disclosures. Where replay is restricted, state the narrower evidence and limit the claim.

| Dimension | Values and interpretation |
|---|---|
| Criterion | PASS with evidence, FAIL on contradiction, NOT RUN with cause, or DEFERRED with dependency and owner. An observation has no grade. |
| Prototype evidence only | PASS when all required claims in scope are demonstrated. PARTIAL when useful findings stand but a required claim remains unresolved. FAIL when the tested proposition or a mandatory safety condition fails. Preserve every failure even when the investigation is finished. |
| Work status | ACTIVE while work continues. PAUSED if an intended run is stopped pending a named unblock. CLOSED when QA records the disposition and all residual items have owners and destinations. |
| Permission | Record separately what may be archived, transferred, deployed or tested next. Technical closure grants no deployment or data rights. |

These labels describe research completeness only. Keep the governing QAM §14 verdict, cleanup and certification records separately. PARTIAL is never a QAM verdict.

A failed proposition can be the answer the Architect needed. An unexplained safety failure prevents release of affected materials. Never shrink scope retroactively to manufacture a pass.

The Lead signs a separate closure pointing to the immutable candidate digest. The Architect accepts or challenges the implications. The Director records storage and retention decisions. Reopen only for changed evidence, a material defect or newly available scope. Add a supplement identifying which findings change and which stand. Leave approved archives untouched.

## 7. Transfer to the permanent build

For each finding write a receiving module, owner, rule or open decision, regression case, prerequisite and deadline relative to a build gate. The receiving Architect acknowledges each item in recon and maps it to the implementation contract and QAM. Escalate unassigned dependencies before promising scope. Revalidate any code reuse against product security, scale, integration and licensing requirements.

Close the campaign review by reconciling the index with original verdicts, listing stopped work, deduplicating business decisions and recording who must supply each missing proof. Report closed counts separately from product readiness. Promote reusable process lessons through Factory sync. Keep client-specific rules in their project.

See WORKED_EXAMPLE.md for a trace from a report prototype to a product test. Use templates/CLOSURE.md and templates/REGISTER.csv for the return.
