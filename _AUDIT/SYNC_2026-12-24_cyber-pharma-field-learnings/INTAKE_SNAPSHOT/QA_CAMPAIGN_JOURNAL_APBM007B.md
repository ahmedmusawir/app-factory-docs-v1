# QA CAMPAIGN JOURNAL — APBM-007B (QA Lead's view)

**Kept by:** QA Lead (Friday), for the Director (Tony)
**Started:** 17 November 2026 (Asia/Dhaka)
**Status:** living document; updated at each milestone until closeout
**Purpose:** what happened, what it cost, and what we do differently next time. Written plainly, including the QA Lead's own mistakes.

---

## 1. Rules that must not be forgotten again

### 1.1 Q2 is one shot. No rework until Q2 is complete.

The QAM playbook is explicit: the Executor runs the approved plan continuously to one result package; then the Lead adjudicates all findings together; then one repair round; then the retest (Q4).

**The QA Lead broke this twice.**

- **First time, 007A lab:** stop rules were added mid-run and repairs were sent back to the engineering branch. The Director caught it around noon on 16 November (Asia/Dhaka, per the Director), held a reset session, and the Lead wrote `QA_LEAD_PROCESS_RESET_2026-11-16.md`. 007A was finished about 17:00 the same day.
- **Second time, 007B, 17 November, about 15:10 to 15:23:** when the Executor returned with the late-payment bug, the Lead (a) issued a product-defect disposition and routed a repair, (b) told the Executor to hold four tests "for the repaired candidate", and (c) wrote a repair instruction that was started by the Engineer while Q2 was still running. The Director caught it. The Engineer was stopped with nothing committed, and the Executor was told to run everything on the current build.

**Why it happened:** the Lead treated "a real bug plus a stop" as the moment to act, and optimised for calendar time (repair in parallel) without rereading the phase rule. Having acknowledged the rule the day before did not prevent it.

**Guard from now on (the Lead checks this before sending anything that mentions the Engineer, a repair, or holding a test):**

1. What state is QA in? If it is not `Q2 COMPLETE`, the only instructions allowed are: keep testing, record the finding, mark dependent tests `BLOCKED BY <finding>`, and resolve a real stop.
2. A finding that blocks other tests is not a reason to repair. The blocked tests wait for Q4.
3. Dispositions are written once, after the complete package, for all findings together.
4. No Engineer prompt exists before that point. Not a draft, not "in parallel".

### 1.2 A bug is a finding, never a stop

