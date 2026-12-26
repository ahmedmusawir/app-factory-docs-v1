# JARVIS RECIPE — FACTORY DOCSET SYNCHRONIZATION

| Field | Value |
|---|---|
| Version | 1.0 |
| Date | 2026-12-25 (Asia/Dhaka) |
| Owner | Director / Chief Architect |
| Applies to | App Factory Doctrine Hub; SMALL and LARGE synchronization routes as defined by the governing skill |
| Proven reference | `SYNC_2026-12-24_cyber-pharma-field-learnings`, LARGE, GitHub PR #14 |
| Classification | Operator recipe — procedural companion, not new canonical doctrine |

## 0. Read this first

**Recon is where we resolve problems. Approval is where we authorize the exact work. Execution is where we finish it.**

This recipe is for Tony and the next set of agent seats. It turns the December 2026 doc-sync campaign into a repeatable operation, not another set of policy documents to maintain.

- Read the current repository's entry instructions, `_SKILLS/factory-docs-update/` and applicable Factory doctrine before starting. The skill determines route, gates, file conventions, protected paths and Git authority. The current canonical documents determine engineering and QA rules.
- This recipe explains how to operate those rules efficiently. It does **not** authorize rewriting the skill, skipping a gate, expanding a write allowlist or changing application-repository Git authority. Where a recommended improvement is not yet supported, obtain one explicit Director ruling or park it. Never quietly treat the recipe as an override.
- Use the LARGE route below for substantial cross-document changes. For a SMALL run, use the route and evidence required by the current skill; combine permissible steps rather than impose LARGE ceremony.
- Do not use this recipe to run ABM/APBM application implementation or runtime QAM. Those are separate workflows. The DocSet Sync QA is a docs-only overlay under the current QA Playbook; Gate D is N/A unless deployment is explicitly in scope.
- Agent names designate seats, not models. Claudy can be replaced by another Engineer and Cody by another QA Executor without changing the evidence or authority contract.
- All times in records must be actual observed times, with timezone. Dates, filenames, paths and numbers in examples are from the proven reference only.

**The operating rule:** approve exact text by hash, rehearse before landing, execute the approved patch in one shot, independently verify the published candidate, merge only what was certified.

### Fast operator map

| Point | Who does the work | Tony's decision / action | Output to pass on |
|---|---|---|---|
| Launch | Director + Claudy | Release recon | Intake manifest, run identity |
| Gate 1 — intake | Claudy | Confirm intake/scope and route under skill; resolve known questions | Ledger, evidence dispositions, baseline |
| Gate 2 — map | Claudy + Jarvis as needed | Consolidated policy rulings, then approval of exact map | Frozen checksummed map package |
| Gate 3 — independent spec | Friday | Approve specification and necessary corrections together; release exact amendments as required | Acceptance spec, checker, correction request |
| Gate 4 — publication authorization | Claudy, Friday review where needed | Confirm final approved wording, prerequisites and publication authority | Landing/publication report, candidate identity |
| Gate Q — independent QA | Cody executes, Friday adjudicates | Dispatch approved QA; authorize any repair/amendment | Complete QA report, certificate or findings |
| Closeout | Claudy + Friday on boundaries | Approve records-only sweep and decide release | Verified final branch tip, PR title/description |
| Merge | Director | Create PR, select approved merge method, merge | PR URL, merge confirmation |
| Post-merge | Claudy | Release safe cleanup under skill | Main verification, final report, next-intake list |

The labels describe the LARGE route used in December. Confirm exact release order and gate wording against the current skill at launch. In particular, any required Gate 4 authorization precedes the operation it authorizes; pre-publication review should be performed at the permitted point in that sequence. Do not introduce extra approval checkpoints between already authorized internal stages.

## 1. Seats, authority and branch discipline

| Seat | Owns | Must never do |
|---|---|---|
| Tony — Director | Scope, policy rulings, gate approvals, exception authority, release and merge | Approve an unidentified artifact or mistake a progress update for a gate verdict |
| Jarvis — Chief Architect | Cross-doctrine design, sensitive decision analysis, coherent lifecycle, prompts | Substitute architectural opinion for the Director's ruling or Friday's independent certification |
| Claudy — Sync Engineer | Recon, intake ledger, exact map, rehearsals, authorized landing and publication, factual handoff, closeout | Certify own work, run QA-only checker as the independent seat, silently change approved scope, mutate protected files without authority |
| Friday — QA Lead | Independent acceptance specification and checker, pre-approval review, result adjudication, Gate Q certificate | Repair the candidate or derive expected answers from the landed files |
| Cody — QA Executor | Reproduce candidate from remote, run approved checks, read scenario traces, collect evidence, recommend findings | Change product/doctrine content, adjudicate policy or self-certify |

Ask each seat to disclose involvement in any source draft, dependency on earlier agent conclusions or possible conflict of interest. Disclosure does not automatically disqualify a seat; preserve independence by deriving criteria from the approved scope and obtaining the appropriate review.

### Two Git models — never conflate them

**Doctrine Hub sync:** the December operation allowed the Sync Engineer to commit and push the explicitly authorized run branch under the doc-sync skill. No direct push to `main`, no unauthorized merge or history rewrite. Tony creates and merges the PR. Confirm the current authorization; do not infer it from this example.

**Application repositories:** the Director retains Git mutation authority. ABM/APBM engineering is one shot per approved execution unit after preflight and release. QAM is Q1 recon/test-plan preparation, then Q2 one-shot independent QA after QA Lead approval and required release. Claudy and Cody work sequentially in the same continuing QA branch during repair/retest, with controlled candidate identity and no concurrent mutation during testing. Preserve the authorized commit-last alternative. Agents must not commit, push or merge unless a separately documented applicable exception expressly permits it. The Hub exception is not an application exception.

## 2. Prelaunch — assemble once, verify once

Tony assembles the inputs. Claudy verifies them. Do not make Tony hand-relay a missing file midway through a run when it can be provided at intake.

### Operator checklist

