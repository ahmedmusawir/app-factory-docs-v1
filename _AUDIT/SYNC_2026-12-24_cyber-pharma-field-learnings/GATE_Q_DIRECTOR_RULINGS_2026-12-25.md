# Director rulings of 2026-12-25 — final doctrine amendment before merge

> Run `SYNC_2026-12-24_cyber-pharma-field-learnings`. Recorded by Claudy (Sync Engineer) on 2026-12-25. The text below is the Director's instruction as received, relayed by the Architect, copied unchanged from the session record. It is the authority for `UPDATE_MAP_AMENDED-v3.md`. Nothing in it is edited or summarized here.

~~~~text
TO: Claudy — Sync Engineer
FROM: Tony Stark — Director, via Jarvis — Chief Architect
CC: Friday — QA Lead
DATE: 2026-12-25

RUN: SYNC_2026-12-24_cyber-pharma-field-learnings

REPO:
C:\_MY_PROJECTS\app-factory-docs-v1

BRANCH:
docs/sync-cyber-pharma-field-learnings-2026-12-24

MISSION:
FINAL DOCTRINE AMENDMENT BEFORE MERGE

The Director has issued the following additional rulings.

Incorporate them into the current amendment alongside
QA-F01, QA-F02 and QA-F03.

This is NOT a new synchronization campaign.
Do not restart discovery or reopen settled decisions.
Preserve all previously approved work and QA evidence.

==================================================
RULING 1 — MAINSTREAM FACTORY ADOPTION
==================================================

ABM, APBM and QAM are no longer experimental
methodologies.

They are officially adopted components of the
mainstream App Factory.

1. Move ABM_PLAYBOOK.md and APBM_PLAYBOOK.md from
   the 10x Lab folder into:

   03_BUILD_METHODOLOGY/

2. Ensure QAM_PLAYBOOK.md and its associated templates
   have their canonical homes under the mainstream
   Factory methodology.

3. Remove experimental, pilot-only, 10x-only and
   outside-the-Factory classifications for ABM,
   APBM and QAM from active doctrine.

4. Preserve historical descriptions of their
   experimental origins as historical provenance.

5. Update the constitution, lifecycle descriptions,
   module vocabulary, MANIFEST, cross-references,
   applicable diagrams and document dependencies
   wherever necessary.

6. Do not maintain duplicate active playbooks.

==================================================
RULING 2 — RETIRE BIM
==================================================

BIM is now obsolete as an active Factory methodology.

Remove BIM_PLAYBOOK.md from active doctrine.

Preserve its final historical version under _ARCHIVE
according to existing Factory archive conventions.

Reconcile every active reference to BIM.

Route future engineering work through the appropriate
ABM or APBM methodology, or another existing approved
module type where applicable.

Do not perform a blind global text replacement.

Historical BIM campaigns, evidence, audit records,
retrospectives and module identities must remain intact.

Ensure no active instructions route future Architects
or Engineers into obsolete BIM procedures.

==================================================
RULING 3 — RESET THE 10X LAB
==================================================

The 10x Lab is reserved for NEW experimental
methodologies and research.

Inventory its current contents.

Move graduated canonical doctrine to its proper home.
Archive superseded experimental material.

Leave the 10x Lab folder empty except for .gitkeep.

Do not destroy historical evidence or unrelated work.

The intended result is a clean experimental workspace
ready for the next generation of Factory research.

==================================================
RULING 4 — MANDATORY ONE-SHOT ENGINEERING
==================================================

ONE-SHOT EXECUTION is a mandatory operating principle
for ABM and APBM.

The intended lifecycle is:

    Fresh Recon
        |
    Architect authors complete module
        |
    Engineer Plan Mode and preflight
        |
    Resolve prerequisites and ambiguities
        |
    Required plan approval
        |
    ONE-SHOT ENGINEERING EXECUTION
        |
    Complete self-verification
        |
    Complete Engineering report and QAM handoff

For APBM, the execution unit is the approved phase.
Do not collapse separately authorized phases into
one uncontrolled implementation.

Recon and Plan Mode must identify and resolve all
reasonably discoverable execution blockers BEFORE
the one-shot implementation is released.

This includes:

- Repository and baseline identity.
- Scope and acceptance criteria.
- Architecture and data contracts.
- Environment configuration.
- Dependencies and tool availability.
- Authentication and access.
- External service availability.
- Test fixtures and test infrastructure.
- Required permissions.
- Build and runtime prerequisites.
- Protected files and systems.
- Required Director decisions.

