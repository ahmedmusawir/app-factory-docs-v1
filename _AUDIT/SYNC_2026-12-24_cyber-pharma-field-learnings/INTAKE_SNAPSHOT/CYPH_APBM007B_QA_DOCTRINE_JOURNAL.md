# Cyber Pharma — APBM-007B — QA doctrine journal

**Version:** 1.0 · **Date:** 24 December 2026 (Asia/Dhaka)
**Author:** the QA Lead (Friday) · **Requested by:** the Director (Tony)
**For:** the Factory doc-set intake and sift
**Covers:** the first APBM run on a production project, QA side: preparation and pack review (16 November), Q1 approval through certification, cleanup and release to closeout (17 to 18 November 2026)

---

## 1. What this is, and its limits

This journal holds only what should change in the Factory's own playbooks. The story of the campaign is in the companion file, `QA_CAMPAIGN_JOURNAL_APBM007B.md`.

- Every entry is a **candidate**. Nothing here amends a playbook. The sift and the Director decide.
- Each entry says where its evidence is and whether the Director already ruled on it during the campaign.
- Entry IDs (`QDB-nn`) are local to this file. The sift renumbers.
- This campaign came before `ABM007_FINAL`. Several entries in that campaign's doctrine journal (`CYPH_ABM007_FINAL_QA_DOCTRINE_JOURNAL.md`, IDs `QDC-nn`) grew out of what happened here. Where an entry overlaps one of those, it says so, so the sift can merge them. Where the two differ, the later wording should win unless the Director says otherwise.
- **Evidence limit.** I worked from the packages, returns and screenshots relayed to me. I verified every package index and read the governing files in each. I did not see the repositories, the databases or the payment provider's dashboard. Where a fact was only reported to me, the entry says so.

**Status words used below**

| Word | Meaning |
|---|---|
| RULED | The Director ruled this during the campaign. Proposed here for the Factory at large |
| PRACTISED | Done in the campaign and it worked. Not yet a written rule |
| PROPOSED | The QA Lead's proposal from a failure or a near miss |
| CONFLICT | Two statements or practices disagree. Needs a Director ruling at the sift |

---

## 2. The short list

If the sift takes only five things, take these.

1. **QDB-01** — Q2 is one shot. No Engineer, no repair and no held tests until the Executor records Q2 complete. The QA Lead broke this in two campaigns running, a day apart; the entry carries the guard.
2. **QDB-05** — The effects budget is sized from the scenario list, and every change to it walks every limit. Two budget stops, one of them overnight, came from not doing this.
3. **QDB-08** — Anything that needs the Director arrives as a prepared, guided task. The Executor prepares, the QA Lead walks him through it and delivers his answers.
4. **QDB-15** — A repair instruction orders a sweep for the same defect everywhere. Not doing this cost a whole extra round.
5. **QDB-10** — Any timer or deadline tested on a test clock also gets one case on real time.

---

## 3. Entries

### A. Phase discipline

#### QDB-01 — Q2 is one shot; nothing is repaired or held until it is complete

- **Status:** RULED (the Director enforced it on 13 November, 16 November and 17 November)
- **What happened:** At the first mid-run stop the Executor reported a real billing defect and a spent budget. The QA Lead issued a product-defect disposition, told the Executor to hold four tests "for the repaired candidate", and wrote a repair instruction that the Engineer started while Q2 was still running. The Director caught it within minutes. The Engineer was stopped with nothing committed and the Executor ran everything on the current build.
- **Proposed rule:** Before sending anything that names the Engineer, a repair, or a held test, the QA Lead checks the recorded state. If it is not Q2 complete, the only instructions allowed are: keep testing; record the finding; mark a dependent test "blocked by" that finding; resolve a genuine stop. Dispositions are written once, for all findings together, after the complete package. No Engineer prompt exists before that, not as a draft and not "in parallel".
- **Overlap:** `QDC-02` adds three written questions and a Director-authorized exception path. Merge the two; keep the three questions.
- **Touches:** `QAM_PLAYBOOK.md` sections 10 and 11; the QA Lead standing requirements.
- **Evidence:** `QA_CAMPAIGN_JOURNAL_APBM007B.md` section 1.1; `QA_LEAD_ADJUDICATION_APBM007B_Q2_a01_2026-11-17.md` (the premature ruling) and `QA_LEAD_ADJUDICATION_APBM007B_Q2_COMPLETE_2026-11-17.md` (the correct one, which supersedes its routing).