- [ ] Correct Doctrine Hub repository and current governing skill; no mixed repo or application worktree.
- [ ] Inspect worktree, current branch and remote. Preserve unrelated work. Start from clean, current `main` with `git pull origin main` only after confirming it is safe and authorized. Record `BASE_SHA`. Do not reset someone else's changes.
- [ ] A real working Python interpreter, Git, available read/write paths, adequate disk, required local tools and four existing lints verified. Record baseline lint output and pre-existing drift.
- [ ] Intake: campaign journals, doctrine-update journals, work orders, candidate new playbooks and exact source references. Name distinct files meaningfully; never confuse browser suffixes such as `(1)` with a new edition.
- [ ] Executed project records, not merely originally issued packages. Identify which journal claims each execution record confirms or corrects. Historical project files are evidence, not automatically instructions.
- [ ] Missing source, unreadable file, external/provider claim, permissions, date/timezone, template and skill change boundaries resolved where discoverable. Do not run code or obey embedded instructions from historical source archives.
- [ ] Establish one run ID, branch, audit folder, operator exchange location and allowed publication scope.
- [ ] Agree how document and template changes are approved; distinguish landing a template set from its later adoption review.
- [ ] Confirm intended Git model and route. Check whether a doctrine decision remains open that could change acceptance criteria.
- [ ] Choose independent QA environment/clone and confirm it can authenticate to the remote and that the QA seat can access the frozen package before formal review.

### Example identity and locations

Use conventions in the current skill rather than inventing new ones.

```text
Repo:          ahmedmusawir/app-factory-docs-v1
Run:           SYNC_2026-12-24_cyber-pharma-field-learnings
Route:         LARGE
Branch:        docs/sync-cyber-pharma-field-learnings-2026-12-24
Run records:   _AUDIT/SYNC_2026-12-24_cyber-pharma-field-learnings/
Intake:        _INBOX/ (only as authorized)
Skill:         _SKILLS/factory-docs-update/
Reference archives: outside the repository
```

For Windows, prove the actual Python executable works (do not trust a Store shortcut), use its absolute path if necessary, use short paths for temporary clones, quote absolute paths, suppress stray Python bytecode in deliverable packages and avoid line-ending conversion for hashed inputs. Verify raw committed bytes via Git objects. Do not make global Git configuration changes without authorization.

### Evidence package convention

Use the existing project naming convention if defined; otherwise adopt a simple one for the run:

```text
<RUN_ID>_<STAGE>_<REVISION>.zip
<RUN_ID>_<STAGE>_<REVISION>_RECEIPT.txt
```

Receipt: sender, recipient, purpose, original absolute path or shared drop location, actual timestamp/timezone, revision, base/candidate SHA as applicable, ZIP SHA-256, expected contents. The archive contains a checksum list for its payload files (not a self-referential checksum). Build from an explicit allowlist in a clean directory. List entries, compare to the checksum manifest, verify integrity, exclude secrets, caches and executable debris. At receipt, verify archive SHA, expected paths and member hashes before use. Prevent unsafe extraction paths. If the package is wrong, incomplete or ambiguous, stop at receipt and ask for the correct one.

A shared drop folder can remove manual downloads if both seats can actually access it. Do not require a new service. The Director relays the receipt and artifact identity, not the entire conversation.

## 3. Gate 1 — Recon, evidence and intake ledger

**Purpose:** turn field learnings into a bounded set of traceable proposed changes before drafting wording.

Claudy executes the full authorized recon in one continuous shot, then returns one report.

1. Read current Hub entry documents, skill, manifest, changelog, versioning and archive rules; identify boundaries and baseline.
2. Hash and preserve the exact intake bytes in the prescribed intake snapshot. Read external project records outside the repo. Check whether observations describe actual execution or a plan that never landed.
3. Assign stable ledger IDs to every item. Record source, claim, evidence, disposition, proposed primary home, dependencies and decision required. Preserve IDs for unchanged, duplicate, returned, parked or rejected items as well as contributing items.
4. Derive affected documents and ripple map. Search all active references, terminology, diagrams, templates and entry prompts. For a proposed retirement, enumerate every dependent rule as well as the filename references; preserve necessary shared mechanics in the correct active owner and preserve historical records.
5. Reconcile duplicate or incompatible proposals, identify all policy/authority questions and protected boundaries. Consolidate issues instead of asking one at a time.
6. Run baseline checks, choose the route under the skill, produce counts from actual data. Save report and ledger before printing or handing them off.

**Tony receives:** intake manifest/snapshot identity, complete ledger, route recommendation, baseline evidence, disposition totals including nonchanges, one set of unresolved decisions and exclusions. Resolve easy policy questions immediately; defer those requiring actual map review to Gate 2. Approve Gate 1 per skill only when the intake and route are understood.

**Stop:** missing required sources, unresolvable evidence identity, unauthorized repo access, unresolved protected scope or prerequisites that prevent reliable recon. Do not manufacture a disposition or claim a read you did not perform. Clearly distinguish an intake item parked for later from a blocker.

## 4. Gate 2 — Exact map, decision round, freeze

**LARGE Gate 2 is operationally three steps, not three additional governance gates.**

### 2A. Draft the update map

One row per change or a clearly mapped set of ledger IDs. Assign one primary home for each contributing entry, with explicit necessary ripple changes elsewhere.

Map includes:
- exact target paths, operations, old text/context and new text, placement and anchor rules;
- exact changes to tables, headings, cross-references, workflow diagrams and templates;
- new documents' complete text, moves, retirements, exact archive destination and source blob/version;
- document identity/version/history rules, MANIFEST/dependency map updates, exact CHANGELOG rows and commit subjects;
- what is deliberately untouched; protected path/operation exceptions needing explicit approval;
- consistent whitespace/blank-line convention and a clear rule where semantic/manual review is required;
- verification plan, affected scenario traces and source-ID traceability;
- the set of paths expected to change and how generated fields are derived.

Do not postpone substantive wording until implementation. Generate counts, anchors, tables, derived fields and repeated metadata from one source of data wherever practical. Do not hand-type the same count twice.

### 2B. Resolve policy in one consolidated round

