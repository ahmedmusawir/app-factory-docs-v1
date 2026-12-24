# GATE 2 — DIRECTOR POLICY RULINGS (decision register, part 2)

> **Run:** `SYNC_2026-12-24_cyber-pharma-field-learnings` · **Recorded by:** Claudy (Sync Engineer) · **Received:** 2026-12-24, after the Gate 2 report of 14:45 Asia/Dhaka
> **Status:** The Operator's words, recorded verbatim. **This is approval of policy decisions, NOT approval of the UPDATE MAP.** The run remains at Gate 2, awaiting the Chief Architect's review of the sensitive rows and the Director's explicit approval of the revised map.
> **Part 1 of the register:** `GATE1_APPROVAL_AND_RULINGS_2026-12-24.md` (rulings K-01 … K-12). Where a ruling below refines one of those, the later ruling governs, as the message itself says ("except where explicitly refined below").

## 1. The Operator's message, verbatim

```
DIRECTOR RULING — GATE 2 CONSOLIDATED DECISIONS
PROJECT: Factory Doctrine Synchronization
CAMPAIGN: SYNC_2026-12-24_cyber-pharma-field-learnings

Claudy,

The Director and Chief Architect have reviewed your
Gate 2 executive report.

The following decisions are authoritative for the
current campaign.

Incorporate all rulings into the existing UPDATE MAP
in one coordinated assignment.

Do not restart discovery.
Do not repeat completed analysis unnecessarily.
Do not introduce additional approval checkpoints
beyond those required by the governing skill.

This is approval of the policy decisions below,
NOT final approval of the revised UPDATE MAP.

==================================================
1. PREVIOUS DIRECTOR RULINGS
==================================================

Preserve all previously approved Gate 1 rulings
except where explicitly refined below.

Preserve the LARGE campaign route and independent
QA requirement.

Preserve the approved intake snapshot, external
reference inventory and supplemental evidence.

External ZIP packages and extracted reference
payloads remain outside Git.

Preserve _INBOX/.gitkeep permanently.

The 10x Lab remains standalone.

==================================================
2. K-13 — QA CREDENTIAL STORAGE
==================================================

REJECT the proposed relocation of the established
QA credential file outside the project.

Retain the established .env.qa.local convention
inside the local application project.

Requirements:

- Explicitly excluded from Git.
- Dedicated QA credentials only.
- Approved QA Executor may use these credentials
  during authorized testing.
- Never commit credential values.
- Never expose credentials in logs, screenshots,
  evidence packages, reports or handoffs.
- Never use production credentials as QA fixtures.

Preserve the existing locked doctrine accordingly.

==================================================
3. K-14 — GIT AUTHORITY
==================================================

APPROVED WITH EXPLICIT BOUNDARIES.

There are two distinct Git authority models.

A. FACTORY APPLICATION ENGINEERING

Engineers and QA Executors may:

- Perform read-only Git inspection.
- Recommend branch operations.
- Recommend staging and commit boundaries.
- Recommend commit messages.
- Supply copy/paste Git commands to the Director.

They must NOT mutate the real application repository.

The Director retains exclusive authority over:

- Branch creation and switching.
- Staging.
- Commits.
- Pushes.
- Merges.
- Rebases.
- Resets.
- Other Git mutations.

B. FACTORY DOCUMENTATION HUB SYNCHRONIZATION

The existing Doc Sync exception remains authorized.

The designated Sync Engineer may perform the Git
operations authorized by the governing sync skill,
including branch preparation, staging, commits
and approved branch publication.

Publication remains subject to Gate 4 approval.

The Director exclusively creates the GitHub PR
and performs the merge.

No agent pushes directly to main.

This exception must never be generalized to
application engineering or QA execution.

==================================================
4. K-15 — ALTERNATIVE DEPLOYMENT PROCEDURE
==================================================

APPROVED WITH SAFEGUARDS.

Permit both the existing deployment procedure
and an alternative procedure allowing the exact
certified commits to be deployed before completing
the permitted post-deployment records.

Mandatory conditions:

- Exact QA-certified deployment candidate.
- Required pre-deployment approvals remain mandatory.
- Director retains deployment authorization.
- Required pre-deployment checks remain mandatory.
- Deployment identity and target are established
  before deployment.
- Traceability is preserved throughout.
- Outstanding deployment records are completed
  immediately after deployment.
- No release is declared fully closed until its
  required records are complete.

This is flexibility in record-completion timing,
not permission to bypass QA, release controls,
security requirements or Director authority.

Show precisely how this reconciles with RUL-03
and RUL-10 in the revised map.

==================================================
5. K-16 — SIGN-IN LINK REDEMPTION
==================================================

Accept the recommendation to preserve the dated
field observation and explicitly identify the
conflict with the existing Auth Manual example.

Park the conflicting implementation route for
appropriate separate resolution.

Do not silently introduce contradictory universal
authentication requirements.

==================================================
6. K-17 — GIT COMMAND REHEARSAL
==================================================

APPROVED.

Engineers may rehearse and verify proposed Git
commands in disposable, isolated clones.

Such rehearsals must not mutate the real application
repository or its remotes.

Real application repository Git mutations remain
Director-only.

==================================================
7. K-18 — QAM TEMPLATE SET
==================================================

APPROVED IN PRINCIPLE.

Proceed with the proposed QAM template set v0.4.

Archive the preceding v0.3 set according to doctrine.

Ensure accurate authority and review labels.

Director approval must not be represented as
independent QA Lead acceptance.

Do not claim QA Lead review until that review
actually occurs.

Include the additional regression requirements
specified later in this ruling within the same
coordinated template revision.

Reconcile the final template count, version,
manifest and archive records.

==================================================
8. K-19 — SIX DELETED SESSION FILES
==================================================

CONFIRMED BY DIRECTOR.

The deletion of the six historical session files
from the repository root was intentional.

Do not restore them.

Authorize one separate, clearly identified
housekeeping commit covering only those exact
six deletions.

Include it within the authorized publication
workflow without introducing an unauthorized
additional push or direct main mutation.

Preserve all unrelated historical records.

==================================================
9. K-20 — DEPLOYMENT SECTION 5.5
==================================================

Approve the proposed section as Director-ruled,
subject to the safeguards in K-15 and final
sensitive-row wording review.

==================================================
10. K-21 — PROTOTYPING METHODOLOGY
==================================================

APPROVED.

A prototype is not a standard implementation module.

No full QAM.
No Gate Q.
No Gate D.

Retain lightweight but explicit contract-based
verification, including:

- Defined experimental objective.
- Frozen contract.
- Success and failure criteria.
- Appropriate isolation.
- Authorized data and execution boundaries.
- Verification evidence.
- Results and disposition.
- Transfer into subsequent engineering when relevant.

QA Lead drafts the contract.
Architect freezes the contract.
QA Executor participates when required.

Preserve applicable live-operation and data-release
controls independently of the lightweight QA model.

Proceed with one consolidated canonical
PROTOTYPING_PLAYBOOK, version 1.0 Active.

==================================================
11. K-22 — STAGE 0 TERMINOLOGY
==================================================

APPROVED AS RECOMMENDED.

Retain the terminology with sufficient clarification
to distinguish it from existing recon terminology.

Drop the contradictory instruction.

Preserve the Engineer stop-and-ask requirement.

==================================================
12. K-23 — SEAT TERMINOLOGY
==================================================

APPROVED AS RECOMMENDED.

Use Operator where required by the existing
QA_PLAYBOOK terminology.

Maintain consistent seat definitions across
the doctrine corpus.

==================================================
13. SA-1 — MANDATORY DIRECTOR WALKTHROUGH
==================================================

APPROVED.

Implement DC-001 as a mandatory human Director
walkthrough within the applicable Q2 workflow
for every future QAM.

Technical verification alone does not constitute
business validation.

Include:

- QA-prepared walkthrough instructions.
- Expected results.
- Actual Director observations.
- Findings classification.
- Repair and retest routing.
- Recorded Director disposition.
- Appropriate evidence and closeout requirements.

Ensure the walkthrough occurs before final
certification and closure under the applicable
QAM methodology.

Preserve existing distinctions between Gate Q
and Gate D.

==================================================
14. SA-2 — MANDATORY REGRESSION COVERAGE
==================================================

DIRECTOR OVERRIDE: DO NOT DEFER THE REQUIREMENT.

Regression verification is mandatory within
every future QAM.

Include the regression methodology and standardized
templates in THIS documentation synchronization
campaign.

Do not create a separate standalone Regression
Playbook or separate implementation project.

Use the existing QA_PLAYBOOK regression doctrine
and TESTING_PLAYBOOK as the governing foundation.

Verify the current canonical section references
before proposing any changes.

The QAM_PLAYBOOK must operationalize that doctrine.

Every QAM must contain a dedicated regression
component.

Proposed standard structure:

QAM/
    REGRESSION/
        REGRESSION_PLAN.md
        REGRESSION_MATRIX.md
        REGRESSION_RESULTS.md

If existing canonical QAM conventions already
provide equivalent artifacts, consolidate or
extend them rather than creating duplication.

Present the final proposed structure and rationale
in the revised UPDATE MAP.

A. REGRESSION_PLAN.md

Must define:

- Existing functionality requiring preservation.
- Impacted systems and dependencies.
- Critical workflows.
- Existing automated test suites.
- Required manual regression checks.
- Relevant historical defects.
- Test environment and prerequisites.
- Execution responsibilities.
- Required coverage and justified exclusions.

B. REGRESSION_MATRIX.md

Must provide traceable coverage including:

- Regression identifier.
- Existing feature or workflow.
- Risk and impact.
- Test method.
- Expected result.
- Associated automated test or manual procedure.
- Evidence reference.
- Status and disposition.

C. REGRESSION_RESULTS.md

Must record:

- Verified candidate identity.
- Execution environment.
- Test execution results.
- Pass, fail, blocked and skipped counts.
- Manual verification outcomes.
- Pre-existing failures with supporting proof.
- Newly introduced regressions.
- Repairs and retest outcomes.
- Evidence locations.
- Final regression disposition.

MANDATORY REGRESSION PRINCIPLES:

- New functionality must work.
- Existing functionality must remain protected.
- Run all applicable required existing test suites.
- Protect critical workflows even where the immediate
  change appears unrelated.
- Include cross-application regression where relevant.
- Preserve regression protection for previously
  confirmed defects whenever practical.
- Add durable regression tests for newly discovered
  defects whenever practical.
- Never weaken assertions merely to obtain a pass.
- Never silently remove or skip failing tests.
- Separate proven pre-existing failures from
  newly introduced regressions.
- Unavailable coverage must be disclosed.
- An empty regression matrix is not evidence of
  successful regression testing.
- A new project with no existing suite must still
  document its baseline and applicable coverage.

The application owns its durable automated tests.

The QAM owns the regression plan, coverage mapping,
execution evidence and certification disposition.

Do not duplicate the application's entire automated
test suite inside each QAM.

Regression coverage must compound as the application
grows across successive modules.

Required regression must be completed before Gate Q.

New unresolved regressions affecting required
behavior block certification.

Ensure appropriate cross-references and consistency
across QAM, QA, Testing, Engineering, Architecture,
Handoff and other genuinely impacted doctrine.

Include template creation, archive handling,
MANIFEST and CHANGELOG implications in this map.

If DC-002 contains additional requirements, reconcile
them explicitly with this ruling.

==================================================
15. STANDING QA EXECUTOR AUTHORITY
==================================================

APPROVED WITH STRICT BOUNDARIES.

Within an existing authorized QA campaign,
the QA Executor may autonomously:

- Retest accepted defects following repairs.
- Run required regression suites.
- Execute approved automated and manual checks.
- Run approved Playwright tests.
- Restart the isolated QA runtime.
- Use approved QA credentials.
- Collect and organize QA evidence.

Repeated Director authorization is unnecessary
for these previously approved activities within
their original scope and operating limits.

Standing authority does NOT permit:

- Application implementation changes.
- Unauthorized application repository Git mutations.
- Expansion of the approved test scope.
- Production access.
- New external side effects.
- Unapproved financial transactions.
- Changes to Director or Engineer runtimes.
- Bypassing credential or data restrictions.
- Overriding explicit stop conditions.
- Self-certification or QA Lead adjudication.

Standing authority expires with the campaign
or earlier explicit revocation.

==================================================
16. POST-CERTIFICATION CHANGE EXCEPTIONS
==================================================

APPROVED WITH STRICT LIMITATIONS.

Permit a narrow exception for genuinely cosmetic,
non-functional changes after QA certification.

Examples:

- Typographical corrections.
- Purely presentational adjustments.
- Non-functional documentation corrections.

Requirements:

- Exact change identified and recorded.
- Impact assessment confirms non-functional scope.
- Appropriate targeted verification completed.
- Accessibility, usability and layout implications
  considered where applicable.
- Explicit written Director acceptance.
- Original certified candidate remains identifiable.
- Subsequent candidate and permitted difference
  are recorded accurately.

Do not represent an uncertified successor as
the original QA-certified candidate.

Functional changes require appropriate QA retesting
and an updated certification disposition.

This includes changes affecting:

- Business logic.
- Authentication and authorization.
- Payments.
- Data handling.
- Database behavior.
- Infrastructure.
- Security.
- Functional UI behavior.
- Configuration affecting runtime behavior.

No broad Director waiver permitting arbitrary
functional changes to bypass QA.

A small cosmetic correction must not automatically
trigger an entire new QA campaign.

Apply proportional verification.

==================================================
17. REQUIRED ARCHITECT REVIEW —
ALL EIGHT SENSITIVE ROWS
==================================================

Before final Gate 2 approval, the Chief Architect,
Jarvis, requires review of all eight sensitive
authority or high-risk rows identified in
section K of the UPDATE MAP.

Produce one self-contained review document:

JARVIS_GATE2_SENSITIVE_ROWS_REVIEW.md

For EACH of the eight rows provide:

1. Original map row ID.
2. Responsible canonical document and section.
3. Exact existing governing wording.
4. Exact originally proposed wording.
5. Exact revised wording following these rulings.
6. What changes in practical terms.
7. Existing authority versus proposed authority.
8. Trigger conditions and limitations.
9. Relevant conflicts with existing doctrine.
10. Supporting evidence and source references.
11. Your recommendation.
12. Any unresolved decision requiring the Director.

Include all eight original rows even if one has
subsequently been removed or superseded.

Identify any additional sensitive rows introduced
by this revision separately.

Include sufficient existing context to evaluate
each proposal without requiring access to the
entire repository.

Also include the proposed regression doctrine
and the complete contents of the three proposed
regression templates or their equivalents.

==================================================
18. DELIVERY PACKAGE
==================================================

Deliver one consolidated ZIP to the Director's
Windows Downloads folder:

FACTORY_DOC_SYNC_GATE2_JARVIS_REVIEW_20261224.zip

Include:

- JARVIS_GATE2_SENSITIVE_ROWS_REVIEW.md
- Revised UPDATE_MAP.md
- Revised UPDATE_MAP_WORDING/
- Revised PROPOSED_CONTENT/
- Complete proposed Prototyping Playbook
- Proposed QAM template revisions
- Complete regression template proposals
- Updated decision register
- Summary of changes from the previous map
- Supporting doctrine excerpts
- Validation and baseline results
- Updated REFERENCE_INDEX.md
- Updated OPERATOR_RECIPE_NOTES.md
- Package inventory and SHA-256 checksums

Exclude external reference payloads, credentials,
sensitive customer information and unrelated files.

==================================================
19. AI AUGMENTED RECIPE
==================================================

Continue recording reusable operator lessons.

Include:

- Original build packages versus executed modules.
- Temporary external reference directory.
- Before-and-after evidence comparison.
- Permanent reference inventory.
- Windows setup and troubleshooting.
- Regression requirements.
- Distinction between application Git authority
  and Doc Sync Git authority.
- Consolidated Director decisions.
- Independent QA handoffs.

All reusable agent prompts presented to the
Director must use fenced bash code blocks,
not text code blocks, for screen-reader compatibility.

==================================================
20. EXECUTION INSTRUCTIONS
==================================================

Complete this entire assignment autonomously
in one coordinated pass.

Update existing preparation artifacts rather than
creating unnecessary parallel documentation.

Reconcile all affected propagation rows, file counts,
archive plans, references and proposed wording.

Run all applicable preparation and validation checks.

Provide a concise executive report containing:

- Revised scope and document counts.
- Regression integration summary.
- Eight sensitive-row review status.
- Remaining genuine conflicts, if any.
- Exact Downloads package location.
- Exact next operator action.

Do not request approval for routine mechanical
decisions.

Do not start a new campaign.
Do not modify canonical doctrine yet.
Do not publish.
Do not initiate independent QA yet.

Remain at Gate 2 awaiting final Architect review
and explicit Director approval of the revised map.

Proceed now.
```