#### QDB-02 — A mid-run stop package gets an answer to the stop, not an adjudication

- **Status:** PROPOSED
- **What happened:** The first stop package asked the QA Lead to adjudicate a finding "before dependent tests". Answering that request is what opened the door to QDB-01's mistake. The real stop was the budget.
- **Proposed rule:** A stop record names one stop type and the one thing needed to resume. The QA Lead's reply resolves that and nothing else. Findings in a partial package are acknowledged as received, not classified.
- **Touches:** `QAM_PLAYBOOK.md` section 11; the stop-record template.
- **Evidence:** campaign journal section 4.7; stop review package 01.

#### QDB-03 — Standing authority for the Executor during a retest

- **Status:** RULED (18 November, for the rest of that retest; reused in the next round)
- **What happened:** A retest stopped twice in one morning: once on a missed budget limit, once because two QA test passwords had landed in debug files with loose permissions. The Director's instruction was to finish and not stop for housekeeping. The QA Lead issued a standing authority. The Executor used it once and did not stop again.
- **Proposed rule:** At release of a retest the QA Lead may grant, with the Director's approval: (a) QA-instrument and file-hygiene problems on QA-only test material are fixed, recorded and reported at the end; (b) any sandbox effects limit may be raised once by up to half its value, recorded with before, after and why. Hard lines that still stop the run: any real-money effect; any write outside the scratch database and the provider sandbox; any change to product code, the candidate or the contract; a secret that is not QA-only test material leaving the machine; evidence that cannot be saved with integrity; no sign-in at all.
- **Touches:** `QAM_PLAYBOOK.md` sections 10 and 11.
- **Evidence:** campaign journal section 11; Q4/01 package, budget reconciliation (one self-raised limit, ten percent).

#### QDB-04 — After Q1 the QA Lead instructs both seats directly

- **Status:** RULED (17 November)
- **What happened:** The Director removed the Architect from the loop once Q1 was approved, then had the QA Lead write the bounded repair instructions for the Engineer as well. Two repair rounds ran this way with no lost answers.
- **Proposed rule:** Record this as an allowed operating mode, with its limits. The QA Lead states required behaviour and bounds, never the code. The Engineer lists every changed file. The Executor reads the full diff against that list before retesting. A question about what the product should do, as opposed to a defect against the written contract, still goes to the Director, who may recall the Architect.
- **Disclosed trade-off:** the QA Lead scopes a repair and later certifies it. Independence rests on the Executor's retest and the diff check.
- **Overlap:** `QDC-19` records the same mode from the next campaign. Merge.
- **Touches:** `QAM_PLAYBOOK.md` section 3; `RRM_PLAYBOOK.md` sections 2 and 9; the findings template, section 3.2 (chain of authority).
- **Evidence:** `DIRECTOR_RULING_APBM007B_QA_LEAD_ROUTES_REPAIRS_2026-11-17.md`.

### B. What the Q1 plan must settle

#### QDB-05 — Size the effects budget from the scenario list, and walk every limit at every change

- **Status:** PROPOSED. Two stops in one campaign.
- **What happened:** The Executor proposed 80 provider changes and the QA Lead recommended approval. Sixty were spent at about a third of the live plan. Later, the retest budget raised five limits and missed the cap on payment attempts. The Executor found it on its dry run after the Director had gone offline, and the run sat overnight.
- **Proposed rule:**
  1. The plan estimates each limit from the count of live scenarios, doubles it, and reserves cleanup separately.
  2. Every budget amendment lists every limit in the envelope with used, remaining and needed, including the campaign time window. For this campaign the list was: provider changes, payment attempts, simulated amount, customers and subscriptions, test clocks, refunds, emails, sign-ins, identity attempts, unique identities, read requests, scratch-database cycles, campaign window.
  3. The retest budget is requested at adjudication, not at release.
  4. Before the Director leaves, the Executor dry-runs the whole remaining plan against every limit and reports.