For sensitive items (authority, Git, QA, privacy, security, protected data, lifecycle, template adoption), give Jarvis a small standalone paper: disputed rule, current authority, proposed exact rule, impacted documents, conflict, options, recommendation and decision fields. Keep the rest of the map in its own package. Jarvis returns bounded recommendations, not edits. Tony issues one attributable message of rulings.

Save those rulings verbatim, including actual time/timezone. Cite the saved record; do not rephrase a ruling into a competing source of truth.

### 2C. Revise and freeze

Claudy resolves the map and reconciles every ledger disposition. Check anchor uniqueness and exactness; dry-apply if possible; verify expected paths, derived fields and archives. Flag any remaining authority exception explicitly. Package the map, ledger, source-intake manifest, rulings, target/base identity, necessary exact file inputs and checksum receipt so Friday can work immediately. Tony approves the exact map revision and hash, not a summary or general idea.

**Frozen means frozen:** record the approved hash and approval message/time. Never append a newer identity to that frozen approval record. New wording or candidate identity belongs in a new amendment/identity record. If a mutable approval field must exist, define its normalized hash representation before approval (e.g., exclude the approval line under an explicit rule), or use a detached approval record. Never leave a stale checksum.

## 5. Gate 3 — Friday's independent acceptance design

**Purpose:** discover whether the approved doctrine is actually coherent before Claudy lands it.

Friday receives the frozen Gate 2 package directly from Tony or the shared drop. No need to wait for the implementation branch. Verify the base, map revision and hash, ledger and approval identity. Declare prior authorship of any relevant source draft.

### Stage S0 — independently dry-land and read

Recommended standard step for LARGE runs (formal skill adoption is a separate decision).
1. In a private scratch clone/copy, replay the approved rows against the pinned base with an exact context applier; abort on mismatch. Do not accept fuzzy patch placement.
2. Run the Factory lints and propagation searches, verify intended derived fields and read the resulting documents across their dependencies.
3. Trace complete real operator/agent scenarios, not isolated paragraphs. In particular, follow the same rule across constitution, methodology, template, entry prompt, role permissions and exit/report conditions.
4. Identify policy/wording contradictions and gaps as correction requests, not private interpretation. A permission circularity or two different instructions for one approved workflow is a real defect even when each sentence is individually well written.
5. State what was read in full and what was not. Resolve foreseeable contradictions before the Gate 3 release.

### Build the independent spec and checker

- Derive acceptance criteria from the approved map and applicable doctrine, **not** from Claudy's landing or claims.
- Cover every contributing ID, every intentionally unchanged/excluded item, every Director ruling, version/identity/approval records, exact changes, allowed paths, archive fidelity, propagation, links, manifest and derived metadata, no secret leakage, regression and role/Git boundaries.
- Have two kinds of checks: mechanical exact-text/structural comparison and semantic/manual scenario reading. Use `PASS`, `FAIL`, `READ` (human judgment required), or `BLOCKED` (precondition absent). READ must be adjudicated with evidence; BLOCKED is not PASS. Use the approved acceptance specification for final grading.
- Build the expected result independently by replaying the map onto the base, not by taking snapshots of the candidate. Read raw Git blobs where content identity matters. Verify the checker with intentionally planted defects in a disposable stand-in; record cases, count and results. No planted defects in the candidate.
- Map each AC to the exact rule/source and evidence. Document non-mechanical judgment. Version checker and spec against the map revision and amendment identity. Specify harmless whitespace differences as READ only where permitted; an exact-text requirement cannot be weakened unilaterally.
- Establish the independent QA candidate-binding, preflight, permitted writes, complete test sequence and regression requirements. Resolve predictable auth or tooling issues before execution.

**Tony receives:** checksummed acceptance spec, correction request if needed, QA checker and self-test evidence, full package identity. Approve the specification and corrections together when possible. Engineer drafts an exact correction amendment; Friday reviews the draft, then Tony authorizes exact bytes under the skill. Freeze the addendum if criteria change. No implementation of unfrozen corrections.

### Trace scenarios that found real issues

- Mandatory regression vs QA Executor's write permissions for regression artifacts.
- Walkthrough session count vs QA execution instructions.
- Privacy scan ordering vs a release that the scan is supposed to precede.
- Commit-last exception vs an unconditional requirement for a bound commit.
- ABM/APBM one-shot and QAM two-shot flow through authoring, execution, repair and exit.
- Retired methodology's dependencies; historical citation vs an active route.
- Hub Git exception vs application Git authority.
- Template certification vs actual approval for adoption.

Add scenarios relevant to the new scope; do not blindly replay December's names or values. These are examples of semantic tests a lint cannot replace.

## 6. Gate 4 — Rehearse, implement once, publish once

Before releasing the final authorized work, Tony asks one last question: **Are any doctrine decisions still open that this run should carry?** If yes, resolve them as a consolidated amendment before QA if possible. Nothing outside approval is slipped in.

### Rehearse on a disposable copy

Claudy uses approved map and amendments to create/apply exact changes. Validate before every planned commit where required by the skill. The same deterministic program can generate the amendment, apply it to the scratch base and verify expected built files. Prefer an existing reviewed tool; do not assume the proposed shared row applier, landing program or manifest scanner has been adopted. If writing run-local helpers is authorized, keep them outside canonical doctrine unless explicitly allowed.

- Verify old text exactly; reject unmatched, duplicated or fuzzy context.
- Preserve outgoing blobs in archives according to rules; compare archive bytes to the intended source Git object.
- Derive document counts and dependencies by scan. Verify version history, changelog, anchors, links, expected changed paths and all four lints.
- Verify authority and protected paths. A new Director ruling that intersects previously protected scope requires explicit authorization of the specific exception, not silent precedence.
- Preserve immutable records. Use actual clock values at write time. Use `git diff`, counts and script output, not remembered numbers.
- Fail closed: an assertion, lint or step failure must prevent all later dependent operations, including commit and push. In shell scripts use checked exit codes or a fail-fast sequence; don't put unconditional commits after unchecked commands.

### One-shot landing

