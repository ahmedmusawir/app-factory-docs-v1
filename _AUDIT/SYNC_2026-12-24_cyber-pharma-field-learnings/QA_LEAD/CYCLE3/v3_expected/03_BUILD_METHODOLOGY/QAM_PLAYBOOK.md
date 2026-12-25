# QAM PLAYBOOK
## Mandatory module packaging and two-shot independent QA

> **Version:** 1.1 · **Date:** 2026-12-25 · **Status:** Active
> **Tier:** 3 — Build Methodology · **Pairs with:** `QA_PLAYBOOK.md`, `SOFTWARE_FACTORY_PLAYBOOK.md`, `RRM_PLAYBOOK.md`, `ABM_PLAYBOOK.md`, `APBM_PLAYBOOK.md`, `FFM_PLAYBOOK.md`, `BUG_FIX_PLAYBOOK.md`, `FEAT_PLAYBOOK.md`, `HANDOFF_PACKAGE_PLAYBOOK.md`, `ARCHITECT_PLAYBOOK.md`, `ENGINEER_PLAYBOOK.md`, `DEPLOYMENT_PLAYBOOK.md`, `TESTING_PLAYBOOK.md`
> **Owner:** QA Lead authors and maintains this playbook (Director ruling RUL-01, 2026-10-14) · Stark Industries App Factory
> **Provenance:** Director-approved source, the intake file `QAM_PLAYBOOK_v1_0` (authoring seat QA Lead / JARVIS, 2026-10-14; SHA-256 `97e111e2a495f9a3fe65f50213e6f2ba68c8e5e963f3d23493b1ee99ad35c897`; preserved as received in INTAKE_SNAPSHOT/factory-intake/). Audience: module-writing Architects, Engineers, QA Leads and QA Executors. The source text is preserved verbatim except the integration substitutions listed in the Version History; the paired Factory documents must be reconciled and verified in this sync before a completion claim.
> **Template set:** `03_BUILD_METHODOLOGY/_templates/QAM/` — set v0.3 accepted by the QA Lead (ACCEPT WITH EXACT AMENDMENTS, 2026-10-14) with standing requirements QAM-SR v1.0; set v0.4 additions approved by the Director (2026-12-24) and not yet reviewed by the QA Lead; set version and review status recorded in its `README.md`.

---

## 1. The rule every Architect must understand

**Every new Factory module MUST contain a complete, module-specific `QAM/` from initial authoring.** This applies to ABM, APBM, RRM, FFM, TRM, FIX, FEAT and future module types. The module's scope changes the tests; it does not remove QAM.

This rule governs modules newly authored after the Director's ruling of 2026-10-14. Modules already in flight on that date keep their recorded sequence until amended through their own ruling lane.

**Every ordinary QA engagement has TWO planned execution shots:**

1. **Q1 — independent recon and test planning.** The QA Executor checks readiness, reads the contract, challenges the Engineer's claims and writes the proposed test plan. It returns one indexed review package and stops for the QA Lead.
2. **Q2 — independent QA execution.** After the QA Lead approves that specific plan and the Director releases the candidate, the QA Executor executes the approved work continuously and returns one indexed result package.

**Repair and retest are conditional, after findings.** They are not mandatory extra shots. QA Lead adjudication, cleanup, certification, Architect closeout and Director Git actions still exist. Two-shot QA does not mean two messages from module creation through merge, and it never means ignoring a genuine stop condition.

The practical Director experience is: place one complete module pack, let Engineering finish its handoff, establish the QA branch, point the QA Executor to QAM, upload its Q1 ZIP, relay the QA Lead's approval, release Q2, and upload its result ZIP. The Director should not assemble QA documents, compose a new test campaign prompt, or perform repetitive browser matrices.

### Mandatory rule — two shots, each executed in one shot

> **Director ruling, 2026-12-25. Mandatory for every ABM and APBM execution unit, and the operating rule of every QAM. This is the authoritative statement; other documents and the templates point here. Sections 8 to 11 and 14 hold the detail.**

Every ABM and APBM execution unit contains a complete module-specific QAM package from authoring. QAM has two planned execution shots.

**Shot 1 — Q1: recon and test planning.** The QA Executor enters QAM and independently: reads the governing doctrine and the acceptance contract; verifies the candidate identity; reviews the Engineering handoff; performs the complete environment preflight; verifies build and runtime readiness; verifies authentication and the required QA identities; verifies authorized test credentials and roles; verifies browser and automation infrastructure; verifies required test data and fixtures; verifies permissions and permitted external effects; identifies contract contradictions; prepares the independent test plan; prepares the mandatory regression plan; identifies all necessary human checkpoints; and produces the complete Q1 report and review package. Q1 is where predictable operational problems are discovered and resolved. No known unresolved authentication, environment, tooling or access problem is carried into Q2. Q1 respects the recon write and permission boundaries of §8. The QA Lead reviews and approves the complete plan, and the required Director release is obtained under the existing authority rules (§9).

**Shot 2 — Q2: one-shot independent QA execution.** Once approved and released, the QA Executor performs the entire approved initial QA campaign continuously: independent build verification; acceptance criteria verification; automated tests; runtime verification; browser verification; positive and negative tests; security and authorization checks; the required regression coverage; the one grouped Director walkthrough (§10); evidence collection; the acceptance criteria evidence matrix; findings classification proposals; the complete execution report; and the indexed QA result package. Q2 is not a sequence of separate assignments. The QA Executor does not stop between test groups to ask for permission to continue. An ordinary failed acceptance criterion is a finding to record, not automatically a reason to end the remaining campaign: every remaining safe, independent check continues. Only the eight stop types of §11 interrupt execution, and no other stop category is invented. Required human judgment, safety boundaries, candidate integrity and evidence requirements are preserved. The first Q2 execution returns a complete QA report, not a succession of partial reports.

**The QA Lead confirms one-shot design.** When approving Q2, the QA Lead confirms, and records in `QAM_APPROVAL.md`, that the plan is designed for one-shot execution.

**Repair and retest are conditional.** After the complete initial Q2 report: the QA Executor submits evidence; the QA Lead adjudicates findings; an authorized repair instruction is issued; the Engineer repairs; the QA Executor retests; the required regression is verified; the QA Lead certifies. These are not additional mandatory stages when the initial campaign passes. The Architect and QA Lead authority boundaries stand, including the approved direct-routing arrangement (`RRM_PLAYBOOK.md` §9). The QA Executor never repairs product code. The Engineer never independently certifies the Engineer's own implementation.

