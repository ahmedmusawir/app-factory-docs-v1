# Scope Amendment 01 — proposals found in the supplemental evidence (map §Q)

> Part of the UPDATE MAP for `SYNC_2026-12-24_cyber-pharma-field-learnings`. Authored by Claudy.
> **Standing after the Director's Gate 2 policy rulings (2026-12-24):** **SA-1 APPROVED** — Row QAM-S1 is now a proposed row, ID IN-2026-12-24-110. **SA-2: DIRECTOR OVERRIDE — NOT DEFERRED** — the regression requirement lands in this campaign; its rows are in `C_REGRESSION.md`, ID IN-2026-12-24-111. The text below is the record of what was presented, with QAM-S1 revised as ruled.
> **Standing when first presented:** PRESENTED FOR APPROVAL. Nothing in this file was adopted without the Director's ruling. Operator instruction, 2026-12-24: "Any newly discovered policy proposals must be presented for approval, not silently adopted."
> **Why it is one amendment inside the Gate 2 package and not a separate stop:** the supplemental evidence did not change the approved scope materially. No approved intake item was invalidated (of 63 entries checked against executed records, none is wholly contradicted); no document joined or left the touch list because of it; the route is unchanged. It produced two proposals that approved entries point at, and corrections to the wording of rows already in scope. The corrections are in the rows themselves and listed in `REFERENCE_INDEX.md` Part B3. The two proposals are below. If the Operator judges this material, saying so at Gate 2 returns the run to a scope decision with nothing lost.

## SA-1 — DC-001: a mandatory, risk-based human walkthrough inside Q2