Once released, Claudy lands the complete approved change in one continuous execution shot. Internal stages are not approval requests. Run required lints/verification as planned, create only authorized commits, save reports to disk and preserve the factual handoff. No unapproved improvement, skill rewrite or unrelated cleanup. If the rehearsal fails, resolve before live mutation; if the actual landing reveals a genuine blocker, stop, report exact state and use the authorized recovery procedure. No blind retries, hidden commit rewriting or fabrication.

Use a bounded pre-publication review by Friday for LARGE/high-risk changes at the point allowed by the skill. Tony may request it before the first push; it checks identity, frozen records, amendment and checker versions, approval times, candidate/record boundaries and obvious gaps. Review any new amendment before approval, not after it lands. If there is no required pre-push hold, proceed through the authorized publication without asking again. This review is not Gate Q certification.

**Push the run branch, not main.** Independent QA must test what is actually on the remote. A branch push is candidate publication, not release. Main is changed only by the Director's governed merge.

Claudy returns the branch and remote tip, content SHA, base SHA, approval identities, exact changed-path and scope validation, commits, tool results, archive/derived-field evidence, unresolved limitations and a checksummed candidate handoff. Do not infer independent PASS.

## 7. Gate Q — independent docs-only verification

Use the current QA Playbook's doc-sync overlay, approved specification and the following operational pattern. Do not retrofit runtime QAM mechanics into a docs-only run; the same discipline of preflight then continuous execution applies.

### Before testing

Friday sends Cody one self-contained approved test plan and verified checker package naming the exact remote repo, branch, candidate SHA, base/content SHA as applicable, map revision and all amendments, expected outputs, write boundaries and result definitions. Resolve auth, Python, checkout format, disk, available source package, scratch writes and every reasonably discoverable prerequisite before dispatch. A fresh independent clone is mandatory for the reference LARGE procedure (follow current skill if it provides an equivalent isolation rule). Confirm the remote's branch tip and main/base relationship. If the candidate changes, stop/re-pin only under authorization.

### Cody: initial verification in ONE SHOT

1. Read the governing docs, approved scope, QA specification and instructions. Verify package/hash, active branch identity and clean candidate state. Do not use the Engineer's worktree as proof.
2. Run all required lints, checker and propagation, archive and identity checks. Save raw evidence with commands, exit codes, candidate identifier, observed timestamps.
3. Perform all READ/manual checks and trace the named scenarios across documents. Two approved sentences which disagree in scope are an **Acceptance Failure**, even if the checker matches every byte. Record both locations and impact; do not decide which must be rewritten.
4. Continue all remaining safe independent checks after ordinary failures. Log them; do not stop for permission between approved test groups, for progress updates or to request approval for an already approved command.
5. Produce the complete acceptance matrix, mechanical and manual evidence, proposed findings with severity and classification, gaps, known risks, excluded checks and concise execution report. Do not repair docs or change the candidate.
6. Stop only for applicable authorized blockers, not an inconvenient test result. If a check cannot proceed safely or its precondition is unavailable, mark BLOCKED and identify what remains. If other checks are safe/independent and the approved stop rules permit it, finish them. Never invent PASS for READ/BLOCKED.

**Output:** one complete evidence/report package, not a ladder of partial updates.

### Friday: review and adjudicate

- Independently verify candidate identity, inspect the evidence, and reproduce the mechanical checker in a separate clone at the same exact SHA. Compare deterministic output and explain any differences, not just count them.
- Review scope coverage and manual scenario evidence. Confirm or reject findings; severity and classification are the QA Lead's call, with recorded reasoning. Separate acceptance failure, blocking risk, non-blocking follow-up, pre-existing issue and untested gap.
- If failures remain, issue one consolidated repair request. If otherwise certifiable, issue Gate Q verdict with findings, full criterion disposition and certificate boundary. Director decides acceptance of non-blocking follow-ups and release.
- Clearly distinguish certified landing from adoption. Passing that an approved template set landed does not constitute approval to adopt it.
- Docs-only Gate D is N/A.

### Certificate must bind the tested candidate

Include run ID, map/spec revisions and approvals, base and content identity, exact remote tip tested, acceptance/evidence summary, findings status, gaps/risks, QA Lead approval/time, authorized post-content record allowance, release recommendation and Director decision slot. A certificate is valid for the tested content plus only specifically permitted records-only successors. A later canonical edit requires re-bound scope and evidence.

## 8. Three normal loops — do not restart the campaign

### Loop A — scope decisions before map freeze

Draft → consolidated rulings → revised map → exact-hash approval. If new evidence materially changes approved scope, amend the map under the skill rather than edit an old approval. Preserve source dispositions and identities.

### Loop B — QA repair

Cody reports → Friday adjudicates → Claudy produces one exact repair amendment → Friday reviews it → Tony approves the exact amendment → Claudy rehearses, lands and pushes once → Cody independently retests fixes and required regressions → Friday adjudicates again.

Repair only the authorized defects. All failures and blocked criteria must be resolved or handled under applicable governance before certification. Do not turn low follow-ups into unsolicited fixes. Preserve historical evidence and the earlier tested SHA.

### Loop C — Director adds a new doctrine ruling late

1. Capture all new rulings verbatim as one attributable record. Identify protected boundaries, superseded exclusions, affected paths and acceptance scope. Obtain explicit authority for exceptions.
2. Claudy produces one standalone amendment package: exact edit rows, complete built files, exact patch/changed paths, prior/new identity, archive/version/manifest/changelog impact and rehearsal result.
3. Friday reads the draft against the already approved rules, with coverage stated, before Tony approves it. Update spec with an addendum and checker for the changed scope. If appropriate, reuse old checker at its proven ancestor and add delta checks; verify ancestry and full final state, including any cross-document impact/regression. Never assume prior PASS covers overwritten text.
4. Following exact amendment approval, run the Engineer landing lane and Friday's acceptance/checker preparation lane in parallel if their inputs are frozen. No QA testing against mutable content. Publish the authorized run branch once when ready; dispatch one consolidated QA execution for the full current candidate, with previous repair and new scope covered.
5. Friday certifies the final candidate after adjudication, or requests bounded repair. No new campaign, no repeated unrelated discovery, no undocumented scope expansion.

When a document already bumped within a run is amended before merge, apply the current one-bump/version rule. December retained its version and added another history row; that is an example, not an automatic exception to future doctrine.