**One continuing QA branch.** The QA branch is the continuing certification line, not disposable testing scaffolding. For normal application module execution: (1) Engineering completes the candidate; (2) the Director establishes the QA branch; (3) the QA Executor performs Q1 and Q2; (4) the Engineer and the QA Executor remain in the same application repository and on the same QA branch throughout repair and retest; (5) Engineering and QA work one after the other against controlled candidate identities; (6) there is no concurrent product mutation during QA testing; (7) all required regression checks pass; (8) the QA Lead certifies the final candidate; (9) required cleanup and closeout are completed; (10) the Director publishes and merges the certified QA branch into `main`. No unnecessary repair branches, disposable QA branches or competing certification lines are created. The commit-last alternative and its content-manifest identity requirements (§9) are preserved.

**Git authority.** In application repositories, AI agents never commit, push, merge or perform any other unauthorized Git mutation; the Director retains those operations. The Doctrine Hub synchronization has its own explicitly authorized exception (`DEPLOYMENT_PLAYBOOK.md` §3); the two environments are never confused, and the exception is never generalized.

## 2. What QAM is

QAM is the module's self-contained QA assignment, operating instructions, readiness checks, planning workspace and evidence record. It is a real folder inside the parent module, not merely a renamed empty QA folder or a reference to another chat.

The folder contains enough information for a fresh authorized agent to identify its role, determine the current phase, locate the governing contract, explain missing prerequisites and do the next permitted work. Module-relative links to the parent's canonical acceptance spec are acceptable; duplicate acceptance contracts are not required. External governing bodies must be available through a versioned local snapshot with provenance or an explicitly approved accessible source. In this Factory a snapshot of a Hub document is identified by its canonical name, its header version and the Hub commit SHA it was copied from; no doctrine release tag exists yet.

The Architect ships a prepared skeleton. The Engineer supplies factual completion inputs. The QA Executor independently drafts and executes tests. The QA Lead owns approval, adjudication and certification. A folder does not transport itself between applications: indexed ZIP export remains the predictable handoff when the QA Lead is in a separate chat.

## 3. Authority and the five seats

| Seat | Responsibility | Boundary |
|---|---|---|
| Director | Approves scope/targets and risk decisions; controls credentials, Git, release and destructive authority | Does not have to perform every repeatable UI check |
| Architect | Defines frozen acceptance contract, module scope and protections; instantiates QAM from this playbook; resolves contract ambiguity; directs closeout | Does not substitute an engineering-green result for independent QA |
| Engineer | Implements approved scope, self-verifies, completes manifest and engineering handoff; repairs only ruled scope | Does not approve the QA plan, fill independent QA results or issue a certificate |
| QA Lead | Owns this playbook and standing risks; amends/approves Q1 plan; adjudicates findings; approves cleanup/retention and certifies | Does not invent missing evidence or silently repair the product |
| QA Executor | Performs Q1, drafts plan, executes approved Q2, records findings, executes approved retests and cleanup, exports packages | Does not self-approve, self-certify, mutate Git or make unauthorized product changes |

Names and models are interchangeable; authority follows the seat. The agent that engineered a candidate must not independently certify its own work. When one runtime changes seats, record the handoff and preserve an independent verification assignment and QA Lead review.

The Architect owns or validates acceptance criteria before implementation. The Engineer may propose clarifications during planning; approval and frozen-contract rules still apply. The Engineer's handoff reports what was built, not what the acceptance criteria ought to become after building it.

**The QA Lead reads the governing text before instructing.** Before writing an approval, release, binding or stop instruction, the QA Lead reads the current text that governs it — this playbook, `QA_PLAYBOOK.md`, `RRM_PLAYBOOK.md` and the module's own governing playbook — not memory or summaries. The QA Lead may not add stop types, entry gates or confirmation ceremonies the playbooks do not define. A QA Lead amendment that narrows or widens a playbook rule names the section it departs from and why.

**Direct QA Lead routing — optional, off unless activated.** The default routing in §11 stands: Lead disposition, then the Architect's ruling and bounded repair instruction. The Director may activate direct routing for one named module by a written ruling recorded in that module's rulings lane; it does not carry to the next module. While it is active, the QA Lead issues the bounded repair instruction to the Engineer after Q2 adjudication (§11), and the Architect stays copied. Its limits: the QA Lead states required behaviour and bounds, never the code. The Engineer lists every changed file. The Executor reads the full diff against that list before retesting. The QA Lead scopes repairs to adjudicated findings and never repairs product code. A question about what the product should do, as opposed to a defect against the written contract, still goes to the Director, who may recall the Architect. The Architect still owns the contract. Disclosed trade-off: the QA Lead scopes a repair and later certifies it; independence rests on the Executor's retest and the diff check.

## 4. How this fits existing doctrine

`QA_PLAYBOOK.md` remains the source for evidence discipline, finding severity, gate verdicts and independence. QA-branch ownership (`RRM_PLAYBOOK.md` §7; §9 and §14 below), bounded repair/retest (§11), errata (§4), evidence retention and cleanup rules (§14) are stated in the Factory DocSet itself; the intake attributes earlier pilot guidance to Doctrine Journal v0.3, which was not supplied for this sync. That historical attribution is unverified; current requirements derive from the recorded Director rulings and approved Hub integration, not the unavailable journal. This QAM playbook specifies packaging and execution around those responsibilities.

The Director's ruling of 2026-10-14 (RUL-01) makes QAM mandatory for every newly authored module. Earlier pilot-only or optional-QAM language is historical; the paired Factory documents must be reconciled with this rule before landing. Preserve the original RRM-004 records and their dates; do not rewrite the pilot as if v1.0 existed then.

Conflicts affecting scope, permissions or grading must be surfaced with the two sources and owner. A folder-level instruction cannot erase higher-priority tool restrictions or repository authority. Documentation synchronization must settle a real conflict rather than tell an agent to ignore it.

Frozen AC text remains unchanged. Record approved corrections in the append-only ruling/erratum lane with original observation, exact corrected interpretation, approving authority, date and affected ACs. Plan amendments alone cannot modify a contract.

Status lines are not kept inside frozen contract files. If they must be, the manifest fingerprints the body without them. Append-only logs (rulings, effects amendments) are fingerprinted as "frozen up to this line", so later appended entries are expected and visible.

## 5. Package structure and ownership

Instantiate the Hub template set `03_BUILD_METHODOLOGY/_templates/QAM/` as `QAM/` inside each module directory. The template's unfilled fields are authoring prompts, not a launch-ready pack. Resolve paths and module-specific choices before declaring it ready.

