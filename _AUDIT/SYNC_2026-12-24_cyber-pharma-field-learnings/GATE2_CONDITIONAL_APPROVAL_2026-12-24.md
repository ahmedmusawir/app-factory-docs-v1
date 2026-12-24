# Gate 2 conditional approval — the Director, with the Architect's review reply (2026-12-24)

> Recorded by Claudy, Sync Engineer seat. §1 is the Director's message word for word, extracted by script. §2 maps each item to where it is applied.

## 1. The message, verbatim

~~~~
DIRECTOR — GATE 2 CONDITIONAL APPROVAL
ARCHITECT REVIEW COMPLETED

Run: SYNC_2026-12-24_cyber-pharma-field-learnings

Jarvis has reviewed the revised UPDATE MAP package
and sensitive-row review document.

The Director approves the revised UPDATE MAP
subject to the exact amendments and interpretations
below.

All previous Director rulings remain in force.

==================================================
JARVIS — GATE 2 SENSITIVE ROWS REVIEW — REPLY
==================================================

Sensitive row 1 — QAM-17:
CONFIRM.

Standing authority applies within the approved
campaign and its existing operating boundaries.

Sensitive row 2 — QAM-23 first paragraph:
CONFIRM.

Cosmetic exceptions require documented verification
and explicit written Director acceptance.

Functional changes remain subject to QA retesting.

Sensitive row 3 — QAM-21 item 5:
AMEND using the proposed clarification:

"Move review ZIPs to a private archive outside the
repository, keeping receipts in the repository;
from then on the receipt is the record."

Verify successful archival before removing the
repository copy.

The Director controls the private archive.

Sensitive row 4 — QAM-15:
CONFIRM OPTION A with the template amendment.

Replace QAM_TEST_PLAN.md line 47 with:

"The STOP-* table in QAM_PLAYBOOK §11 applies.
Module-specific triggers, each named as an
instance of one of the eight stop types: <<…>>.
A product FAIL, of any severity, is recorded as
a finding and unaffected checks continue."

Explicit Director stop instructions and existing
authority, safety, privacy, evidence and effects
limits remain binding.

If an unclassified situation creates uncertainty
about authorized execution, stop the affected
activity and escalate rather than assuming permission.

Reconcile all corresponding wording.

Sensitive row 5 — QA-06 second paragraph:
CONFIRM.

Sensitive row 6 — QA-03:
CONFIRM.

Sensitive row 7:

SFP-01: AMEND.

Replace with:

"One lab per module is the default operating
practice. A lab is a working conversation or
workspace dedicated to one module. The lab
normally follows its module through closeout.
Preparation and execution of subsequent modules
belong in their respective labs unless the Director
authorizes another arrangement. Early requirements
and handoff information may be recorded without
prematurely initiating the next module."

This is an organizational default with Director
discretion, not an absolute restriction on
parallel engineering.

SFP-02: CONFIRM.

SFP-03: CONFIRM.

Sensitive row 8 — UIUX-01:
CONFIRM as dated field notes only.

==================================================
ADDITIONAL SENSITIVE ROWS
==================================================

Additional A — DEP-02:
CONFIRM.

Additional B — QAM-23 second paragraph:
CONFIRM.

Preserve exact deployment identity, all mandatory
pre-deployment controls and Director authority.

The cosmetic merge exception does not independently
authorize deployment of an uncertified product
under the certified-commit deployment procedure.

Additional C — QAM-S1:
CONFIRM.

Additional D — Regression doctrine and templates:
CONFIRM.

Mandatory regression is approved for every QAM.

Preserve all three regression templates and all
approved regression principles.

Required incomplete regression prevents Gate Q.

Additional E — ENG-01:
CONFIRM.

Additional F — QAM-02:
CONFIRM.

Additional G — Template authority label and
Prototyping Playbook section 1:
CONFIRM.

Ensure approval and installation labels accurately
reflect the actual lifecycle stage at publication.

==================================================
FIVE OPEN READINGS
==================================================

1. Standing authority and retest release:

No repeated Director release is required for
previously authorized retest activities.

Preserve RELEASED FOR Q4 as a QA Lead dispatch
and readiness state rather than a repeated
Director approval requirement.

Changed scope, new effects, new authority or
explicit stop conditions require appropriate
renewed authorization.

2. Cosmetic successor assessment:

The Engineer supplies the exact diff, impact
assessment and initial verification.

The QA Lead reviews the classification and
determines proportionate independent verification.

The QA Executor performs targeted checks where
applicable.

The Director provides final written acceptance.

No automatic full QA campaign is required.