Once released, the Engineer executes the entire
approved implementation continuously.

Internal stages, milestones and verification
checkpoints are NOT permission-request checkpoints.

The Engineer automatically proceeds between stages
when their required conditions are satisfied.

The Engineer must NOT stop merely to:

- Report that a stage passed.
- Ask permission to start the next approved stage.
- Present intermediate progress.
- Ask whether to run already-approved tests.
- Request approval for routine in-scope work.
- Hand back an incomplete implementation report.

Preserve the existing authorized stop conditions.

A genuine safety, authority, contract or technical
blocker may require a stop.

One-shot execution does not authorize unsafe work,
scope expansion, weakened tests or fabricated results.

Engineering completion includes the full factual
QAM handoff. No separate assignment is required
merely to prepare QA documentation.

==================================================
RULING 5 — MANDATORY TWO-SHOT QAM MODEL
==================================================

Every ABM and APBM execution unit must contain a
complete module-specific QAM package from authoring.

QAM has TWO planned execution shots.

SHOT 1 — Q1: RECON AND TEST PLANNING

The QA Executor enters QAM and independently:

- Reads the governing doctrine and acceptance contract.
- Verifies the candidate identity.
- Reviews the Engineering handoff.
- Performs complete environment preflight.
- Verifies build and runtime readiness.
- Verifies authentication and required QA identities.
- Verifies authorized test credentials and roles.
- Verifies browser and automation infrastructure.
- Verifies required test data and fixtures.
- Verifies permissions and permitted external effects.
- Identifies contract contradictions.
- Prepares the independent test plan.
- Prepares the mandatory regression plan.
- Identifies all necessary human checkpoints.
- Produces the complete Q1 report and review package.

Q1 is where predictable operational problems
must be discovered and resolved.

Do not knowingly carry unresolved authentication,
environment, tooling or access problems into Q2.

Respect existing recon write and permission boundaries.

The QA Lead reviews and approves the complete plan.
Obtain the required Director release under existing
authority rules.

SHOT 2 — Q2: ONE-SHOT INDEPENDENT QA EXECUTION

Once approved and released, the QA Executor performs
the ENTIRE approved initial QA campaign continuously.

This includes:

- Independent build verification.
- Acceptance criteria verification.
- Automated tests.
- Runtime verification.
- Browser verification.
- Positive and negative tests.
- Security and authorization checks.
- Required regression coverage.
- One grouped Director walkthrough where required.
- Evidence collection.
- Acceptance criteria evidence matrix.
- Findings classification proposals.
- Complete execution report.
- Indexed QA result package.

Q2 is NOT a sequence of separate assignments.

The QA Executor must NOT stop between test groups
to ask for permission to continue.

An ordinary failed acceptance criterion is a finding
to record, not automatically a reason to terminate
the remaining QA campaign.

Continue every remaining safe, independent check.

Only the existing eight authorized stop types may
interrupt execution.

Do not invent additional stop categories.

Preserve required human judgment, safety boundaries,
candidate integrity and evidence requirements.

The first Q2 execution should return a COMPLETE
QA report, not a succession of partial reports.

==================================================
RULING 6 — REPAIR AND RETEST
==================================================

After the complete initial Q2 report:

    QA Executor submits evidence
        |
    QA Lead adjudicates findings
        |
    Authorized repair instruction
        |
    Engineer repairs
        |
    QA Executor retests
        |
    Required regression verification
        |
    QA Lead certification

Repair and retest are conditional.

They are NOT additional mandatory stages when
the initial QA campaign passes.

Preserve the existing Architect and QA Lead
authority boundaries, including the approved
direct-routing arrangements.

The QA Executor must never repair product code.
The Engineer must never independently certify
his own implementation.

==================================================
RULING 7 — SINGLE CONTINUING QA BRANCH
==================================================

The QA branch is the continuing certification line,
not disposable testing scaffolding.

For normal application module execution:

1. Engineering completes the candidate.
2. The Director establishes the QA branch.
3. The QA Executor performs Q1 and Q2.
4. The Engineer and QA Executor remain in the same
   application repository and on the same QA branch
   throughout repair and retest.
5. Engineering and QA work sequentially against
   controlled candidate identities.
6. No concurrent product mutation during QA testing.
7. All required regression checks pass.
8. The QA Lead certifies the final candidate.
9. Required cleanup and closeout are completed.
10. The Director publishes and merges the certified
    QA branch into main.