| Location | Contents and owner |
|---|---|
| Parent module | Canonical scope, acceptance spec, rulings, implementation instructions and Engineer evidence |
| `QAM/CLAUDE.md` and `QAM/AGENTS.md` | Matching QA entry instructions, generated by Architect |
| `QAM/QAM_ENTRY.md` | Module identity, role routing, read order and phase dispatch |
| `QAM/QAM_STATE.md` | Current workflow state, identities, latest receipts and next owner; references authority, never grants it |
| `QAM/QAM_MANIFEST.md` | Engineer's factual completion record and environment needs |
| `QAM/HANDOFFS/ENGINEERING_HANDOFF.md` | Engineer's claims, commands, evidence, limitations and reproduction |
| `QAM/QAM_PREFLIGHT.md` | Executable readiness checks with expected results and owners |
| `QAM/QAM_RISK_REQUIREMENTS.md` | QA Lead standing requirements, Architect risk input, module-specific risks |
| `QAM/QAM_RECON_REPORT.md` | Executor's independent Q1 observations, contradictions and readiness |
| `QAM/QAM_TEST_PLAN.md` | Executor draft, amended and approved by QA Lead |
| `QAM/QAM_APPROVAL.md` | Exact QA Lead decision, approved plan identity and Director release references |
| `QAM/QAM_EXECUTION_REPORT.md` and `AC_EVIDENCE_MATRIX.md` | Executor measurements and per-AC evidence |
| `QAM/REGRESSION/REGRESSION_PLAN.md`, `REGRESSION_MATRIX.md` and `REGRESSION_RESULTS.md` | The regression component: Executor drafts the plan and matrix in Q1, QA Lead approves them with the test plan, Executor records results in Q2 and Q4 |
| `QAM/FINDINGS.md` | Findings, classification proposals, Lead dispositions and conditional repair routing |
| `QAM/QAM_CLEANUP_REPORT.md` and `QAM_CERTIFICATION.md` | Cleanup evidence and separately attributed QA Lead verdict |
| `QAM/GOVERNING/` | Applicable bodies and source/version/hash provenance |
| `QAM/AUTOMATION/` and `QAM/evidence/` | Approved helpers, instrument controls, durable measurements and attempt history |
| `QAM/HANDOFFS/` | Indexed checkpoint ZIPs, external receipts and review entry notes |

Future QA handoffs belong under QAM. Do not leave the real handoff scattered between root documents, temporary directories and chat. Repository-required response/session records may remain at their governed paths; the QAM package must include or clearly index the records required for review. Do not add write access to protected session or recovery files merely to satisfy a template.

## 6. Reliable entry through either runtime

Both `QAM/CLAUDE.md` and `QAM/AGENTS.md` must assign the QA Executor seat and refer to the same canonical `QAM_ENTRY.md`. Keep their routing text identical. At the parent module, both entry conventions must route Engineering to the implementation assignment and QA to QAM.

A user pointing an agent to QAM and asking it to start authorizes Q1 within the declared scope. A folder path by itself never authorizes Q2, product repair, certification, Git mutation or deployment. The agent reads persisted state before acting:

- Ready for recon: introduce the QA role briefly and perform Q1.
- Q1 already complete, awaiting review: return the existing package and decision needed; do not rerun automatically.
- Approved but unreleased: identify the missing Director release.
- Released for Q2: verify the approval/candidate binding and run Q2.
- Stopped or interrupted: report the recorded stop and resume only after its resolution.
- Already completed/certified: show the result and next owner; do not restart testing or cleanup.
- Wrong folder/role: explain the correct module-relative entry and ask only when intent remains ambiguous.

The Architect must validate discovery in each supported runtime. Merely creating a file does not prove the runtime loads it. If a runtime does not auto-discover the entry, the documented fallback is one stable instruction to read `QAM_ENTRY.md`; there must be no long custom kickoff prompt containing missing operating rules.

### Instructions after Q1

After Q1, each instruction to the Engineer or the Executor is a file with a fixed name in a known folder. The sender lists the exact filenames the recipient will read. Every document a contract or prompt names is inside the inputs package, and the package's own index lists it. The Director confirms they are present before pasting. The file is the record. The message that starts the work also carries the full text of the instruction, unless the recipient opens the file itself, in which case one stable line pointing at the file is enough. This does not reopen the rule above: operating rules live in the QAM, never in a kickoff.

Every paste block starts with `PASTE TO: <seat> (<role>, <where>)`, and its text begins with that name. Each block is complete on its own. Explanation comes before the block. One terminal command per block. Plain language outside blocks; dense technical style only inside agent prompts. When a block replaces an earlier one, say so.

**State where each fact was read.** Any instruction, plan or verdict that asserts a fact about a file, commit, setting, script, port or repository rule names where it was read: the file and line, the command, or the report. If it was not read, it is written as an assumption and the first step of the instruction is to check it. No seat states a conclusion before the check that would establish it has run. A prompt carries the date and the candidate it was written against. Before reuse, the sender checks every identity and precondition in it against the current state, or reissues it.

## 7. Architect authoring and Engineer completion

### Before engineering

The Architect includes QAM with the module ZIP. It resolves the actual repo/module identity, acceptance references, baseline, protected paths, intended QA branch, target environment, test data, role requirements, toolchain and permitted effects. It specifies evidence outputs, blocking rules, browser coverage inputs, completion duties and handoff destinations.

QA Lead standing requirements are reusable. The QA Lead need not review every engineering packet before work begins. The independent, candidate-specific plan approval happens after Q1. Specialist risks can be supplied earlier when requested.

### As Engineering finishes

Completing the factual QAM handoff is part of the original engineering assignment, not another trip to the Architect for a handoff-writing prompt. The Engineer records:

- baseline and implementation identity; all changed paths and authorized exceptions;
- claimed behavior, self-verification commands/results and evidence links;
- install/build/serve/reproduction commands and working directory;
- environments, prerequisites, migrations, fixtures, roles and credentials needed, without secret values;
- known limitations, unresolved issues, preserved paths and relevant rollback dependencies;
- the meaning of each engineering evidence item, clearly labeled as a claim for independent QA;
- for every new or changed user journey, one full walk on a production build that asserts the final rendered page and the stored state (`ENGINEER_PLAYBOOK.md`);
- the exit codes, with the command text, of the exact build command the deployment uses and of the strictest builder available (`ENGINEER_PLAYBOOK.md`);
- what event delivery was and was not tested: automatically delivered, or hand-delivered (§8).

The Engineer does not fill Q1 findings, Q2 results, the QA Lead decision, or a passed certification template.

The final commit SHA does not exist until the Director commits. Before that, use an explicit pending identity, not an invented SHA. After commit, the Q1 entry resolves the candidate from the Director's receipt/read-only Git evidence, checks it against the handoff and records the full SHA. If the manifest needs a factual amendment, the authorized owner records it; the Executor records independent identity in recon. No repeated documentation commit is required just to embed its own SHA in its own bytes.

## 8. Shot 1 — Q1 recon and test plan

Q1 is read-only toward product and live business data, with writes only to the declared QA lane and approved transient setup. It may install/build/serve or perform bounded login/logout probes when the preflight explicitly authorizes them. Q1 is not the full QA campaign.

Execute the complete permitted readiness assessment in one run. Aggregate independent blockers instead of returning after each missing document when safe work remains possible. Stop immediately before a forbidden or unsafe action; do not continue through a compromised instrument or wrong target.