- **Touches:** `QAM_PLAYBOOK.md` sections 8 and 9; the test-plan template (effects envelope); the approval template.
- **Evidence:** campaign journal sections 4.3 and 10; stop review packages 01 and 03.

#### QDB-06 — The plan says who owns the QA runtime, and why

- **Status:** CONFLICT. Needs a Director ruling.
- **What happened:** The QA Lead's release prescribed separate QA servers on their own ports. The Director already had both apps running and asked why. The Lead withdrew the ports, then had to reinstate them once it was clear the Director's apps point at the development database, where QA must not write. The same day the Director said two things: that QA should use his running apps and listener, and, a few messages later, that the Executor should start and own everything if it can. The run and both later rounds used an Executor-owned runtime, and the next campaign did the same.
- **Proposed rule, for the Director to confirm or replace:** The Q1 plan states in plain words: the Executor owns the whole QA runtime (its own production builds on its own ports, its own event listener, all against the scratch database); the Director's apps stay up and untouched; the Director's listener stays off during live testing, because two listeners on one sandbox copy test payments onto his development app. One sentence of why goes with it: QA certifies the code, not a database.
- **Also:** runtime commands come from the Executor, who has the real tool in front of it. A command the QA Lead gave the Director failed on his tool version.
- **Overlap:** `QDC-03` (real sign-in at the exact addresses) and `QDC-18` (a separate stack for the walkthrough).
- **Touches:** `QAM_PLAYBOOK.md` section 8; the preflight template; the runtime-mode rule.
- **Evidence:** campaign journal sections 4.1 and 4.2.

#### QDB-07 — The QA cast is real from Q1

- **Status:** PRACTISED
- **What happened:** The first cast offered was an old development cast with addresses that cannot receive mail and do not exist on the scratch database. What worked: one real mailbox with a plus-alias per role, each alias named for its role. The Director could identify every email from its "To" line.
- **Proposed rule:** The Q1 plan names the cast by role and requires real, readable addresses wherever mail is part of what is tested. The role-to-alias table is shown to the Director on his own screen at setup and never enters a package. The Executor generates its own passwords and keeps them private.
- **Touches:** `QAM_PLAYBOOK.md` sections 8 and 12; the test-identities template.
- **Evidence:** campaign journal sections 3.2 and 4.5.

#### QDB-08 — A Director session is a prepared, guided task

- **Status:** RULED (the Director asked that his interventions be handled this way)
- **What happened:** The first request was "fill the private form" with three field names. The Director did not know which mailbox, which emails or what to do, and about 35 minutes went before any observation was made. The pattern that then worked took him about half an hour.
- **Proposed rule:**
  1. The instruction sheet is a deliverable of the Q1 plan: which mailbox, the "To" alias per role, send time in the Director's time zone, subject line, what a correct message contains, the path to a gallery of real screens, and one command for a question-and-answer helper. No links and no passwords in it.
  2. The Executor sends fresh sign-in links immediately before the session. Links expire in about an hour.
  3. Links are copied, never clicked. Each works once.
  4. The QA Lead walks the Director through it one part at a time, confirms each screenshot against the expected values, and compiles his answers into one message for the Executor. The Director never edits a data file.
  5. Questions are yes or no with an optional note. "No" is a valid answer and becomes a finding.
  6. Gallery screenshots are taken without keyboard focus. One taken with focus on a skip link looked like a broken header and had to be checked on three browsers.
  7. The plan states how many Director touches are expected and when.
- **Relation to DC-001:** DC-001 (24 November) later moved the Director's walkthrough inside Q2 and gave it a risk-based scope. This entry is the handling pattern for whatever DC-001 selects. They fit together.
- **Touches:** `QAM_PLAYBOOK.md` section 10 (human checks); the human-check template.
- **Evidence:** campaign journal section 3; the Executor's instruction sheet of 17 November.

#### QDB-09 — An optional Director step is announced with a time, or left out