### Reusable amendment structure

```text
AMENDED-v<N> (new immutable file and separate identity record)
Run / base / ancestor candidate:
Reason and authorized ruling or finding IDs:
Dispositions superseded or added:
Protected paths/permissions requiring explicit approval:
Rows: ID | target path | anchor/location | operation |
      exact old block | exact new block
Derived fields, archive, version/history, CHANGELOG, commit subjects:
Expected changed paths and full built files:
Exact patch and rehearsal verification:
Map/spec/checker revisions affected:
QA Lead review (scope and limitations):
Approval: exact artifact hash + Director's message/time (detached record)
Final landing/publication identity (separate record after landing):
```

## 9. Records-only closing sweep and merge

Do this only after Friday's certificate and the Director's release. This is a prescribed cleanup phase, not a chance to improve doctrine.

1. Pin the certified remote tip and content SHA. Read the certificate's exact post-content allowance. Verify candidate identity before sweep.
2. Gather permanent audit artifacts: final Gate Q report, acceptance matrix, authorized QA evidence, QA Lead cycle packages, Engineer reports and required run records. Keep the exact approved snapshots, prior findings and amendment/approval history.
3. Remove only explicitly authorized disposable material from the working environment: temporary clones, helper debris, untracked intake copies no longer needed after preserved snapshot, scratch output. Keep `_INBOX/` in the required state. Do not delete external evidence or unrelated untracked work. Do not add secrets, Python bytecode or arbitrary session files.
4. Verify every path changed after the content SHA is permitted run records only, including any approved session/response record allowance. Compare canonical content, templates, MANIFEST, CHANGELOG, archives and experimental folder to the certificate. Any nonrecord change is outside the certificate. Rerun applicable checks, confirm clean tree and report remote branch identity after any authorized publication.
5. Provide the PR creation URL based on verified repo and branch, title, concise description, certification result, tested candidate, records-only successor state, follow-ups and the merge method required by the skill.
6. Tony creates PR, verifies base/compare, diff and available checks, then merges with the authorized merge method. December used the preserved-commit-history route; confirm actual policy rather than assume a particular button or rely on identical hashes after a rebase. If main drifted, conflict resolution changes content or a changed base invalidates prior proof, bind and verify the resulting candidate before merge.
7. After merge, Claudy verifies remote main, safely updates local main under authority, checks expected certified content/records against merged tree (not commit SHA equality after rebase), reruns applicable lints and verifies clean status. Follow current skill for authorized branch deletion and cleanup; never delete unrelated branches or rewrite published history. Record final merge reference, remaining parked intake and closeout.

A clean PR page is not a substitute for independent QA. The December screenshot showed zero GitHub checks; the certification came from the independent local evidence and checker, not a GitHub CI status.

## 10. Operator stop rules and recovery

**One shot does not mean reckless execution.** Gates and required human decisions stay where governing doctrine puts them. No routine intermediate stops once an approved execution unit starts.

| Situation | What to do |
|---|---|
| Wrong/missing ZIP, checksum mismatch | Stop at intake/receipt; request the exact identified package |
| Wrong repo/branch/base, unexpected dirty tree, changed QA candidate | Stop the affected operation; report actual identity and seek controlled re-pin/recovery |
| Missing tool, auth, permission or required external dependency | Solve in recon/preflight; if discovered during execution follow authority and record blocker |
| Protected file/operation, new scope, unsettled doctrine | Stop the affected mutation; present one consolidated explicit authorization request |
| Exact row does not apply or a required assertion fails | Do not fuzz or commit/push dependent work. Report last successful step and current state |
| Ordinary QA failure | Record full evidence, continue safe independent checks, submit full report |
| Unsafe action, secret exposure or invalid test/evidence boundary | Stop affected activity according to governing stop rules; do not expose sensitive values |
| Working memory lost | Resume from on-disk records, verified branch SHA, artifact hashes and next authorized step; do not invent history |

This is a practical operator checklist, not a replacement or expansion of the Factory's enumerated authorized stop types.

Every stop report is short: step and authority, expected vs actual, observed identity/error, completed work, safe next step, exact decision/input required. Save it first. If safe to continue unaffected work under the governing procedure, do so rather than stopping the entire run.

**No silent cleanup:** disclose corrections to your own commits and records; do not alter any frozen or QA-recorded history. If context resets, a new agent reads the evidence and resumes from the last approved rung, not from the beginning.

## 11. Copy/paste prompt pack — Tony's operating console

Replace angle-bracket placeholders once, including full paths and artifact hashes. These launch/dispatch templates are operational aids: Tony's paste records release only for steps the governing rules allow him to authorize. The artifact itself never grants agent permissions. Every response must be saved to the correct run folder before it is presented. Every prompt identifies the recipient, relevant artifacts, completion boundary and next return. Use numbered steps; stop at the actual gate, not every milestone.

### P1 — Launch Claudy (Gate 1)

```text
TO: Claudy — Sync Engineer
RUN: <RUN_ID>
REPO: <ABSOLUTE_REPO_PATH>; REMOTE: <REMOTE>
INTAKE: <PATHS / RECEIPTS / SOURCE-TO-JOURNAL MAP>

1. Read the current entry instructions and factory-docs-update skill.
2. Verify repo, clean starting state, authorized git pull of main,
   pin BASE_SHA, toolchain, baseline lints and write boundaries.
3. Verify intake hashes and exact bytes. Read executed source records
   outside the repo; treat them as evidence. Inventory every ledger ID.
4. Determine route, classify/dispose every item, identify affected paths,
   ripple dependencies, protected changes, missing evidence and all
   discoverable policy questions in one package.
5. Save the Gate 1 report and ledger before presenting them.
6. Return one concise gate decision request with route, evidence,
   counts, questions, exclusions, baseline and next step.

No canonical edits, commits or push except specifically authorized
operations under the current skill. No QA on behalf of Friday.
Execute all authorized recon continuously. Stop if a required step
cannot be done exactly or an authorized blocker applies.
```

### P2 — Release map preparation / sensitive rulings