Check:

1. Repository, branch, full baseline/candidate/HEAD, tracked and untracked state, candidate ancestry and complete changed-path inventory.
2. Contract, errata, scope, protected paths, pre-ruled exceptions, governing versions and Engineer handoff completeness.
3. Runtime/tool versions, dependency setup, external build prerequisites, free ports, resources and evidence-lane permissions.
4. Actual resolved target, configuration precedence, service readiness, role/account availability and suitable test data. A target label alone is insufficient.
5. Browser driver and basic interactions, privacy instrumentation and permitted auth probes where relevant.
6. Ability to produce a safe review package and recover after interruption.

Record unresolved details as GAP/QUESTION/BLOCKED, with owner and exact resolution. Distinguish “endpoint reachable” from “service ready for the required operation.” An HTTP response of any status proves connectivity only. Main-dev, scratch and replica are module-specific approvals; never choose one by habit.

Readiness gaps found in Q1 are closed in Q1, not turned into Lead gates. The private credential file, fixture manifest, served-build proof and, where the module has one, the event-listener check are readiness items. The Executor closes what it can during Q1. The Director gets one batched list for what only he can do. The approved plan then starts Q2 without a further Lead confirmation step, and preflight (§10) covers drift between approval and execution. Where a run needs a session, readiness includes one real sign-in, through the application's own flow, at the exact addresses the run will use. Ports are taken from the application's own address rules, never chosen for convenience.

Q1 recon reads each repository's branch rules and records the route to `main`: fast-forward, or pull request with which merge method, and who must approve. The certificate's conditions quote that route. Where the route creates a new commit, the proof is equal tree fingerprints with the certified commit.

**The QA Executor owns the isolated QA runtime.** The Q1 plan states it in plain words: the Executor owns the whole QA runtime — its own production builds on its own ports and, where the module needs one, its own event listener — all against the QA target approved for the module. The Director's own running applications stay up and untouched. Where two listeners would share one provider sandbox, the Director's listener stays off during live testing, because two listeners on one sandbox copy test events onto his development application. One sentence of why goes with it: QA certifies the code, not a database. Runtime commands come from the Executor, who has the real tool in front of it.

The Q1 plan names the cast by role and requires real, readable addresses wherever mail is part of what is tested. The role-to-alias table is shown to the Director on his own screen at setup and never enters a package. The Executor generates its own passwords and keeps them private.

Then independently draft the plan from the contract, risk requirements, source, recon and Engineer claims. Every AC gets a test or a separately authorized applicability ruling. Specify expected results, independently derived references, negative controls, evidence, regression scope, ordering and dependencies. Identify what cannot yet be tested.

The plan also settles these points, each learned in the field:

- **Dependency groups.** A QA plan groups checks by external dependency. A group that cannot run before certification is carried forward only by a written Director ruling that names the journeys and the gate. The certificate states what it does not cover.
- **Where provider journeys run.** The acceptance contract names, for every journey that needs a provider event, the environment where it will run and what must exist there. If that environment does not exist when QA starts, the journey is assigned to the gate where it does.
- **Delivery lane.** The plan runs each provider-driven journey on automatically delivered events at least once. Hand-delivered signed events are for forged and negative cases only. Every result states which lane produced it. The provider's native retry on a permanent address is assigned to deployed verification by name.
- **Real time as well as simulated time.** Where a plan tests a timer, deadline or grace period with a simulated clock, it includes at least one case with no simulated clock, so a test-clock effect can be told from a real defect on the first pass. The acceptance contract names which clock is authoritative for each deadline.
- **Independent expected values.** Any test that asserts an amount records an independently derived expected value before execution, with its inputs. Where a calculation is central to the module, the fuller method in `PROTOTYPING_PLAYBOOK.md` — a reference implementation, a hidden set and planted defects — is available to module QA.
- **Director touches.** The plan states how many Director touches are expected and when. A step that needs the Director during a run is either announced to him by the QA Lead before the run, with roughly when, or it is not planned.

### The effects envelope

The effects envelope is the approved set of limits on what QA may create or spend. The plan estimates each limit from the count of live scenarios, doubles it, and reserves cleanup separately. Before the Director leaves, the Executor dry-runs the whole remaining plan against every limit and reports.

Effects that can be spent only once — for example new identities, sandbox purchases, real emails — are spent on the final repaired candidate, after the lower-layer proofs for that candidate pass. Ceilings are cumulative across runs and visible in every package's effect ledger. Extending a ceiling takes a Director ruling naming the exact allowance and when it may be used. The Engineer never consumes QA's allowance.

Effect accounting is instrumented from the first live run: QA records every outbound email, including generic sign-in link requests; request-level provider mutations; and, where a listener is used, its HTTP answers, by running it with a persistent log. A ceiling that cannot be counted cannot be certified as respected. The Executor marks every provider object at creation with the run identifier, so cleanup can find it (§14).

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

Return one Q1 ZIP under `QAM/HANDOFFS/`, including the recon response, draft plan, identity evidence, contradictions, governing references and relevant supporting records. Stop for QA Lead review. A successful login during recon does not automatically satisfy the later acceptance walk.

## 9. Approval between the shots

The QA Lead reviews the actual Q1 package, not just the Executor's summary. The Lead may approve, approve exact amendments, or hold with specific blockers. This is the module-specific steering point: risk order, negative tests, references, browser matrix and regression coverage become final here.

Record approval in `QAM_APPROVAL.md` with full product candidate, plan SHA-256, contract/ruling identity, environment identity, limitations, exact amendments, approval source/date and required release conditions. Use a separate approval file to avoid a self-referential plan hash.

**Q1b is amendment bookkeeping within this approval checkpoint, not a mandatory third QA shot.** If no amendments are needed, record that and proceed to release. If the Lead supplies exact edits, the Executor applies only those edits and binds the finalized plan; a delegated exact-edit approval must identify the authorized changes and preserve the diff. Material new tests, interpretation changes or unresolved contradictions return to the Lead. Contract errata follow their separate Architect/Director authority.

Each issuer uses its own prefix for an amendment or finding series: contract amendments `SA-n`; QA Lead plan amendments `QL-n`; Director rulings `DR-n`; findings `F-<shot>-nnn`. A bare "A1" is never reused across issuers. Every budget amendment lists every limit in the envelope with used, remaining and needed, including the campaign time window. The retest budget is requested at adjudication, not at release.

The Director commits the required records and releases Q2 using the established Git policy. A documentation-only successor must be proved from the complete diff, not assumed from its commit message. New product/config/test changes invalidate the earlier candidate binding and require Lead review of the changed scope. Do not confuse tested product SHA, QA execution HEAD and evidence/closeout commit.