3. Private archive:

Director-controlled private storage outside
the repository.

The actual storage location is project-specific.

Preserve durable receipts containing identifiers,
checksums, archive date and retrieval reference.

Do not hardcode a workstation-specific path into
universal doctrine.

4. Playwright terminology:

Use:

"approved browser tests, including Playwright
where applicable"

Preserve technology independence while recognizing
our established testing tool.

5. Deployment ruling identifiers:

Assign permanent, unique RUL identifiers following
the existing canonical numbering convention.

Retain the campaign K-14 and K-20 identifiers
as provenance references.

Do not overwrite or reuse existing ruling IDs.

==================================================
FINAL GATE 2 INSTRUCTION
==================================================

Apply these exact amendments to the preparation
artifacts.

Reconcile associated template rows, propagation
records, wording, counts, references and validation.

Run the applicable validation checks again against
the amended proposal.

If the amendments can be incorporated exactly
without introducing new material policy decisions,
freeze the resulting UPDATE MAP under this
conditional Director approval, provided the
governing skill permits that approval mechanism.

If the governing skill requires approval of the
exact final frozen revision, return its identifier,
checksum and concise amendment confirmation for
that final approval without repeating discovery.

Do not introduce unrelated improvements.

Preserve independent Gate 3 acceptance
specification requirements.

Prepare the complete Gate 3 QA Lead handoff,
including the approved map, permitted source
materials and exact fresh-session launch prompt.

Continue maintaining operator recipe notes.

Return a concise executive summary containing:

- Gate 2 status.
- Final map identity and checksum.
- Final document and template counts.
- Validation results.
- Confirmation of the approved amendments.
- Gate 3 QA Lead handoff location.

Do not begin canonical implementation.
Do not publish.
Do not merge.

Remain available for Gate 3 release.

Proceed.
~~~~

## 2. Where each item is applied

| Item | Outcome | Applied in |
|---|---|---|
| Sensitive row 1 (QAM-17) | Confirmed; wording settled by open readings 1 and 4 | Row QAM-17 |
| Sensitive row 2 (QAM-23, first paragraph) | Confirmed; seats named by open reading 2 | Row QAM-23 |
| Sensitive row 3 (QAM-21, item 5) | Amended; archival verified first; Director-controlled archive; receipt fields | Rows QAM-21, TPL-07b |
| Sensitive row 4 (QAM-15) | Option (a); template line replaced; two binding sentences added; line 161 reconciled | Rows QAM-15, QAM-15b (new), TPL-13 (new) |
| Sensitive rows 5, 6 | Confirmed | Rows QA-06, QA-03 — unchanged |
| Sensitive row 7 | SFP-01 replaced; SFP-02, SFP-03 confirmed | `C_SOFTWARE_FACTORY_PLAYBOOK.md` |
| Sensitive row 8 | Confirmed as dated field notes only | Row UIUX-01 — unchanged |
| Additional A, C, D, E, F, G | Confirmed | Unchanged |
| Additional B (QAM-23, second paragraph) | Confirmed; one limiting sentence added | Row QAM-23 |
| Open reading 1 (retest release) | `RELEASED FOR Q4` is a QA Lead dispatch and readiness state | Rows QAM-17, TPL-14a … TPL-14i (new) |
| Open reading 2 (cosmetic successor) | Four seats named | Row QAM-23 |
| Open reading 3 (private archive) | Director-controlled, project-specific, receipts named, no workstation path | Rows QAM-21, TPL-07b |
| Open reading 4 (Playwright) | "approved browser tests, including Playwright where applicable" | Row QAM-17 |
| Open reading 5 (ruling identifiers) | RUL-16 (campaign reference K-14) and RUL-17 (campaign reference K-20); highest existing was RUL-15 | Rows DEP-02, DEP-01 |

## 3. Why the map is not frozen on this message

The message permits a freeze "provided the governing skill permits that approval mechanism", and otherwise asks for the exact final revision to be returned "for that final approval". The skill requires the second path. `_SKILLS/factory-docs-update/CLAUDE.md` D15: "Any words Claudy adds … appear explicitly in the UPDATE MAP §C row, marked ENGINEER-PROPOSED, before Gate 2, where Tony approves or strikes them." `sync-engineer/SKILL.md`, Stop Gate 2: the approval covers "every ENGINEER-PROPOSED wording span". Reconciliation created such spans after the Director's message: Row QAM-15b, Rows TPL-14a to TPL-14i, the two assigned ruling numbers, and the revised set-level notes. They carry out the instruction and add no new policy, but the Director has not seen them.