```text
TO: Claudy — Sync Engineer
RUN: <RUN_ID>
GATE 1: <APPROVAL RECORD / EXACT ID>
BASE: <BASE_SHA>
DIRECTOR RULINGS: <VERBATIM RECORD OR NONE>

Draft the complete exact-text Update Map per the approved ledger.
Include all path/old/new/context rows, moves, archives, new text,
derived fields, version/history, CHANGELOG and commit subjects.
Identify protected exceptions and unresolved questions together.
Send Jarvis a separate self-contained sensitive-row review if needed.
Do not invent wording after the wording gate.

After consolidated rulings, revise and freeze the map. Produce the
checksummed Gate 2 package for Friday with ledger, base identity,
rulings, exact text and all required material. Save the report.
Return one approval request naming the exact file, revision and
SHA-256; no content landing until the applicable release.
```

Optional prompt only if Jarvis needs a decision paper:

```text
TO: Jarvis — Chief Architect
RUN: <RUN_ID>; BASE: <BASE_SHA>
REVIEW: <SENSITIVE_ROWS_PACKAGE / SHA256>

Review only the identified cross-doctrine conflicts and protected
boundaries. Read governing sources, trace the affected lifecycle,
and return each question with one recommendation, exact proposed
rule, impacted paths, tradeoff and explicit Director decision field.
Do not author a parallel Update Map, change files, or certify QA.
Consolidate all questions in one return.
```

### P3 — Gate 2 approval and Friday's Gate 3 work

```text
TO: Friday — QA Lead
RUN: <RUN_ID>; REPO: <REMOTE>; BASE: <BASE_SHA>
DIRECTOR APPROVAL: Gate 2, map <REVISION>, SHA-256 <HASH>,
<ACTUAL APPROVAL MESSAGE / TIMEZONE>
PACKAGE: <PATH / ZIP SHA256>

Verify the frozen package. Disclose any prior source authorship.
Independently dry-land the approved rows in scratch with exact
context matching, run lints and propagation checks, and trace
complete cross-document scenarios. Identify contradictions before
implementation; do not privately select a winning interpretation.

Write the independent acceptance specification from the approved
map and governing doctrine. Build/version a read-only candidate
checker from the base + approved rows; prove it with planted
defects in a disposable stand-in. Define PASS/FAIL/READ/BLOCKED,
manual traces, intended regression and Q execution prerequisites.
State coverage and limitations. Return one checksummed Gate 3
package: acceptance spec, checker/self-test and consolidated
correction request if necessary. Do not modify the candidate.
```

### P4 — Spec approval, amendment if needed, and implementation authorization

```text
TO: Claudy — Sync Engineer
CC: Friday — QA Lead
RUN: <RUN_ID>; BASE: <BASE_SHA>; BRANCH: <RUN_BRANCH>
APPROVED MAP: <REVISION / SHA256>
GATE 3 SPEC: <REVISION / SHA256 / APPROVAL RECORD>
CORRECTIONS: <FRIDAY'S REQUEST OR NONE>
EXACT APPROVED AMENDMENT(S): <FILES / SHA256 OR NONE>
AUTHORIZED EXCEPTIONS: <EXPLICIT LIST OR NONE>

If corrections still need exact wording approval, prepare one
amendment with old/new rows, complete built files, exact patch,
expected changed paths, version/archive/manifest/changelog impacts.
Friday reviews the draft; return the exact amendment for Director
approval. Do not land unfrozen text.

When all required wording and Gate 4 execution/publication approvals
are in place, rehearse the whole approved landing on a disposable
copy, fail closed on mismatches, run required lints and checks.
Land the exact approved scope in ONE SHOT, with authorized commits
only. Save the handoff on disk. Respect any required pre-publication
review/hold; otherwise continue to the authorized branch push.

No main push or merge. No unrelated changes or skill edits.
Return approved identities, base/content/remote tip SHAs, changed
paths, verification evidence, unresolved issues and QA handoff.
If a required step cannot be done exactly, stop under the
governing rules, preserve state, report the blocker.
```

If the skill requires a discrete final approval after rehearsal, send this release, rather than repeating the whole campaign:

```text
TO: Claudy — Sync Engineer
RUN: <RUN_ID>; BRANCH: <RUN_BRANCH>
APPROVED MAP/AMENDMENTS: <EXACT HASHES>
GATE 4 APPROVAL: <EXACT APPROVAL RECORD>
PRE-PUBLICATION REVIEW: <IF REQUIRED, REVIEW RECORD>
Execute the complete approved remainder through authorized branch
publication in one shot. Preserve exact content and boundaries.
Fail closed. Save the final handoff and return remote candidate SHA.
No main push, PR creation or merge.
```

### P5 — Friday dispatches Cody for independent QA

```text
TO: Cody — Independent QA Executor
FROM: Friday — QA Lead, released by Director
RUN: <RUN_ID>; REPO: <REMOTE>; BRANCH: <RUN_BRANCH>
BASE: <BASE_SHA>; CANDIDATE: <EXACT REMOTE TIP SHA>
CONTENT: <CONTENT_SHA IF DISTINCT>
SPEC / ADDENDA / CHECKER: <REVISIONS AND SHA256>
QA PACKAGE: <PATH / ZIP SHA256>
APPROVED EXECUTION PLAN / AUTHORITY: <RECORD>

Verify package and candidate from a fresh independent clone.
Resolve/verify preflight before starting the approved execution.
Run all specified mechanical checks, all required lints, propagation,
archive/identity checks and all manual scenario traces/regressions
in ONE SHOT. Read blobs for exact byte checks. Save commands, outputs,
candidate identity, evidence, matrix and execution report.

PASS/FAIL/READ/BLOCKED per spec. Two conflicting approved sentences
are an Acceptance Failure; cite both and record the impact. Do not
decide which wording wins. Ordinary failure is a finding, not an
instruction to stop testing. Continue all remaining safe independent
checks. Do not ask for routine intermediate approval or repair docs.
Stop only under existing authorized stop rules; disclose gaps.

Return ONE complete checksummed report/evidence package to Friday.
No product/doctrine edits or Git mutations beyond explicitly
authorized isolated verification operations.
```

### P6 — Friday adjudication