**Certify by content when the Director commits last.** Where the Director rules that he commits at the end, the work under test is identified by its content. The method has three parts: a content manifest that fingerprints every file; building and serving only from copies that match the manifest; and, after the commit, a read-only check that the commit holds exactly those files, with nothing missing, extra or changed. Evidence then carries forward with nothing rerun. Certification still waits for the commit and the check. Under such a ruling, until the commit exists, "bound candidate", "bound commit" and "bound commits" in this playbook and its templates mean the content manifest, and a check against them is a check that the files match the manifest.

## 10. Shot 2 — Q2 continuous QA

At entry, verify the approved plan, current full HEAD, product identity, target and release. Recheck readiness items that could have changed. Reuse still-valid Q1 instrument evidence with provenance; repeat setup when reproducibility, changed inputs or the plan requires it. The RRM-004 fresh-install-per-phase rule was module-specific, not an automatic requirement to reinstall everything for every future module.

**Preflight first.** The first action of every QA run, within about two minutes, is a basics check, as far as each item applies to the module:

1. Every repository HEAD equals the bound candidate.
2. Each served application is a build of the bound commit. Compare build ID or source-map bytes; a process start time is not proof.
3. The event listener is running, and its secret equals the application's by in-memory comparison.
4. The private credential file is present, with restricted permissions and the expected keys.
5. Database ledgers match the manifest.
6. Browser engines are present.
7. There is enough free disk.
8. One real sign-in completes on each application at the exact addresses the run will use.

If an item the Director owns fails, the Executor stops at once and sends one short message: what is missing, the exact fix, and "reply done". It is never buried in a package after other work.

Execute the approved plan in risk/dependency order: independent assertions, required board/regression, browser/API/data checks, negative paths and bounded exploratory checks. Fresh-build evidence must come from a QA-controlled build when the claim depends on compilation. Commands must state their working directory; existence checks prevent empty diffs or greps over nonexistent paths from passing vacuously.

Engineering may run in development mode. QA always runs production builds made from the exact bound commits. Any new pin requires a rebuild and restart, because a running server serves its old build until restarted. The rebuild step in Director instructions shows the build finishing before the start command. QA's own build check runs the exact build command the deployment uses and the strictest builder available, and reports both exit codes with the command text. One exception: when a defect blocks the required runtime mode, the QA Lead may ask the Director for a labelled degraded pass so the run can finish. Results from it never support a certificate by themselves. The plan names the re-proof that follows the repair.

Maintain one coherent run. Repair disposable QA helpers within the authorized lane, preserving the failed attempt and verifying the corrected instrument. Never weaken assertions, add hidden retries, skip tests, or change product code to obtain green. An isolated product FAIL is recorded and unaffected checks continue unless a stop type in §11 applies.

Return the matrix, execution report, findings, evidence inventory, helper corrections, remaining untested areas and safe indexed ZIP automatically. Capture start/end times, full identities and the final changed-file inventory. No self-certification.

Q2 executes the approved regression coverage against the bound candidate and target, preserving failures and separate human evidence, and records the outcome in `REGRESSION/REGRESSION_RESULTS.md`: the verified candidate identity, the execution environment, the results with pass, fail, blocked and skipped counts, manual verification outcomes, pre-existing failures with supporting proof, newly introduced regressions, and the evidence locations.

Human judgment remains available. Automate repetitive role/tab/filter/viewport/theme coverage where feasible. Declare required human checks beforehand and group independent ones near the end. If authentication, MFA or a required decision is a prerequisite, request it when needed; never fake an unattended run. Count those touches accurately.

**A human walkthrough is part of every QAM.** Every new QAM shall include a QA Lead-approved, risk-based human walkthrough within Q2 before product certification. The QA Lead shall bound the Director's effort, select checks requiring human judgment, and define actions, expected results, fixtures, permitted effects and sanitized evidence. Independent automated findings and human findings shall enter one adjudicated register and consolidated repair/retest cycle. Required human checks left incomplete shall remain BLOCKED or PENDING and shall not be represented as passed. The QA Lead retains certification authority. Gate D remains separately scoped verification of actual deployed revisions and external configuration. Automated fixture authentication shall not be represented as proof of the normal login, email or handoff paths. No shot is added. The walkthrough runs on QA-prepared instructions with expected results. Its record holds the Director's actual observations, the classification of each finding, its repair and retest routing, and the Director's recorded disposition. It is completed before final certification and closure. Technical verification alone does not constitute business validation.

**A Director session is a prepared, guided task.** Human checks happen in one grouped session. The instruction sheet is a deliverable of the Q1 plan. It says which mailbox to open, the "To" alias for each role, the send time in the Director's time zone, the subject line, what a correct message contains, the path to a gallery of real screens, and one command for a question-and-answer helper. It contains no links and no passwords.

The Executor sends fresh sign-in links immediately before the session. Links are copied, never clicked, where a link works once. The QA Lead walks the Director through it one part at a time, naming the real inbox and the expected screen, confirms each screenshot against the expected values, and compiles his answers into one message for the Executor. The Director never edits a data file. Questions are yes or no with an optional note. "No" is a valid answer and becomes a finding. After each step the Executor runs a read-only verification and answers MATCH or MISMATCH. The Executor does not drive a browser for the Director. Role labels are always translated into the real inbox. Gallery screenshots are taken without keyboard focus.

Where the walkthrough and automated QA would share data, the walkthrough gets its own stack and a build sheet. The sheet states the commits, the build mode, the addresses, how each prepared state was made, and what could not be done.

## 11. Stops, findings and repairs

Use `STOP-*` identifiers for stops so they cannot be confused with phase names Q1/Q2/Q4/Q5. Each stop records phase, time, identity, affected checks, evidence, owner, required resolution and safe resume point.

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

Do not use a stop as a reason to hide completed evidence. Supply a safe partial package when possible; withhold unsafe exports. Resume from preserved state after resolution rather than silently repeating the campaign.

A product failure, of any severity, is a finding: record it, mark dependent checks BLOCKED with the finding ID, and continue all unaffected work. Only the eight stop types above stop work, and only the affected items unless isolation is impossible. A decision the Executor would otherwise ask the Lead for mid-run is taken conservatively inside the approved plan and logged as a Lead-review item for ratification. Example: an authority boundary — a fixture script that would touch real identities — blocks that item, not the run.

Explicit Director stop instructions and existing authority, safety, privacy, evidence and effects limits remain binding. If an unclassified situation creates uncertainty about authorized execution, stop the affected activity and escalate rather than assuming permission.

A stop record names one stop type and the one thing needed to resume. The QA Lead's reply resolves that and nothing else. Findings in a partial package are acknowledged as received, not classified.

A declined check is recorded as BLOCKED with the Executor's reason. The QA Lead may clarify once. After a second refusal the QA Lead plans other evidence or carries the question as an open risk, and does not reword the request to get it through.