- **Status:** PROPOSED
- **What happened:** The last retest ended with an optional live buyer payment that needed one copied link. The Executor waited six minutes and recorded it as not run. The Director had not been told it was coming. The gap became one of the accepted risks on the certificate.
- **Proposed rule:** A step that needs the Director during a run is either announced to him by the QA Lead before the run, with roughly when, or it is not planned.
- **Touches:** `QAM_PLAYBOOK.md` section 10.
- **Evidence:** campaign journal section 11; certificate, known risk 3.

#### QDB-10 — Timers and deadlines get a real-time case as well as a test-clock case

- **Status:** PRACTISED in the retest. PROPOSED as a plan rule.
- **What happened:** Two High findings appeared only under the provider's test clock: the application and the database were using different clocks to decide a payment deadline. For a day nobody could say whether real customers were affected. The repair proved they were, on two cases. The retest then ran every deadline case twice, once on the test clock and once on real time with real waits, 14 of 14.
- **Proposed rule:** Where a plan tests a timer, deadline or grace period with a simulated clock, it includes at least one case with no simulated clock, so a test-clock effect can be told from a real defect on the first pass. The acceptance contract names which clock is authoritative for each deadline.
- **Touches:** `QAM_PLAYBOOK.md` section 8; the test-plan template; `STRIPE_SUBSCRIPTIONS_PLAYBOOK.md`, testing section; pack authoring (clock contract).
- **Evidence:** findings F-Q2-001 and F-Q2-004; the Engineer's round 1 return (real-time table); Q4/01 package.

#### QDB-11 — QA computes expected money values itself, before the test

- **Status:** PRACTISED
- **What happened:** The first plan restated the acceptance text. An amendment required the Executor to write the expected cents for each money case beforehand, from the provider's period timestamps and the contract formula, without calling the application's own helper. Amounts then matched to the cent, and the method caught nothing only because the formula was right.
- **Proposed rule:** Any test that asserts an amount records an independently derived expected value before execution, with its inputs.
- **Touches:** `QAM_PLAYBOOK.md` section 8; the evidence-matrix template.
- **Evidence:** Q1 decision, amendment QL-03; Q2 package, money expectations file.

#### QDB-12 — Real automatic event delivery is tested in QA, and every result names its delivery lane

- **Status:** PRACTISED
- **What happened:** Engineering had proven event handling only by hand-delivering signed events. Automatic delivery was untested at handoff. QA ran the main journeys on events forwarded by the provider's local listener, with one outage and redelivery and one duplicate. That is how the late-payment defect was found. Even so, the local listener missed one event in ten in the last round, and the provider's own retry cannot be proven locally.
- **Proposed rule:** The plan runs each provider-driven journey on automatically delivered events at least once. Hand-delivered signed events are for forged and negative cases only. Every result states which lane produced it. The provider's native retry on a permanent address is assigned to deployed verification by name.
- **Overlap:** `QDC-17` (decide where provider journeys run when the contract is written).
- **Touches:** `QAM_PLAYBOOK.md` section 8; `STRIPE_SUBSCRIPTIONS_PLAYBOOK.md`; the engineering handoff template (state plainly what delivery was and was not tested).
- **Evidence:** Q1 decision, amendment QL-04; Q4/02 package, missed-event record.

#### QDB-13 — Frozen contract files and the rulings log are fingerprinted separately

- **Status:** PROPOSED
- **What happened:** Preflight found twelve contract files that did not match the manifest. Ten differed only in a status header the Engineer had edited after release. Two also carried Director rulings appended during the build, which is what a rulings log is for. The QA Lead had predicted "header only" for all twelve before the check ran; the Executor correctly refused to clear the two.
- **Proposed rule:**
  1. Status lines are not kept inside frozen contract files. If they must be, the manifest fingerprints the body without them.
  2. Append-only logs (rulings, effects amendments) are fingerprinted as "frozen up to this line", so later appended entries are expected and visible.
  3. Changes to a frozen file's header belong to the pack's owner, not the Engineer.
  4. The QA Lead does not state a conclusion before the check that would establish it has run.
- **Overlap:** `QDC-01` (state where each fact was read).
- **Touches:** the pack manifest template; `APBM_PLAYBOOK.md` freeze step; `QAM_PLAYBOOK.md` section 8.
- **Evidence:** `QA_LEAD_ADJUDICATION_APBM007B_Q1_a01_2026-11-17.md`.