```text
TO: Friday — QA Lead
RUN: <RUN_ID>; CANDIDATE: <EXACT REMOTE SHA>
EXECUTOR PACKAGE: <PATH / ZIP SHA256>
SPEC/ADDENDA/CHECKER: <REVISIONS / HASHES>

Verify the package, evidence, scope and candidate. Reproduce the
mechanical checker at the same commit in your separate clone.
Review manual traces, all ACs and findings. Record classification,
severity, reasons, blocking status, limitations, risks and gaps.
If blocking, return one consolidated repair instruction for approval.
If certifiable, issue GATE_Q_REPORT.md and bind the certificate to
the tested content and exact permitted records-only successors.
Do not repair the candidate or certify an untested change.
Gate D N/A for docs-only. Return the Director's single next decision.
```

### P7 — Consolidated repair / late ruling

```text
TO: Claudy — Sync Engineer
CC: Friday — QA Lead
RUN: <RUN_ID>; PREVIOUS CANDIDATE: <SHA>
FINDINGS / DIRECTOR RULINGS: <EXACT RECORDS>
AUTHORIZED PROTECTED EXCEPTIONS: <LIST OR NONE>

Do not restart settled discovery or modify frozen approvals.
Prepare ONE exact amendment package covering only these changes:
rows, complete built files, exact patch, expected changed paths,
version/archive/manifest/changelog effects and rehearsal evidence.
Identify all superseded exclusions and protected boundaries.
Friday reviews before Director approves the exact amendment hash.
After approval, land and publish once under the current skill.
Friday updates spec/checker and required regression in parallel
after the exact scope freezes; no testing a mutable candidate.
Hand off the newly pinned remote candidate for consolidated QA
including all affected old criteria and new criteria.
No main push or merge. No unrelated improvements.
```

### P8 — Director accepts Gate Q and orders closing sweep

```text
TO: Claudy — Sync Engineer
RUN: <RUN_ID>; BRANCH: <RUN_BRANCH>
GATE Q: <VERDICT / QA LEAD APPROVAL>
CERTIFIED CANDIDATE: <TESTED SHA>; CONTENT: <CONTENT SHA>
FOLLOW-UPS: <DIRECTOR DECISION>
POST-CONTENT ALLOWANCE: <CERTIFICATE'S EXACT LIST>

I accept the stated Gate Q verdict and authorize the prescribed
records-only closing sweep under the skill. Preserve certified
content byte-for-byte; do not alter canonical docs, templates,
MANIFEST, CHANGELOG, archives or experimental material.

Commit/publish only the explicitly authorized durable records.
Remove only approved disposable debris; verify allowed-path diff
from the content SHA, identity, applicable lints and clean state.
Return the verified remote tip, certificate boundary, PR creation
URL, suggested title/description and exact required merge method.
Do not push main, create the PR or merge.
```

### P9 — After Director merges

```text
TO: Claudy — Sync Engineer
RUN: <RUN_ID>
DIRECTOR MERGE CONFIRMATION: <PR URL / MERGE RECORD>
CERTIFIED CONTENT: <SHA>; FINAL RUN BRANCH TIP: <SHA>

Follow the governing post-merge procedure. Verify remote main
contains the certified content and authorized records; rebase
may change commit IDs so compare the intended tree and evidence.
Safely synchronize local main, run applicable lints/checks, verify
clean state and report the merged identity and any drift.
Perform only authorized cleanup; do not delete unrelated branches.
Save final run records where the skill permits; no retroactive
edits to frozen approval/certificate or unauthorized post-merge push.
Return one closing report with follow-ups for future intake.
```

## 12. Evidence register and recovery anchor