Executor result labels are observations, not release decisions. Normalize PASS, FAIL, BLOCKED, NOT RUN and ADJUDICATE against the local governing vocabulary; where the governing documents use UNTESTED or PASS-PENDING-ADJUDICATION, preserve an explicit mapping. An unresolved discrepancy cannot become PASS through relabeling.

The QA Lead classifies acceptance failure, regression, environment/setup issue, instrument issue, contract gap, proven pre-existing defect, follow-up finding, enhancement or observation. Severity follows impact. Inherited conditions require evidence; neither charge them to a new module nor waive a release-blocking issue without the governing disposition.

**When Q2 is complete.** A returned package is not a finished Q2. Q2 is complete only when no check is blocked or unrun for a reason that could be resolved without changing the product. Before any message that names the Engineer or a repair, the QA Lead answers in writing:

1. Is any check blocked or unrun for a reason that is not a product defect? Then resolve the stop and resume.
2. Is a planned human walkthrough still pending inside Q2? Then Q2 is open.
3. Would the repair unblock testing? That is still not a reason; find a way to keep testing first.

If it is not Q2 complete, the only instructions allowed are: keep testing; record the finding; mark a dependent test "blocked by" that finding; resolve a genuine stop. Dispositions are written once, for all findings together, after the complete package. No Engineer prompt exists before that, not as a draft and not "in parallel". One exception path exists: the Director may authorize an early, bounded repair in writing.

For a genuine product defect: Lead disposition → Architect ruling/bounded repair instruction → Engineer repairs approved paths on the QA line → Director commits → Executor re-pins and performs Q4. Retest covers the repair diff, affected ACs and the full required regression suite. Carry forward only evidence whose applicability is demonstrated and whose original SHA/attempt remains visible. Live validation that the governing policy reserves for the final repaired candidate runs on that candidate. Preserve all prior attempts.

Where direct routing is active (§3), the QA Lead issues the bounded repair instruction in place of the Architect's. Either way, the instruction carries what `RRM_PLAYBOOK.md` §9 requires: allowed and forbidden areas, the sweep for the same defect, the stop-and-ask rule at the edge, and the required return. The Engineer proves a repair without writing to QA's environment. The Engineer delivers a migration ready to apply. The Executor applies it forward at retest entry and proves retained fixtures unchanged.

**Standing authority of the QA Executor.** Within an existing authorized QA campaign, the QA Executor may autonomously: retest accepted defects following repairs; run required regression suites; execute approved automated and manual checks; run approved browser tests, including Playwright where applicable; restart the isolated QA runtime; use approved QA credentials; and collect and organize QA evidence. Repeated Director authorization is unnecessary for these previously approved activities within their original scope and operating limits. No repeated Director release is required for previously authorized retest activities; `RELEASED FOR Q4` is a QA Lead dispatch and readiness state. Changed scope, new effects, new authority or explicit stop conditions require appropriate renewed authorization. Standing authority does not permit: application implementation changes; unauthorized application repository Git mutations; expansion of the approved test scope; production access; new external side effects; unapproved financial transactions; changes to Director or Engineer runtimes; bypassing credential or data restrictions; overriding explicit stop conditions; or self-certification or QA Lead adjudication. Standing authority expires with the campaign or earlier explicit revocation.

A retest reruns the required regression and appends its repairs and retest outcomes to `REGRESSION/REGRESSION_RESULTS.md`. Accepted defects shall receive an appropriate regression check or a documented reason for manual coverage; the durable test belongs to the application, and the matrix gains the row that names it.

RRM-004 demonstrated no product repair round. This repair protocol carries forward the supplied governing doctrine; it is not a capability proved by that pilot. Later modules did exercise it: repair and retest rounds ran under this protocol in November and December 2026, and the additions to this section come from those runs.

## 12. Browser work and credentials

The approved plan must define role × route/workflow × data/filter state × viewport × theme coverage and explain reductions. Do not hardcode Cyber Pharma's ADMIN/MEMBER or 375px into every app; use the actual contract. Check rendered behavior, effective theme, keyboard/focus, errors, loading/stale/rejection states and relevant access denials. Screenshots supplement assertions; neither screenshots alone nor green jsdom tests prove all browser behavior.

Reuse one in-memory authenticated context per role where safe. Separate roles and tenants. Record actual sign-in counts. Reusable regression tests are preferred when applicable; temporary module helpers are valid evidence tools. Promotion into maintained product tests is a separate authorized engineering change.

Credential automation is permitted only when the target, identities, runtime and tool policy allow it. The Director creates the declared ignored QA credential file, normally `.env.qa.local`, with module-specific keys. Do not reuse public `NEXT_PUBLIC_*` variables for QA passwords. Prove the file is ignored AND untracked, validate its schema without emitting values, and have only the authorized local helper read values into process memory. Keep credentials out of the app build/server environment, commands, logs, exceptions, screenshots, traces, JSON and ZIPs. A service-role/admin API key is not a substitute for proving a user's login and authorization.

If browser tooling requires human credential entry, use that supported flow and record the checkpoint. No automation plan overrides tool restrictions, MFA or access controls. Login/logout can create session/audit activity even when the business test is read-only. Backend, commerce and agent tests can mutate state or trigger costs; specify permitted effects and test targets before execution.

Privacy scanners must be validated with synthetic leak fixtures and clean controls. Scan selected export contents and expanded archive members; report safe counts/locations without echoing secrets. Raw authenticated traces can contain sensitive state even after login. Retain only approved sanitized evidence. Avoid persistent browser storage; if unavoidable, declare its temporary path and cleanup before use.

QA sets a restrictive file mask before any browser or trace tool runs, keeps all diagnostics inside one private directory, and scans for private values before every export. QA credentials are always disposable and never shared with any other environment. They are dedicated QA credentials only; production credentials are never used as QA fixtures.

A tool that reads a real settings file — for example a migration tool that takes its connection settings from the local environment file — is run by the Director, or under a written, one-time exception. QA builds use their own settings files, with names only ever reported, never values.

## 13. Automatic review packages

Every Q1 return, Q2 return, material stop and repair/retest return must produce a predictable package, subject to privacy. The Director should never ask “which files?” or search temporary folders.

Canonical destination: `QAM/HANDOFFS/<MODULE>_<PHASE>_REVIEW_<ATTEMPT>.zip`. Return its absolute upload path, count, SHA-256 and exact decision requested. A byte-identical convenience copy in the Director's Downloads folder is allowed when requested; the module copy remains canonical. Never nest previous ZIPs by default.

Each package includes `REVIEW_START_HERE.md`, current identities/state, phase reports, plan and approval as applicable, frozen contract/rulings, necessary governing sources, findings and supporting evidence. Include the actual recon response files, not only a plan or manifest. Include exact certification/approval text when someone is instructed to transcribe it. No reconstructing a missing letter from another seat's summary.