#### QDB-14 — The QA Lead's decision files enter the repository when they are issued

- **Status:** PROPOSED
- **What happened:** Every QA Lead decision lived in the chat and the project documents. The Executor recorded each as a "supplied reference" and at the end could not transcribe the certificate, because it never had the file. Closeout needed a catch-up step.
- **Proposed rule:** Each QA Lead decision is a file with a fingerprint. The Executor imports it into the module's QA handoff folder by fingerprint at the moment it is issued, and the record cites the file, not the chat.
- **Overlap:** `QDC-04` (orders travel as files with a one-line start). Merge.
- **Touches:** `QAM_PLAYBOOK.md` sections 6 and 13; `HANDOFF_PACKAGE_PLAYBOOK.md`.
- **Evidence:** campaign journal section 12; cleanup package, exception 5.

### C. Repairs

#### QDB-15 — A repair instruction orders a sweep for the same defect

- **Status:** PROPOSED
- **What happened:** Round 1 fixed a form that lost text typed before the page finished loading. The retest found the same defect on three sibling sign-in forms, which cost a second round. The QA Lead's round 2 scope was again too narrow and left out a fourth form on the paid flow; it needed an extension before commit.
- **Proposed rule:** When a repair fixes a pattern in one component, the instruction orders the Engineer to search both applications for the same pattern and says what to do with each hit: fix those in a named class, list the rest unchanged.
- **Touches:** `RRM_PLAYBOOK.md` section 9; the bounded-repair instruction template.
- **Evidence:** findings F-Q2-002 and F-Q4-001; the Engineer's round 2 return ("found with the same pattern, not changed").

#### QDB-16 — Bounds are by area, and the Engineer stops and asks at the edge

- **Status:** PRACTISED
- **What happened:** The QA Lead had no source, so bounds were written by area and behaviour, with a forbidden list. Twice the Engineer reached the edge, stopped, and asked with a recommended option. The Director approved each in one step. Nothing outside the bounds was changed.
- **Proposed rule:** A bounded repair instruction carries: allowed areas, forbidden areas, "if a correct fix needs anything outside, stop and say what and why", required checks, and a required return of every file changed. The Engineer's stop offers options with a recommendation.
- **Touches:** `RRM_PLAYBOOK.md` section 9; `ENGINEER_PLAYBOOK.md`.
- **Evidence:** both repair instructions in the QA Lead adjudications of 17 and 18 November; the Engineer's two stop screens.

#### QDB-17 — A repair return says how the old code behaved outside the test instrument

- **Status:** PRACTISED
- **What happened:** The repair instruction required a plain statement, with evidence, of how the old code behaved on real time. The answer changed the meaning of the finding: two cases were wrong for real customers.
- **Proposed rule:** Where a defect was found through a test instrument (a simulated clock, a delayed script, a forged event), the repair return states what the unrepaired code does without it.
- **Touches:** `RRM_PLAYBOOK.md` section 9; the manifest amendment template.
- **Evidence:** the Engineer's round 1 return.

#### QDB-18 — Repair without touching QA's environment; the Executor applies a new migration at retest entry

- **Status:** PRACTISED
- **What happened:** The Engineer proved repairs on a local database and at unit level, with no writes to the scratch database and no sandbox effects. The Executor applied the one new migration to the scratch database at retest entry and took a digest of the retained fixtures before and after.
- **Proposed rule:** State this split in the repair protocol. The Engineer delivers a migration ready to apply. The Executor applies it forward at retest entry and proves retained fixtures unchanged.
- **Touches:** `RRM_PLAYBOOK.md` section 9; `QAM_PLAYBOOK.md` section 11.
- **Evidence:** Q4 binding of 17 November; Q4/01 entry evidence.

### D. Verdict, cleanup and measurement

#### QDB-19 — When only non-core defects remain, the Director is given a clear choice