Held correctly by the Executor all day: six findings recorded, testing continued each time. The two real stops were an authority limit (budget spent) and an authentication prerequisite (the Director's inbox).

### 1.3 Repairs stay on the QA branch; the Director commits

Unchanged from 007A. Not yet exercised in 007B.

---

## 2. Who talks to whom (Director rulings, 17 November)

- **After Q1 approval, the Architect is out.** The QA Lead instructs the QA Executor directly. Every extra hop cost a round trip.
- **The QA Lead also writes the repair instruction for the Engineer** for this campaign (`DIRECTOR_RULING_APBM007B_QA_LEAD_ROUTES_REPAIRS_2026-11-17.md`). This applies after Q2 is complete, not before. Disclosed trade-off: the Lead scopes the fix and certifies it, so independence rests on the Executor's retest and on the Engineer listing every changed file.
- **A question about what the product should do** (as opposed to a bug against the written rules) still goes to the Director.

---

## 3. Director interventions: the pattern that worked

The Director's time is the scarcest thing in the campaign. Anything that needs him should arrive as a short guided task, not a file to edit.

### 3.1 The grouped session, as it should run every time

What happened first (bad): the Executor stopped and asked the Director to "fill the private grouped-review form" with three link field names. The Director did not know which mailbox, which emails, or what to do. About 35 minutes were lost before any observation was made.

What worked (17:00 to 17:30), and is now the standard:

1. **The Executor prepares an instruction sheet** before asking for the Director: which mailbox to open, the "To" alias for each role, send time in the Director's time zone, subject line, what a correct email contains, the full path of the screenshot gallery, and one command for a question-and-answer helper. It contains no links and no passwords.
2. **The Executor sends fresh sign-in links immediately before the session.** Links expire in about an hour; the first set went stale while we were sorting out which mailbox to open.
3. **The QA Lead walks the Director through it**, one part at a time. The Director sends a screenshot, the Lead confirms what it shows against the expected values, and gives the next step.
4. **Links are copied, never clicked.** They work once.
5. **The QA Lead compiles the Director's answers into one message for the Executor**, with the Director's exact observations kept separate from automated results. The Director never edits JSON.
6. **Anything the Director notices is a finding to check**, not a reason to stop. Example: the "Skip to content" button over the login header; the Executor verifies whether it is a screenshot artefact or a real defect.

The Director's verdict on this style: it saves him a lot of time. Keep it.

### 3.2 What makes it easy

- **One mailbox with a plus-alias per role, named for the role** (`-ownera`, `-newadmin`, `-newmember`, `-member`, `-existing`, `-admin`). The Director could identify every email from the "To" line alone.
- **A private gallery page of real screens** (phone and desktop, light and dark) with addresses masked. One scroll replaced a manual walk through the app.
- **Yes or no questions with an optional note.** "No" is a valid answer and becomes a finding.

### 3.3 To build into the next campaign's Q1 plan

- The instruction sheet and the gallery are deliverables of the plan, not something invented at the stop.
- The role-to-alias table is shown to the Director on his own screen at cast setup, so he knows it from the start. It never goes into a package.
- The plan states how many Director touches are expected and when. For 007B it was one session of about 30 minutes once it was properly prepared.

---

## 4. Other lessons from 17 November

### 4.1 Runtime: say who owns it, and why, in the plan

The Lead's release prompt told the Executor to serve the apps on ports 3100 and 3101. The Director already had both apps running on 3000 and 3001 and reasonably asked why. The Lead withdrew the ports, then had to reinstate them once it was clear the Director's apps point at DEV and QA must not write there. Three messages and real frustration for one fact.

**Standard from now on, written into the Q1 plan in plain words:**
- The Executor owns the whole QA runtime: its own two production builds on its own ports, its own Stripe listener, all against SCRATCH.
- The Director's apps stay up and untouched. The Director's listener stays off during Q2, because two listeners on one sandbox would copy test payments onto his DEV Portal.
- One sentence of why: "We certify the code, not a database. SCRATCH is where QA can fake time and make a mess; DEV stays clean."

### 4.2 The Lead does not hand the Director tool commands it has not verified

The Stripe listener command the Lead gave failed on the Director's CLI version (it now requires an event-selection flag). The Executor owns the runtime and has the real tool in front of it; runtime commands come from the Executor.

### 4.3 Budgets: size them from the scenario list, with margin

The Executor proposed 80 provider changes and the Lead recommended approval. Sixty were spent at about one third of the live plan, which forced a stop. Sandbox calls cost nothing; the cap exists for control. The amendment (240 total, 20 reserved for cleanup; 96 sign-ins) was enough: 161 and 90 used at the near-end checkpoint.

**Next time:** count scenarios, estimate per scenario, double it, and reserve cleanup separately. Check the estimate after the first two live scenarios, before a stop is forced.

### 4.4 Do not state a conclusion before the check has run

The Lead predicted all twelve contract files differed from the frozen pack by the header line only. Ten did. Two also carried Director rulings appended during the build. The check was designed to discriminate and the Executor refused to apply the header-only clearance where it was not true. That refusal was correct, and is exactly what an independent Executor is for. The Lead then read both diffs and cleared them as append-only.

### 4.5 The cast must be real from the start

The first cast offered was the old DEV cast with `example.invalid` addresses, which cannot receive mail and does not exist on SCRATCH. Q2 needs real, readable inboxes because invitations, sign-in links and billing notices are part of what is being tested. Decide the cast at Q1, with real aliases.

### 4.6 Lane discipline on frozen files

The Engineer edited the status header of frozen contract files after the build release. No harm, but it produced twelve hash mismatches at preflight. Header changes to frozen files belong to whoever owns the pack.

### 4.7 When the Executor stops and asks for adjudication mid-Q2

The first stop package asked the Lead to adjudicate a finding "before dependent tests". The right answer is not an adjudication. It is: keep going, mark the dependent test blocked, and fix whatever real stop exists (that time, the budget).

---

## 5. What went well

- The Executor found a real billing defect by doing something Engineering had not: paying 60 seconds late during a crash, on real forwarded events.
- The Executor did not refund the wrongly activated store, because the approval was for a different state. Authority was read narrowly, as it should be.
- Evidence layers stayed labelled (unit, local database, real provider events, human observation) and partial results were never upgraded to a pass.
- Automatic event delivery, which Engineering had not tested at all, was exercised in Q2: 33 real paid or failed events seen, including outage and redelivery.
- The grouped session, once prepared properly, took the Director about half an hour.

---

## 6. Timeline, 17 November 2026 (Asia/Dhaka)

| Time | Event |
|---|---|
| ~13:10 | Q1 plan approved with ten exact amendments (QL-01 to QL-10) |
| 13:16 | Director: Architect out; Lead instructs the Executor directly |
| 13:23 | Contract check 10 of 12; two files have appended Director rulings |
| ~13:35 | Lead reads both diffs; cleared 12 of 12 |
| 13:46 | QA records committed on the QA branch |
| 13:48 | Director approves the effects envelope and one sandbox refund; Q2 released |
| 13:55 to 14:06 | Runtime confusion over ports and listener (section 4.1 and 4.2) |
| ~14:10 | Q2 running |
| 15:11 | Stop 1: budget spent; late-payment bug reported |
| ~15:15 | Budget raised. **Lead wrongly routes a repair and holds tests** |
| 15:23 | Director catches it. Engineer stopped; Executor told to run everything |
| 16:50 | Stop 2: Executor needs the Director's inbox session |
| 16:54 to 17:12 | Director cannot tell what to do; mailbox and email list sorted out |
| 17:12 to 17:27 | Guided session: three invitations, two billing notices, screen gallery |
| ~17:30 | Observations delivered; Executor resumes to finish Q2 |

---

## 7. Findings so far (proposals; not adjudicated until Q2 is complete)

| ID | What | Proposed severity |
|---|---|---|
| F-Q2-001 | Payment 60 seconds after the consent deadline activated the store | High |
| F-Q2-002 | WebKit staff-invitation timeout; failed 2 of 3 unchanged reruns | Medium |
| F-Q2-003 | QA's own budget entries logged after the fact in three cases | Medium (QA instrument) |
| F-Q2-004 | Unpaid add-store invoice not voided when the 30 minutes expire | High |
| F-Q2-005 | Dashboard says adding stores and inviting staff "are not available yet" beside a working button | Medium |
| F-Q2-006 | Support runbook lacks step-by-step commands and recovery steps | Medium |
| Observation | Billing notices show the deadline in UTC only | Unranked |
| To verify | "Skip to content" button over the Portal login header at phone width | Unclassified |

---

## 8. Open items

1. Executor finishes Q2 and returns the complete indexed package.
2. Lead adjudicates every finding together and writes one repair instruction for the Engineer.
3. Director commits the repair on the QA branch; Lead binds the retest scope; Executor runs Q4.
4. Retention and cleanup ruling for SCRATCH and sandbox fixtures, including the wrongly activated store.
5. Director restarts his own Stripe listener only after the Executor says the QA listener is stopped.
6. Carried from 007A, still open before staging exposure: legal and consent wording.
7. Gate D (staging) is separate: the provider's own retry behaviour on a permanent endpoint is not proven by a local listener.

---

## 9. Journal entry — Q2 complete (17 November 2026, 17:52 Asia/Dhaka)

- **Q2 finished in one day** from release (13:48) to complete package (17:52), including two stops and the Director session.
- **Result:** 31 criteria; 23 pass, 4 fail, 4 pass for the software with the support document failing separately. Five findings go to one repair round.
- **The two High findings are one problem:** the application and the database disagree about which clock decides the 30-minute consent deadline. It may only show up under the test clock, but that is unproven, and one real-time case (paid on time, processed after the deadline) was never tested. Q4 tests real time as well.
- **The guard held this time:** adjudication and the Engineer's instruction were written only after the Executor recorded Q2 COMPLETE. See `QA_LEAD_ADJUDICATION_APBM007B_Q2_COMPLETE_2026-11-17.md`.
- **"Skip to content" on the login header** was a screenshot taken with keyboard focus on it. Checked on three engines and two themes: hidden on a fresh load. Lesson: gallery screenshots should be taken without keyboard focus, or labelled when they are not.
- **Budget lesson again:** Q2 ended at 95 of 96 sign-ins and 3 of 3 test clocks. The retest needs its own allowance, asked for at adjudication so Q4 does not stop for it.
- **New standard:** when a deadline or timer is under test, the plan includes one real-time case with no test clock, so a test-clock artefact can be told apart from a real defect on the first pass.

---

## 10. Journal entry — repair round and the Q4 budget stop (17 to 18 November 2026)

- **Repair round took 27 minutes of Engineering time** (returned 20:09). The Engineer hit the edge of the allowed area on the sign-in form, stopped and asked instead of going past it. The Director approved the extension in one click. That is the behaviour to expect and to praise.
- **The repair showed the defect was real for customers, not only a test-clock effect.** On real time the old code sent an on-time payment that was processed after the deadline to "attention", and activated a payment that landed just after the deadline while the void was in flight.
- **Commits by the Director at 20:32 and 20:34; Q4 released about 20:40.**
- **QA Lead error, cost about ten hours overnight:** the Q4 budget raised five limits and missed the cap on payment attempts (32, with 21 used). The Executor ran the local checks, found on its dry run that the deadline cases alone need 12 payments, and stopped at 20:45 with nothing spent. The Director was offline, so the run sat until morning.
- **Rule from now on:** every budget amendment walks the complete list of envelope limits against current use and the work ahead, line by line, including the ones that have not tripped yet and the campaign time window. For 007B the full list is: provider changes, payment attempts, simulated cents, customers and subscriptions, test clocks, refunds, emails, sign-ins, identity attempts and unique identities, read requests, SCRATCH cycles, campaign window.
- **Second lesson:** release work that can stop on a budget limit while the Director is still at his desk, or ask the Executor for its dry-run result against all limits before the Director leaves.
- **Good:** the Executor's diff review confirmed the changed files match the declared list, no existing database check was removed or weakened (24 added), and the dashboard change is the one sentence. Local results on the repaired pair: 817 unit tests, 158 of 158 database checks on fresh and upgrade, builds, typecheck, lint and bundle scan all pass.

---

## 11. Journal entry — retests and certification (18 November 2026)

- **07:16** Director back online; budget fixed with every limit walked; Q4 resumed.
- **09:00** Executor stopped on a privacy issue: two QA test passwords in debug files with loose permissions. The Lead approved rotation in one message. The Director's answer: finish, do not stop for housekeeping. **New standing rule that worked:** for the rest of a retest the Executor fixes QA-instrument and file-hygiene issues itself, may raise a sandbox limit once by up to 50 percent, records it, and reports at the end. Hard lines that still stop: real money, DEV, product code, a non-QA secret leaving the machine, evidence integrity, no sign-in at all. The Executor used the limit authority once (10 percent) and did not stop again.
- **09:53** Q4/01 complete. All five Q2 repairs confirmed; deadline family 14 of 14 on the test clock and on real time. New screen findings: the typing-before-load bug existed on three more sign-in forms, plus two WebKit timing items.
- **Lesson:** when a repair fixes a pattern in one component, the repair instruction should order a sweep for the same pattern everywhere and say what to do with each hit. Round 1 fixed one form; the same bug on its siblings cost a whole extra round. The Lead's round 2 scope was again too narrow (it left the Add Store details form out) and needed an extension before commit.
- **11:14** Director chose one more screen-only round. Engineer returned at 12:08 (11 minutes of work plus a local browser check); extension for the Add Store form; commits; Q4/02 released.
- **13:32** Q4/02 complete: 823 unit tests, 15 of 15 loading probes, 18 of 18 real sign-in checks. One WebKit Add Store run in five still exceeded the test's 30-second limit although payment and activation succeeded every time.
- **Director touch that failed:** the optional live buyer completion needed one copied link. The Executor waited six minutes and recorded NOT RUN. An optional Director step with a short window should be announced to the Director by the Lead beforehand with a time, or left out.
- **Verdict:** Gate Q PASS WITH KNOWN RISK on Portal `ba665343` / OwedBook `855e0ad2`. See `QAM_CERTIFICATION_APBM-007B_2026-11-18.md`.
- **Campaign timing:** Q2 release 17 November 13:48; certificate 18 November about 14:00. Roughly 24 hours of calendar time, of which about ten were lost overnight to the Lead's missed budget limit.

---

## 12. Journal entry — cleanup accepted, released to closeout (18 November 2026)

- **13:40** Director accepted KR-1 to KR-6, with two explicit limits: no deployment, no applying migration 0070 to DEV.
- **14:08** Cleanup package returned and accepted. Six sandbox subscriptions cancelled with no refund, test clock contexts disabled, all QA sessions revoked, private credential files and temporary builds removed after a final value scan. Evidence and all attempts kept. Product code and the Director's files verified untouched.
- **Exceptions accepted:** six test customers and three test clocks remain in the Stripe sandbox (deleting them would remove unmarked card records); the Director can delete them from the dashboard if he wants.
- **Records gap and lesson:** the Executor never had the QA Lead's decision files. They existed in the chat and the project, not in the repository, so the Executor recorded each one as "supplied reference" and could not transcribe the certificate text. **Next campaign:** every QA Lead decision file goes into the repository's QA handoff folder at the moment it is issued (the Executor imports it from the Director's Downloads by hash), so the repository record is complete without a catch-up step.
- **Released to Architect closeout**, effective on the Director's commit of the durable QA records.
- **Totals for 007B QA:** 31 criteria; 6 product findings found, repaired and closed across Q2 and Q4 (2 High, 4 Medium); 2 further screen-timing items accepted as known risks; 2 repair rounds; 6 Director-accepted known risks in all; 1 Director inbox session of about 30 minutes.

---

## 13. Closing summary for the Factory intake (written 24 December 2026)

This section closes the journal. Sections 7 and 8 above are snapshots from the afternoon of 17 November and are superseded by the tables here. The doctrine candidates drawn from this campaign are in the companion file, `CYPH_APBM007B_QA_DOCTRINE_JOURNAL.md`.

### 13.1 The campaign in numbers

| Measure | Value |
|---|---|
| Acceptance criteria | 31, plus one deployed-verification item not run |
| Verdict | Gate Q: PASS WITH KNOWN RISK, 18 November 2026 |
| Certified pair | Portal `ba66534351368b4b67b9e61d6f0278866950c850`; OwedBook `855e0ad2e22a37e633ab5a55b8459e9bcc6bd871` |
| Product findings repaired and closed | 6 (2 High, 4 Medium) |
| Items accepted as known risk | 6, of which 2 were open screen-timing findings |
| Repair rounds | 2. Engineering time 27 minutes and 11 minutes |
| Stops during execution | 4: budget (Q2), Director session (Q2), budget (first retest), privacy (first retest). None in the last round |
| Director sessions | 1 guided inbox and screens session, about 30 minutes once prepared |
| Calendar time, Q2 release to certificate | About 24 hours, roughly 10 of them lost overnight to a missed budget limit |

### 13.2 Final findings

| ID | What | Outcome |
|---|---|---|
| F-Q2-001 | Payment just after the consent deadline activated the store | Repaired, verified |
| F-Q2-004 | Unpaid add-store invoice not voided at the deadline | Repaired, verified |
| F-Q2-002 | Staff invitation stuck on the WebKit engine | Repaired, verified |
| F-Q2-005 | Dashboard said adding stores was not available yet | Repaired, verified |
| F-Q2-006 | Support runbook missing its commands | Written, verified |
| F-Q4-001 | Forms lost text typed before the page loaded | Repaired on five forms, verified on three engines |
| F-Q4-002 | Add Store slow on WebKit against a 30-second test limit | Accepted as known risk 1 |
| F-Q4-003 | One unexplained sign-in redirect on WebKit | Accepted as known risk 2 |
| F-Q2-003, F-Q4-004 | QA's own ledger timing; test passwords in debug files | QA instrument issues, closed |

Which layer found them: all six repaired defects were found by independent QA on real provider events or real browsers. None was found by a unit suite. Engineering's self-verification was green at handoff.

### 13.3 The QA Lead's mistakes, in one place

| # | Mistake | Cost | Guard (doctrine candidate) |
|---|---|---|---|
| 1 | Raised "waiting on the client's answers" as a risk twice during preparation, after the Director had settled it | Two corrections | Do not re-ask decided things |
| 2 | Predicted all twelve contract files differed by header only, before the check ran | One extra round at Q1 | QDB-13 |
| 3 | Recommended an effects budget that ran out at a third of the plan | First stop | QDB-05 |
| 4 | Prescribed QA ports without saying why, withdrew them, then reinstated them | Three messages and real frustration | QDB-06 |
| 5 | Gave the Director a tool command that failed on his version | One failed command | QDB-06 |
| 6 | Routed a repair and held tests while Q2 was still running | Caught in minutes; Engineer stopped | QDB-01, QDB-02 |
| 7 | Raised five retest limits and missed the payment-attempt cap | About ten hours overnight | QDB-05 |
| 8 | Round 1 repair fixed one form and ordered no sweep for the same defect | A whole extra round | QDB-15 |
| 9 | Round 2 scope left out the Add Store details form | An extension before commit | QDB-15 |
| 10 | Did not warn the Director that an optional link request was coming | One accepted risk on the certificate | QDB-09 |
| 11 | Kept decision files in the chat and the project, not the repository | A catch-up step at closeout | QDB-14 |
| 12 | Wrote an extra records-only prompt for the Executor after QA was finished | One avoidable round trip, declined by the Director | Closeout paperwork belongs to closeout |

### 13.4 What was still open when QA released the pair

These were handed to closeout on 18 November. This lab did not follow them further.

1. Merge of the QA branch in both repositories, on the Director's release.
2. Migration 0070 to the development database.
3. Correction of the contract manifest fingerprints found at Q1.
4. Follow-ups for the accepted risks: a realistic time budget for the Add Store test, progress feedback while the owner waits, and confirm timing on a deployed environment; one live buyer payment on the final code.
5. Deployed verification: the provider's own retry on a permanent address, individual operator sign-in.
6. Legal and consent wording before anyone outside the team sees staging.
7. Backlog: deadline shown in UTC only in billing notices; old wording printed by one operator command; one demo-mode form with the typing-before-load pattern.
8. Six test customers and three test clocks left in the provider sandbox by cleanup, with nothing active on them.