Each QA Lead decision — an approval, an adjudication, a ruling, a binding, a certificate — is a file with a fingerprint. The Executor imports it into the module's QA handoff folder by fingerprint at the moment it is issued, and the record cites the file, not the chat. The repository record is then complete without the Lead having file access, and without a catch-up step at closeout.

Use an explicit inclusion list. `FILE_INDEX.json` records archive path, source path, purpose, byte size and SHA-256 for every member except itself. Verify exact index membership, hashes, safe paths, duplicates, archive integrity and privacy coverage. The external receipt hashes the completed ZIP to avoid circular hashing. Exclude env/credential files, auth state, browser profiles, dependencies, builds, Git internals, disposable mirrors and unreviewed raw sensitive logs. Missing items are listed honestly. Packaging does not require rerunning passed tests.

## 14. Cleanup, certification and closeout

Two-shot QA preserves the distinction between product evidence, cleanup readiness and release. Routine safe hygiene—closing owned browsers, stopping owned QA servers, removing declared transient auth state—belongs in the phase's preauthorized exit steps. The final Q5 retention/cleanup decision remains governed by the QA Lead and the applicable cleanup policy: this section, `QA_PLAYBOOK.md` §14 (The Final Environment Reset Rule) and `RRM_PLAYBOOK.md` §10. It is a closure operation, not another full planning/testing campaign. This kit does not silently replace a required post-Gate-Q cleanup checkpoint.

At the approved cleanup point: scan values while the credential source exists; resolve/quarantine actual leaks without publishing them; delete the QA credential file and owned auth state under the declared authority; verify removal; pattern-scan retained outputs and the final export. Do not preserve credential values or hashes as evidence. After deletion, do not claim a new value scan happened; record the actual sequence and earlier source hashes. Active editor recovery files and unrelated processes are not automatically deleted. Director password rotation is separate and must be recorded as Director-reported unless independently evidenced.

The Lead defines the smallest durable evidence package sufficient for certification, reproduction and audit. Retain failed attempts and useful helpers when justified; remove disposable generated debris. Record precise paths and exclusions. Check current state before cleanup: already absent is verified absent, not newly deleted. Protected recovery/session files require their own authority.

Cleanup runs after the verdict and before closeout, in this order:

1. Scan every retained file and ZIP for credential values, while the source still exists.
2. Delete the QA credential file.
3. Close owned browsers and processes.
4. Remove disposable debris; keep evidence, helpers and receipts.
5. Move review ZIPs to a private archive outside the repository, keeping receipts in the repository; from then on the receipt is the record.
6. List every retained fixture and provider object by ID.
7. Prove the cleanup changed only QA paths.

Verify successful archival before removing the repository copy. The private archive is Director-controlled storage outside the repository; its location is project-specific. Each receipt carries identifiers, checksums, the archive date and a retrieval reference. The Executor prepares the records commit kit for the Director (`ENGINEER_PLAYBOOK.md` §17). The cleanup report lists residue by object type with the reason. Every provider object QA created carries the run identifier from creation (§8), including secondary objects such as payment methods and simulated clocks. Ownership is never inferred from a general tag.

When a live journey leaves a real broken state, QA does not clean it up or repair it by hand. It is retained by ID. After the repair, the product's own operator recovery path is exercised on it, with read-only provenance checks first and an idempotent rerun after.

The QA Lead issues the governing verdict: PASS, PASS WITH FOLLOW-UP FINDINGS, PASS WITH KNOWN RISK, FAIL or BLOCKED, with scope, candidate and limitations. No accepted requirement may silently become optional; meaningful risk acceptance follows Director authority. Product Gate Q, pilot-process evaluation, cleanup acceptance and Gate D remain separate claims.

The certificate separates three things: known risks that need the Director's acceptance, numbered; standing limitations that are not risks of this build; and backlog. Acceptance is recorded in the Director's own words with anything he excludes. The certificate states what it does not cover. Every number in a verdict's narrative is a number in one of its tables.

Required regression must be completed before Gate Q. New unresolved regressions affecting required behavior block certification. The certificate states the final regression disposition from `REGRESSION/REGRESSION_RESULTS.md`.

Release to Architect closeout requires the accepted product verdict, required cleanup, durable records committed and the governed clean-tree condition. The Architect then directs bounded Engineer closeout; the Director commits, merges and pushes. Verify documentation-only successors before extending the recorded identity. Gate Q does not certify a deployed revision; Gate D is separately scoped and authorized when required.

A certificate covers its exact candidate only. Do not represent an uncertified successor as the original QA-certified candidate. There is one narrow exception, for genuinely cosmetic, non-functional changes after QA certification — for example typographical corrections, purely presentational adjustments and non-functional documentation corrections. It requires all of these: the exact change is identified and recorded; an impact assessment confirms non-functional scope; appropriate targeted verification is completed; accessibility, usability and layout implications are considered where applicable; explicit written Director acceptance; the original certified candidate remains identifiable; and the subsequent candidate and the permitted difference are recorded accurately. The Engineer supplies the exact diff, the impact assessment and initial verification. The QA Lead reviews the classification and determines proportionate independent verification. The QA Executor performs targeted checks where applicable. The Director provides final written acceptance. Functional changes require appropriate QA retesting and an updated certification disposition. This includes changes affecting business logic, authentication and authorization, payments, data handling, database behavior, infrastructure, security, functional UI behavior, and configuration affecting runtime behavior. There is no broad Director waiver permitting arbitrary functional changes to bypass QA. A small cosmetic correction must not automatically trigger an entire new QA campaign: apply proportional verification.

Where deployment comes before closeout, two procedures are permitted. The existing procedure commits the durable records first and proves the documentation-only successor from the complete diff (`DEPLOYMENT_PLAYBOOK.md` §5). The alternative procedure deploys the exact certified commits before the permitted post-deployment records are completed. It is flexibility in record-completion timing, not permission to bypass QA, release controls, security requirements or Director authority. Its conditions are mandatory: the exact QA-certified deployment candidate; the required pre-deployment approvals; the Director's deployment authorization; the required pre-deployment checks; deployment identity and target established before deployment; traceability preserved throughout; outstanding deployment records completed immediately after deployment; and no release declared fully closed until its required records are complete. Under the alternative the records are committed once, behind a path guard that refuses any path outside the records folders, with a diff proving that no product file differs from the certified commit. The cosmetic exception above does not independently authorize deployment of an uncertified product under this procedure. The certificate's conditions say which procedure is used.

## 15. State and restart discipline

Maintain `QAM_STATE.md` as a small index into authoritative records: phase, attempt, candidate, execution HEAD, contract/plan/approval identity, latest package/receipt, stop, next owner and next permitted action. Do not duplicate entire reports. Immutable exports retain their historical statements; later state entries supersede stale “pending” summaries with dated provenance.