| Field | Value |
|---|---|
| Proposed ID | IN-2026-12-24-110 (minted only if approved) |
| Source | Supplemental reference, not approved intake: the Architect's `CYPH_ABM007_FINAL_CAMPAIGN_JOURNAL.md`, version 0.5, opened 24 November 2026 — SHA-256 `377186b4405f7b9036aac6183d6b5606adb6d10bdee4e14e1b502aa0535996e0` (`REFERENCE_INDEX.md` Part B4). Read directly by the Engineer. |
| Authority recorded in the source | "Status: **Director-approved operating requirement; current-module QAM amendment and Factory doctrine synchronization pending.**" and, for DC-001, "Status: **Approved requirement; proposed text prepared; central playbooks/templates not edited or synchronized.**" Scope: "ABM007_FINAL by this Director ruling; all future newly authored QAMs." Module ruling AM-17 (2026-11-24, Director): "human walkthrough inside Q2 before certification; one findings register and repair work order with affected retest; … fixture sign-in is not proof of real sign-in. … No shot is added". |
| What is and is not ruled | The REQUIREMENT is a recorded Director ruling. The paragraph of rule text is the Architect's "Proposed normative wording"; it is not recorded anywhere as Director-approved wording. |
| Why it is brought forward | Three approved intake entries build on it (D-11, QDB-08, QDC-18; QDC-02's second question assumes it). Two approved journals say "Keep it mandatory" and list "the central playbook sync for the walkthrough rule (DC-001)" as still open. The executed APBM-007B records show the cost of its absence: the day after a Gate Q certificate, a Director-and-Architect manual walkthrough found fifteen findings, one a payment defect that QA fixtures had masked. |
| Relation to live text | `QAM_PLAYBOOK.md:165` says "Declare required human checks beforehand and group independent ones near the end." DC-001 strengthens "available" into "mandatory and bounded". `_templates/QAM/QAM_RISK_REQUIREMENTS.md:31` (SR-10, locked) says human checks are "declared beforehand, grouped near the end where independent, and counted" — DC-001 does not contradict it. `QAM_PLAYBOOK.md:23` says two-shot QA "does not mean two messages"; AM-17 confirms "No shot is added". |
| **Recommendation** | **APPROVE**, as one paragraph in `QAM_PLAYBOOK.md` §10, in the Architect's proposed wording, with one translation. |

### Row QAM-S1 — §10: a mandatory human Director walkthrough within Q2 (APPROVED, ruling SA-1; IN-2026-12-24-110)

- **Placement:** `03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md` L165, under `## 10. Shot 2 — Q2 continuous QA` — directly after L165 and BEFORE the block of Row QAM-14.
- **Anchor (exact, end of L165):** "never fake an unattended run. Count those touches accurately."
- **Operation:** INSERT-AFTER (one paragraph)

<<<BEGIN
**A human walkthrough is part of every QAM.** Every new QAM shall include a QA Lead-approved, risk-based human walkthrough within Q2 before product certification. The QA Lead shall bound the Director's effort, select checks requiring human judgment, and define actions, expected results, fixtures, permitted effects and sanitized evidence. Independent automated findings and human findings shall enter one adjudicated register and consolidated repair/retest cycle. Required human checks left incomplete shall remain BLOCKED or PENDING and shall not be represented as passed. The QA Lead retains certification authority. Gate D remains separately scoped verification of actual deployed revisions and external configuration. Automated fixture authentication shall not be represented as proof of the normal login, email or handoff paths. No shot is added. The walkthrough runs on QA-prepared instructions with expected results. Its record holds the Director's actual observations, the classification of each finding, its repair and retest routing, and the Director's recorded disposition. It is completed before final certification and closure. Technical verification alone does not constitute business validation.
END>>>

- **Span marking:** lead-in `E`. Sentences 1–7 REFERENCE-VERBATIM (the Architect's proposed normative wording for DC-001, unchanged). "No shot is added." REFERENCE-VERBATIM (ruling AM-17). The last four sentences are DIRECTOR-RULED (ruling SA-1), recast into sentences. The record itself is templated by Rows TPL-11a and TPL-11b (`C_REGRESSION.md`).
- **Translations flagged:** none needed; the wording is already seat-based and module-neutral.
- **Consequences if approved:** the QAM Version History row gains "§10 mandatory risk-based human walkthrough within Q2 [IN-2026-12-24-110]"; Row QAM-14 then reads as the handling pattern for it (its journal says so: "This entry is the handling pattern for whatever DC-001 selects. They fit together"); `QA_PLAYBOOK.md` Row QA-05's pointer already covers it. The locked standing requirement SR-10 is not edited; strengthening it belongs to the QA Lead's next adoption record (parked, XB-2026-12-24-06).
- **If declined:** nothing lands; the three approved entries still land as drafted, without the word "mandatory"; DC-001 stays parked as GAP-2026-12-24-01.

## SA-2 — DC-002: regression coverage named in every code-bearing QAM

| Field | Value |
|---|---|
| Proposed ID | IN-2026-12-24-111 (minted only if approved) |
| Source | Same journal, "Doctrine change register — DC-002", and the QA Lead's regression strategy recommendation of 24 November 2026, revision 3, in the same folder |
| Authority recorded in the source | Journal status line: "**Architect proposal recorded under Tony's planning instruction; Friday review and Director adoption of the final strategy pending. No central doctrine edits made.**" A later entry records the Director's agreement with the strategy for that product. The engineering assignment that would build the first maintained regression pack (REG-001) is recorded "Not started". |
| Proposed wording in the source (Architect) | "Every code-bearing module QAM shall identify applicable persistent core regression, change-specific regression and the required human walkthrough. Q1 shall map changes and dependency risks to coverage and record gaps, justified evidence reuse and exclusions for QA Lead approval. Q2 shall execute the approved coverage against the bound candidate and target, preserving failures and separate human evidence. Accepted defects shall receive an appropriate regression check or a documented reason for manual coverage. Required flaky or blocked tests shall not silently become passing evidence. Durable test assets, fixtures, credentials, provider effects and ownership shall be governed explicitly. Gate Q and deployed Gate D remain distinct." |
| What the approved intake says about it | ABM007 doctrine journal §4: "DC-002, regression strategy — Not advanced. No maintained regression pack exists yet (REG-001 is open). Each campaign rebuilt its own probes." |
| Relation to live text | `QA_PLAYBOOK.md` §19 (Regression Doctrine) already rules: "every confirmed defect earns regression protection when practical", "full required regression runs before Gate Q", "flaky tests are defects". `QAM_PLAYBOOK.md:141` already requires each plan to specify "regression scope". DC-002 mostly restates these; its new part is a persistent core pack, which does not exist yet. |
| **Director's ruling** | **OVERRIDE — DO NOT DEFER.** Implemented in `C_REGRESSION.md`. |
| Recommendation as first presented (superseded) | DEFER. It is a strategy adopted for one product and not yet practised: no pack exists, so no field result supports it. Landing it now would promote an untested method, which ruling K-07 and `RRM_PLAYBOOK.md` §13 ("Promote only supported lessons") argue against. Record it as deferred with its text preserved here; bring it back with field results after REG-001 runs. |
| If the Operator prefers to land it now | The paragraph above lands in `QAM_PLAYBOOK.md` §8 after L141, before Row QAM-08's list, REFERENCE-VERBATIM, with a pointer from `QA_PLAYBOOK.md` §19. The Engineer drafts those two rows as an amendment before Gate 3. |

## Not proposed: other candidate lessons in the supplemental evidence

About 190 candidate lessons and about forty decision points are listed by theme in `REFERENCE_INDEX.md` Part B5. None is proposed. They have no approved journal behind them, and several concern ABM / APBM pack method, which is outside the Factory DocSet (ruling K-11). They are preserved so a future journal can propose them with evidence.

Two unsubmitted journal series were also found and are likewise not proposed: the Architect's candidates DC-01 … DC-12 (12 November) and the Architect's 007B journal CJ-001 … CJ-031. If the Operator wants either in scope, it goes into `_INBOX/` and is classified at a Gate 1 for those items.