Do not create unnecessary repair branches,
disposable QA branches or competing certification lines.

Preserve the approved commit-last alternative and
its content-manifest identity requirements.

GIT AUTHORITY:

In application repositories, AI agents must NEVER
commit, push, merge or perform other unauthorized
Git mutations.

The Director retains those operations.

The current Doctrine Hub synchronization has its
existing explicitly authorized Git exception.

Do not confuse the two environments.

==================================================
RULING 8 — MAKE ONE-SHOT IMPOSSIBLE TO OVERLOOK
==================================================

This is the most important operational correction.

The Director has repeatedly observed Architects
and QA Leads forgetting the one-shot requirement.

Merely mentioning one-shot execution in a long
playbook is insufficient.

Place prominent mandatory instructions at the
actual authoring and execution entry points.

Inspect and reconcile the applicable:

- ABM_PLAYBOOK.md
- APBM_PLAYBOOK.md
- QAM_PLAYBOOK.md
- ARCHITECT_PLAYBOOK.md
- ENGINEER_PLAYBOOK.md
- QA_PLAYBOOK.md
- SOFTWARE_FACTORY_PLAYBOOK.md
- APP_FACTORY_BLUEPRINT.md
- RECON_QUESTIONNAIRE.md
- TESTING_PLAYBOOK.md
- RRM_PLAYBOOK.md
- Module authoring checklists.
- Engineering execution prompt templates.
- QAM entry and execution templates.
- QAM preflight and test-plan templates.
- Relevant CLAUDE.md and AGENTS.md entry templates.
- Active workflow documents and diagrams.

This is an inspection list, not an instruction
to rewrite every document.

Use one authoritative rule in each owning playbook
and concise mandatory pointers elsewhere.

Every future Architect authoring an ABM or APBM
must explicitly include the one-shot execution
instruction in the generated module.

Every future QA Lead approving Q2 must explicitly
confirm that the plan is designed for one-shot
execution.

Every execution entry point must tell the agent
to continue through all approved stages without
unnecessary intermediate approval requests.

==================================================
EXECUTION INSTRUCTIONS
==================================================

Combine these Director rulings with the outstanding
QA-F01, QA-F02 and QA-F03 repairs.

Record the Director's new rulings as an attributable
amendment to the existing approved scope.

The previous exclusion of ABM/APBM promotion
is explicitly superseded.

The previous limitation to three small wording
changes is expanded ONLY for the rulings above
and their necessary dependency reconciliation.

Do not alter frozen historical approval records.

Prepare one consolidated amendment containing:

- Exact changed wording.
- File moves and retirements.
- Necessary dependency corrections.
- Updated document identities.
- Required MANIFEST and CHANGELOG updates.
- Existing QA findings and their repairs.

Use existing archive and versioning conventions.

Do not change unrelated doctrine, skills, CI or
lint implementations.

Where an existing protected boundary requires
additional authorization, identify it explicitly.

Coordinate the amended acceptance scope with Friday.

Do not restart Gate 1 or the entire campaign.

Consolidate any required remaining approvals into
one concise request rather than separate ceremonies.

After approval and release, implement the entire
amendment in ONE SHOT.

Run all four existing lints and all applicable
verification and regression checks.

Verify:

- ABM and APBM are canonical Factory methodology.
- QAM is canonical and mandatory.
- BIM is absent from active methodology.
- Historical BIM records remain intact.
- 10x Lab contains only .gitkeep.
- No broken active references exist.
- No competing active playbooks exist.
- One-shot instructions reach actual agent entry points.
- Mandatory regression remains intact.
- Existing safety and stop rules remain intact.
- All previously approved doctrine is preserved.
- QA-F01, QA-F02 and QA-F03 are resolved.
- No unauthorized files changed.
- No credentials or sensitive data enter publication.

Prepare one final publication on the existing branch
under the authorized Doctrine Hub Git procedure.

Do not push main.
Do not create the PR.
Do not merge.

Friday will update the independent acceptance criteria
and dispatch Cody for the final consolidated QA cycle.

==================================================
DEFINITION OF DONE
==================================================

The Factory DocSet is ready for final independent QA,
certification and Director merge.

No new campaign.
No unrelated improvements.
No unnecessary ceremonies.
No repeated discovery.
No piecemeal execution.

Return one concise completion report with:

- Files moved, archived and modified.
- Rulings implemented.
- Verification results.
- Remaining genuine blockers, if any.
- Final candidate identity and QA handoff.

Proceed swiftly.
~~~~