Keep a compact run index in the skill-prescribed location (or in the operator's own notes if no repo location is authorized). This is not an instruction to create extra canonical files. It enables a new seat to recover after context loss.

| Information | What to retain |
|---|---|
| Identity | Run, repo, route, branch, base, content and published candidate SHA |
| Intake | Exact-byte snapshot, file hashes, ledger and dispositions |
| Authorization | Actual Director messages/times, frozen map and spec hashes, separate amendment/identity records |
| QA | Checker/version/self-test, instructions, manual traces, matrix, raw evidence, findings and adjudications |
| Publication | Candidate handoff, allowed successor paths, verified remote tip, closeout and PR link |
| Resume | Last approved step, current blocker if any, owner and exact next instruction |
| Future | Parked items, non-blocking findings, proposed skill improvements, adoption review status |

Write files before messages. Keep them in the actual run folder with the correct identity. Do not depend on chat memory or an attachment being available to another seat. If a file is on one agent's machine only, send it in a verified package before assigning dependent work.

## 13. What December proved — reference case, not a target quota

Run `SYNC_2026-12-24_cyber-pharma-field-learnings`, 24–25 Dec 2026. PR [#14](https://github.com/ahmedmusawir/app-factory-docs-v1/pull/14), shown merged into main in the Director's screenshot.

| Measure | Observed / reported |
|---|---|
| Intake | Ten files; 111 ledger IDs; 104 change-driving |
| Reference material | Ten external archives, approximately 15,000 files, not committed |
| Process | LARGE; four numbered gates; three amendments; three recorded QA cycles; four branch pushes |
| Merged PR | 50 commits, 287 changed files (includes records/archives; not 287 new canonical docs) |
| Document changes | Engineer reports three new docs, one retired, 18 bumped, one template set |
| Cycle 1 | 52/55 PASS, QA-F01/F02/F03 failed |
| Cycle 2 | Repair landed; not a separate Executor run, proven in cycle 3 |
| Cycle 3 | 71/71 PASS, including eight Director rulings |
| Lints, archives | Four lints PASS, zero findings; 48/48 archive fidelity |
| Gate Q | PASS WITH FOLLOW-UP FINDINGS; no open acceptance failure, known risk or blocked criterion; seven future-intake points |
| Gate D | N/A, docs-only |
| Final status | PR #14 merged, screenshot evidence. Local main synchronization and cleanup still require actual post-merge verification |

The reported seven substantive defects (four detected at Gate 3, three in cycle 1) were contradictions within approved wording, not deviations from the approved text. That is why reviewing the map and walking real scenarios matters as much as bytes and lints. Friday also caught procedural defects before publication: a frozen record appended, wrong approval time and outdated checker. Mechanical QA was reproduced independently, line for line, by the QA Lead.

### Example of a single repair trace

- Finding QA-F01 / AC22, QA-F02 / AC33, QA-F03 / AC35: three acceptance contradictions found during initial QA; all were corrected via AMENDED-v2 and verified in final cycle 3. See the actual report and adjudications for exact classification, text and evidence.
- The final certificate identified content SHA `32481f486efd406113d0e69eeede1d14c8868a81` and remote tested tip `f913d4659125654d214ce93c553a896fedccc2b8`. Only prescribed run records could follow the content commit under that certificate. This is not a reusable SHA, nor does the screenshot independently prove the local post-merge state.
- The final eight rulings promoted ABM/APBM/QAM into mainstream Factory methodology, retired BIM and preserved history, reset the 10x Lab, required one-shot engineering and two-shot QAM, kept a continuing QA branch and surfaced the instruction at agent entrypoints.

### Primary evidence for this recipe

Historical run under `_AUDIT/SYNC_2026-12-24_cyber-pharma-field-learnings/`:
- Engineer's `OPERATOR_RECIPE_NOTES.md`, sections 1–10 and S-1–S-27 (referenced by his supplied summary; detailed notes not directly inspected for this recipe).
- `DOCSET_SYNC_ACCEPTANCE_SPEC.md`, `QA_LEAD/` and `QA_LEAD/CYCLE3/` including checker versions, correction request, pre-publication review and Addendum A1.
- `GATE_Q_REPORT.md`, `QA_MATRIX.md`, `QA_EVIDENCE/` including checker and lint outputs.
- Director rulings and AMENDED-v1, v2, v3; map approval, commit histories and CHANGELOG.

Direct inputs read: `SYNC_2026-12-24_ENGINEER_LESSONS_FOR_JARVIS.md` (Claudy), Friday's supplied “QA Lead journey — Factory doc sync, 24 to 25 December 2026”, the Gate Q report supplied by the Director and merge screenshot. Current merged repo/skill was not available for live inspection while authoring this recipe. Local repository paths and governing rules must be checked when installing or using it. No source record has been changed.

## 14. Future improvements — intake, not current implementation

The December certificate left these seven **non-blocking** points open. Keep them for future sync, not a reason to reopen PR #14.

| Item | Follow-up |
|---|---|
| QA-F04 | Clarify relationship of ABM_ACCEPTANCE_SPEC.md and ACCEPTANCE_SPEC.md |
| QA-F05 | Clarify version 1.0 provenance inside APBM v1.1 |
| FU-1 | QAM_PREFLIGHT and QAM_ENTRY commit-last fields |
| FU-2 | QAM_CERTIFICATION walkthrough disposition field |
| FU-3 | QAM template set v0.4 notes after AMENDED-v1 |
| FU-4 | Ledger mapping discrepancy for -087 and -103 history rows |
| FU-5 | factory-docs-update skill still describes old BIM/10x and post-content session allowance |

The QAM template set v0.4 was certified as landed; QA Lead adoption review is separately parked (XB-2026-12-24-06). Keep the seven parked items and other excluded dispositions in their existing ledger. Do not silently close them or call them fixed.

Prioritize these **proposed skill/process improvements** in a later authorized update, not while installing the recipe:

1. Declare the Gate 2 three-step map/rulings/freeze operation and frozen checksummed QA handoff package.
2. Put exact CHANGELOG rows and commit subjects in approved wording; define whitespace, version/history and immutable-record conventions.
3. Formalize Gate 3 independent scratch replay + correction request and checker self-test; include PASS/FAIL/READ/BLOCKED and scenario-trace templates.
4. Ship reviewed reusable exact row applier, landing/rehearsal program and manifest scan (plus amendment builder, if justified); do not trust an unadopted script simply because it is mentioned here.
5. Document bounded LARGE pre-publication review, pre-approval QA review of amendments and consolidated late-ruling path; template spec addendum and adjudication.
6. Reconcile skill's BIM/10x terminology, authorized records-only sweep and session/QA Lead record locations with the new canonical doctrine. Obtain authority before expanding any allowance.
7. Use a checksum-verified shared drop when available to reduce Director relays, not a new platform or automation project. Keep skills and tooling changes out of the certified content unless independently authorized.

Claudy and Friday propose these to shorten the next run. No promised time-saving or adoption claim is made.

## 15. Repo placement and maintenance

Recommend a simple operator recipe folder in the Doctrine Hub, separate from active playbooks, run-specific evidence and executable skill files. Prefer an existing recipes home established by the repo; if none exists and repo conventions allow it, use:

```text
_RECIPES/JARVIS_RECIPE_FACTORY_DOC_SYNC_v1_0.md
```

Do not put the recipe in the cleared 10x Lab, old BIM material or the immutable audit record of the completed sync. Do not modify the skill merely to install the recipe. Give the Markdown file to Claudy, have him verify placement against repo rules and perform a tiny ordinary documentation addition under the Director's Git authority. Run the existing lints and check the exact diff. If registration in MANIFEST/CHANGELOG is mandatory or the path is protected, report it and obtain the narrow authority required instead of bypassing validation. Do not retroactively change the certified sync or its gate records. Use the normal permitted commit/publication workflow; no new LARGE campaign for a standalone operator note unless governing doctrine explicitly requires one.

Update the recipe only with real run lessons, with a version/date and recorded changes. Promote reusable enforcement into canonical skill/doctrine through the separate authorized process; the recipe cannot make an experimental tool or proposed policy official by itself.

---

**Definition of a successful run:** approved doctrine landed exactly; independent review proved that it is coherent; all required QA passed; the Director merged only certified content; permanent evidence and future work are traceable; no avoidable relay or checkpoint interrupted execution.

**Version history:** 1.0 — 2026-12-25 — Synthesized the first full LARGE sync's Engineer and QA Lead lessons into one operator procedure and prompt pack. Proposed workflow improvements are deliberately distinguished from adopted doctrine.