Before any resumed instruction, compare its prerequisites to disk and current identity. If a cleanup or test already completed, report that rather than running it twice. A stale instruction requiring obsolete bytes must be reconciled by its owner. Docs-only identity changes need a scope check; product changes need a new candidate and retest decision. This rule prevents both unsafe resumption and unnecessary restarts.

## 16. Adapting the QAM to module type

| Module | Architect must supply; QA plan must address |
|---|---|
| RRM | Finding/disposition-to-AC mapping, exact rework boundary, removed behavior and preserved paths |
| FFM | Canonical design/data contracts, frontend states, responsive/keyboard/access behavior; real auth/integrations where present |
| TRM | Not yet defined in the Factory DocSet; when defined, it instantiates QAM like every other module type. Do not guess its expansion or assume a test profile from its acronym |
| FIX/FEAT | Original failure/feature contract, changed behavior and nearest regressions |
| ABM, APBM | The frozen acceptance contract and protected boundaries of `ABM_PLAYBOOK.md` and `APBM_PLAYBOOK.md`. For backend integration work: actual service/schema/API contracts, environment parity, auth/RLS/tenant negatives, data fixtures, allowed writes, rollback and regression. For an APBM phase: the phase boundary, the seams to earlier phases and their regression |

Every independently authored module gets QAM. A module that contains child modules also has its own QAM for aggregate scope. Parent plans may reference child certificates with candidate provenance; they cannot treat child PASS as proof that integration works. Avoid repeating unchanged child coverage without reason, while preserving required parent regression. Large phases may have bounded internal stages under one approved Q2 plan; duration and genuine stops are not hidden to preserve a slogan.

## 17. Metrics and evidence limits

Measure preparation, Q1, review/wait, Q2 execution, packaging, repair and cleanup separately. Record Director touches by purpose; record helper corrections, product repairs, stops, retries, skipped checks and remaining gaps. Zero interventions is a target, not a reason to suppress an access problem.

The findings register records, for each product finding, the layer that found it: unit, local database, live provider events, browser on a named engine, or human observation. The module's metrics report the count per layer, with Director touches, stops by type and repair rounds.

RRM-004 provides evidence that Q2 ran continuously with zero Director interventions and automated role sign-ins. Its 10m08s measurement body and 17m21s reported release elapsed exclude earlier preparation and Q1 resolution. Its overall pilot was PARTIAL SUCCESS because Q1 raised a contract stop. Preserve all three facts.

This v1.0 generalizes the operating process under the Director's mandate. RRM-004 alone does not validate every TRM, ABM/APBM, runtime, destructive workflow, deployment or repair scenario. New module-specific checks are required; the five-seat process remains in force.

## 18. Definition of a conforming module pack

A module pack is ready when QAM is present from authoring; both runtime entry files route correctly; the authoritative contract and all required sources resolve; Engineer completion duties are explicit; target/effects/credentials and write lanes are declared; Q1 produces recon plus a draft plan and ZIP; QA Lead approval is mandatory before Q2; Q2 runs the approved plan and exports results; repair is conditional; cleanup and closeout have owners; no execution or certification result is prefilled; and the Director never has to assemble an ad hoc QA package. A conforming pack also carries the regression component (`QAM/REGRESSION/`, §8) and a planned human walkthrough within Q2 (§10).

Older lifecycle diagrams, folder trees, role tables, prompts and handoff templates must be reconciled with this rule and verified before the sync reports completion. A later contradiction is recorded and routed for an attributable authority ruling before affected doctrine is changed; DocSet Sync propagates the approved resolution.

## Version History

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-10-18 | New doc entering Hub: the Director-approved QAM playbook v1.0 (ruling RUL-01, 2026-10-14; source SHA-256 `97e111e2…5c897`) proposed with integration substitutions S1 (Hub header, provenance, Pairs-with), S2 (retroactivity: newly authored modules), S3 (canonical `QA_PLAYBOOK.md` name; journal citations replaced by Hub rules), S4 (template set home `03_BUILD_METHODOLOGY/_templates/QAM/`), S5 (cleanup policy citations), S6 (TRM placeholder; ABM/APBM one line; parent-module sentence generalized), S7 (synchronization statement), S8 (snapshot identity, DEC-17). Template set installation is proposed; verify the installed translations separately before recording completion. [IN-2026-10-15-23 … IN-2026-10-15-36 (QAM-01…14); WF-05; WF-07; RRM-05; RUL-01…RUL-07; AD-01]; current correction pass: MC-01…14; RUL-01, RUL-04, RUL-06 |
| 1.1 | 2026-12-24 | Field lessons from the first module runs on a production project (November–December 2026) and Director rulings of 2026-12-24, landed by DocSet Sync `SYNC_2026-12-24_cyber-pharma-field-learnings`. Additions, no renumbering; one live clause replaced (§10: an isolated FAIL yields only to a §11 stop type). §3 QA Lead reads governing text before instructing; optional direct QA Lead routing for one named module. §4 frozen files and append-only logs fingerprinted separately. §5 and §8 the mandatory regression component (`QAM/REGRESSION/`). §6 instructions after Q1 travel as files; facts name where they were read. §7 handback records a production-build journey walk, build proof and event-delivery coverage. §8 readiness closed in Q1; QA Executor owns the isolated QA runtime; real cast; route to `main`; the effects envelope; plan design rules. §9 issuer-unique series names; budget amendments; certify by content. §10 basics-first preflight; production builds and the labelled degraded pass; mandatory human Director walkthrough within Q2; the prepared Director session; Q2 executes the regression plan. §11 a failure is a finding; when Q2 is complete; stop answers; standing authority of the QA Executor; declined checks; migration and regression at retest. §12 private debug artifacts; dedicated QA credentials; tools that read real settings files. §13 QA Lead decision files enter the repository when issued. §14 preserved failed artifacts; cleanup sequence; run markers; certificate parts; regression before Gate Q; the narrow post-certification cosmetic exception; two permitted record-completion procedures around deployment. §17 the layer that found each defect. §18 a conforming pack carries the regression component and the walkthrough. Header: template set v0.4. [IN-2026-12-24-007 … -011, -014, -015, -017, -018, -020 … -025, -041 … -070, -074 … -076, -078 … -081, -083, -087, -091, -093, -101, -110, -111] |
| 1.1 | 2026-12-25 | Amended before merge, same version (one bump per run), under AMENDED-v3 and the Director rulings of 2026-12-25: §1: new subsection "Mandatory rule — two shots, each executed in one shot" (what Q1 settles, Q2 in one shot, the QA Lead's one-shot confirmation, conditional repair and retest, the one continuing QA branch, Git authority); ABM and APBM named as mainstream module types in §1 and §16, where the BIM row is folded into the ABM/APBM row; Pairs-with updated. BIM is retired. |