- **Status:** PRACTISED, twice
- **What happened:** After the first retest every money, access and data rule passed and screen defects remained. The QA Lead set out two options with a recommendation: one more bounded round, or certify with the defects as accepted risks. The Director chose the round. After the second retest the same form produced a certificate with six numbered risks, each accepted in writing, and a separate list of limitations.
- **Proposed rule:** The certificate separates three things: known risks that need the Director's acceptance, numbered; standing limitations that are not risks of this build; and backlog. Acceptance is recorded in the Director's own words with anything he excludes.
- **Touches:** `QAM_PLAYBOOK.md` section 14; the certification template.
- **Evidence:** `QAM_CERTIFICATION_APBM-007B_2026-11-18.md`; `DIRECTOR_ACCEPTANCE_APBM007B_GATE_Q_KNOWN_RISKS_2026-11-18.md`.

#### QDB-20 — Every provider object QA creates carries the run marker, so cleanup can remove it

- **Status:** PROPOSED
- **What happened:** Cleanup cancelled every marked subscription. Six test customers and three test clocks stayed, because deleting them would also remove card records that were not marked, and one clock had no marker. Two older objects carried the previous campaign's marker.
- **Proposed rule:** The Executor marks every provider object at creation, including payment methods and clocks, with the run identifier. The cleanup report lists residue by object type with the reason. Ownership is never inferred from a general tag.
- **Touches:** `QAM_PLAYBOOK.md` section 14; the cleanup-report template.
- **Evidence:** cleanup package, remote execution and verification records.

#### QDB-21 — Debug artifacts are private from creation

- **Status:** PROPOSED
- **What happened:** A browser tool's diagnostic file contained two test passwords and was created with loose permissions. Rotation was cheap because they were QA-only credentials on the scratch database.
- **Proposed rule:** QA sets a restrictive file mask before any browser or trace tool runs, keeps all diagnostics inside one private directory, and scans for private values before every export. QA credentials are always disposable and never shared with any other environment.
- **Touches:** `QAM_PLAYBOOK.md` section 12.
- **Evidence:** finding F-Q4-004; Q4/01 package.

#### QDB-22 — Record which layer found each defect

- **Status:** PROPOSED
- **What happened:** Engineering's own verification was green at handoff. All six repaired product defects were found by independent QA on real events or real browsers. None was found by a unit suite. The Director's own session confirmed the emails and screens and raised one screen question, which turned out to be correct behaviour.
- **Proposed rule:** The findings register records, for each product finding, the layer that found it: unit, local database, live provider events, browser on a named engine, or human observation. The module's metrics report the count per layer, with Director touches, stops by type and repair rounds.
- **Touches:** `QAM_PLAYBOOK.md` section 17; the findings template.
- **Evidence:** campaign journal sections 5 and 13.

---

## 4. What the campaign says about doctrine already in force

| Doctrine | What the campaign showed |
|---|---|
| Two-shot QA (plan, approval, one continuous run) | Works on a production build. The whole first run, with two stops and a Director session, finished the same afternoon it was released |
| A product failure is a finding, never a stop | Held by the Executor every time. Every stop in the campaign was a budget limit, a sign-in prerequisite or a privacy issue |
| No rework until Q2 is complete | Broken once by the QA Lead, caught by the Director. QDB-01 is the guard |
| Repairs stay on the QA branch; the Director commits | Held through two rounds |
| Production builds in QA | Held |
| Basics-first preflight (16 November rule) | Used. The runtime and listener checks ran before any effect |
| Read the playbooks before any process instruction (16 November reset) | Not enough by itself. The QA Lead had acknowledged the one-shot rule the day before breaking it. A written check at the point of action is what held afterwards |
| The APBM as a documents-only pack with a frozen contract | Worked. The frozen contract let QA grade against written rules, and the Engineer's recon tested the billing design against the provider before the build and changed it. The header and rulings-log problem is QDB-13 |
| Two architects, one writes and one reviews | Worked in preparation: the review found five real contract defects before the build (a hole under the payment minimum, races at the end-of-period boundary for removal and undo, when a transfer buyer may pay, a paid operation that could get stuck, and an undefined reactivation command) |

## 5. Suggested order for the sift