## 2. Register — every decision of this campaign in one table

| ID | Decision | Ruling | Where it is applied |
|---|---|---|---|
| K-01 | Two playbook candidates | Merge (Gate 1) | `PROPOSED_CONTENT/…/PROTOTYPING_PLAYBOOK.md` |
| K-02 / K-21 | Prototype verification | Not a standard implementation module; no full QAM, no Gate Q, no Gate D; explicit contract-based verification; QA Lead drafts, Architect freezes; live-operation and data-release controls preserved | Playbook §1, §3, §4; `D_PROTOTYPING_PLAYBOOK.md` §3 |
| K-03 | QA runtime | QA Executor owns the isolated QA runtime (Gate 1) | Row QAM-07; Row TPL-01c |
| K-04 | Repair routing | Default preserved; direct QA Lead routing only when explicitly activated (Gate 1) | Rows QAM-02, QAM-17, RRM-02 |
| K-05 | Instruction delivery | File is the record; full text also pasted unless the recipient opens the file (Gate 1) | Row QAM-04 |
| K-06 | Technical facts | Dated field notes (Gate 1) | STRIPE, AUTH, DATABASE, STATE, UI_UX rows |
| K-07 | Reusable method versus project detail | Filter applied; translations flagged (Gate 1) | every row |
| K-08 | Supersession | Only where evidence supports it; recency never overrides an explicit Director ruling (Gate 1) | Rows QAM-03, QAM-13, QAM-16, QAM-20, RRM-01 |
| K-09 | Python | Installed; baseline 0 findings (Gate 1) | `GATE1_APPROVAL_AND_RULINGS_2026-12-24.md` §3 |
| K-10 / K-19 | Six deleted session files | Deletion intentional; do not restore; one separate housekeeping commit covering only those six deletions, inside the publication workflow | Map §E, §N |
| K-11 | 10x Lab | Standalone (Gate 1; reconfirmed) | Map §J, XB-2026-12-24-01 |
| K-12 | Missing records | Searched; DC-001 and DC-002 found; unsupported items parked (Gate 1) | `REFERENCE_INDEX.md` Part B4 |
| K-13 | QA credential file location | **REJECTED.** `.env.qa.local` stays inside the local application project, excluded from Git, dedicated QA credentials only | D-16's location rule is NOT landed; Row QAM-18 withdrawn; Row QAM-19 gains one Director-ruled sentence |
| K-14 | Git authority | Two models: application engineering is Director-only for every mutation; the Hub Doc Sync exception stays, never generalized | New Row DEP-02; Claudy performs this run's Git work, publication after Gate 4 |
| K-15 | Alternative deployment procedure | Approved with eight mandatory conditions; record-completion timing only | Row QAM-23 (second paragraph); Row DEP-01; map §K reconciliation with RUL-03 and RUL-10 |
| K-16 | Sign-in link redemption | Field note kept with the conflict stated; route parked | Row AUTH-01; XB-2026-12-24-07 |
| K-17 | Git command rehearsal | Approved in disposable, isolated clones only | Row ENG-01 |
| K-18 | QAM template set | v0.4 approved in principle; v0.3 archived; labels accurate; regression templates in the same revision | `C_QAM_TEMPLATES.md`; `C_REGRESSION.md`; map §C |
| K-20 | Deployment §5.5 | Director-ruled, subject to K-15 safeguards and the sensitive-row review | Row DEP-01 |
| K-22 | "Stage 0" | Kept with a clarifier; contradictory instruction dropped; stop-and-ask preserved | Playbook §4 |
| K-23 | Seat word | "Operator" where `QA_PLAYBOOK` uses it | `C_QA_PLAYBOOK.md` |
| SA-1 | DC-001 | **APPROVED** — mandatory human Director walkthrough within Q2 for every future QAM | Row QAM-S1 (IN-2026-12-24-110); template rows TPL-11a, TPL-11b |
| SA-2 | DC-002 / regression | **DIRECTOR OVERRIDE — not deferred.** Mandatory regression in every future QAM; three templates under `QAM/REGRESSION/`; no separate playbook | `C_REGRESSION.md` (IN-2026-12-24-111); three new template files in `PROPOSED_CONTENT/` |
| §15 | Standing QA Executor authority | Approved with strict boundaries (replaces the journal's wording) | Row QAM-17, second paragraph |
| §16 | Post-certification changes | Narrow cosmetic exception only; functional changes require retest and an updated certification disposition | Row QAM-23, first paragraph |
| §17 | Architect review | Required before final Gate 2 approval, all eight sensitive rows | `JARVIS_GATE2_SENSITIVE_ROWS_REVIEW.md` |