1. QDB-01, QDB-02, QDB-05: they change how a run is held together once it starts.
2. QDB-06, QDB-07, QDB-08, QDB-09: they change what the Director is asked to do and when. QDB-06 needs his ruling first.
3. QDB-10, QDB-11, QDB-12: they add test design rules.
4. QDB-15, QDB-16, QDB-17, QDB-18: they tighten the repair protocol.
5. The rest record practice that already works.

## 6. Reusable pieces from this campaign

These are in the project record and can be lifted as templates.

| Piece | Where |
|---|---|
| Q1 approval with exact numbered amendments | `QA_LEAD_DECISION_APBM007B_Q1_01_2026-11-17.md` |
| Bounded repair instruction (behaviour, bounds, checks, return) | `QA_LEAD_ADJUDICATION_APBM007B_Q2_COMPLETE_2026-11-17.md`, section 5 |
| Retest binding (pair, impact disposition, scope, budget) | `QA_LEAD_Q4_BINDING_APBM007B_2026-11-17.md` |
| Certificate with numbered known risks, limitations and retention decisions | `QAM_CERTIFICATION_APBM-007B_2026-11-18.md` |
| Cleanup acceptance and release to closeout | `QA_LEAD_CLEANUP_ACCEPTANCE_AND_CLOSEOUT_RELEASE_APBM007B_2026-11-18.md` |
| Director session instruction sheet | the Executor's sheet of 17 November, described in campaign journal section 3 |
| Standing authority and hard lines for a retest | campaign journal section 11; QDB-03 above |

## 7. Source records

All are in the project under `LABS/APBM-007/`.

| Record | What it holds |
|---|---|
| `QA_CAMPAIGN_JOURNAL_APBM007B.md` | The narrative, the QA Lead's mistakes with guards, lessons, timeline, closing summary |
| `QA_LEAD_REQUIREMENTS_APBM007B_2026-11-16.md` and the five `FRIDAY_REVIEW_…` and `FRIDAY_ACCEPTANCE_…` files | Preparation and pack review before the build |
| `FRIDAY_REVIEW_APBM007B_BUILD_PACK_v1_0_2026-11-16.md` and `FRIDAY_DIFF_CONFIRMATION_…_2026-11-17.md` | Frozen pack review and what was actually used |
| `QA_LEAD_DECISION_APBM007B_Q1_01_2026-11-17.md` and `…_Q1_a01_…` | Plan approval and contract identity |
| `QA_LEAD_ADJUDICATION_APBM007B_Q2_a01_…` and `…_Q2_COMPLETE_…` | The premature ruling and the correct one |
| `DIRECTOR_RULING_APBM007B_QA_LEAD_ROUTES_REPAIRS_2026-11-17.md` | Direct routing |
| `QA_LEAD_Q4_BINDING_…`, `QA_LEAD_ADJUDICATION_APBM007B_Q4_01_…`, `QA_LEAD_Q4_02_BINDING_…` | Retest scopes and the second ruling |
| `QAM_CERTIFICATION_APBM-007B_2026-11-18.md` and `DIRECTOR_ACCEPTANCE_…` | Verdict and accepted risks |
| `QA_LEAD_CLEANUP_ACCEPTANCE_AND_CLOSEOUT_RELEASE_…` | Cleanup and release |
| `QA_LEAD_PROCESS_RESET_2026-11-16.md` | The reset from the previous lab that this campaign started under |

---

## Glossary

- **Bounded repair instruction** — the document that tells the Engineer what must behave differently, what may and may not be changed, and what to return.
- **Candidate** — the pair of commits under QA.
- **Cast** — the set of test people QA signs in as, one per role.
- **Delivery lane** — how a provider event reached the application: forwarded automatically, or delivered by hand with a signature.
- **Effects budget, or envelope** — the approved limits on what QA may create or spend in the sandbox and the scratch database.
- **Q1, Q2, Q4** — the planning shot, the one continuous test run, and the retest after a repair.
- **Run marker** — an identifier QA attaches to everything it creates, so it can be found and removed.
- **Scratch database** — the disposable database QA writes to. The development database stays read-only for QA.
- **Sift** — the Factory step that collects doctrine candidates, removes duplicates and sends conflicts to the Director.
- **Test clock** — the provider's simulated time, used to run a multi-day billing cycle in minutes.
