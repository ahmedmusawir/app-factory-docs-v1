# QA CAMPAIGN JOURNAL — ABM007_FINAL (QA Lead's view)

**Kept by:** QA Lead (Friday), for the Director (Tony)
**Covers:** 24 November to 5 December 2026 (Asia/Dhaka): `ABM007_FINAL` from the engineering handoff to its certificate (sections 1 to 7), then the customer-feedback work order `CUSTOMER_FEEDBACK_RWO_01` through deployment, Gate D and closure (sections 8 and 9)
**Status:** COMPLETE. Closed 5 December 2026. Sections 1 to 7 are kept as written on 28 November; where later events overtook them, section 9 says so
**Purpose:** what happened, what it cost, and what we do differently next time. Written plainly, including the QA Lead's own mistakes.

---

## 1. The result

- **Gate Q: PASS WITH KNOWN RISK,** issued 28 November.
- **Certified commits on `qa/abm007-final`:** OwedBook `025c578f7ab0879bede38384c8a2ad63de8ba3c4`, Account & Billing `5b8e935a58105897d53b7e4caeb3916bbfb99e23`.
- **30 of 32 criteria pass outright.** The other two pass for everything that can run locally; the rest moved to Gate D by Director ruling AM-21.
- **Open after Gate Q:** four payment journeys and one price check at Gate D. They block module closure.

Totals:

| Measure | Count |
|---|---|
| Acceptance criteria | 36 (32 at Gate Q, 4 at Gate D) |
| Findings registered | 38 |
| Product defects found, repaired and closed | 7 (F03, F04, F18, F21, F27, F36, F37) |
| Director-ordered changes delivered | 3 (opening-page buttons, Help "Go to the Top", iPhone overflow) |
| Engineering passes | 4 (RWO-01, then add-ons A1, A2, A3) |
| QA runs | 4 (Q2, Q4, A2 confirmation, A3 confirmation) |
| Director walkthrough rounds | 3 (seven checks, then eight, then two) |
| Rulings added | AM-18 to AM-23 |
| Evidence files in the final export | 8,479 |
| Charges, purchases, changes to DEV or alpha | None |
| Unit tests on the certified pair | OwedBook 409 of 409; Account & Billing 588 of 588 |

---

## 2. Rules that held this time

### 2.1 Q2 is one shot. No repair until Q2 is complete.

Held. Findings were recorded and testing continued. Adjudication and the Engineer's instruction were written only after the complete Q2 package arrived on 26 November. This is the rule the QA Lead broke twice in the APBM-007 campaigns.

### 2.2 One writer at a time

Held, and it was tested once. On 27 November the Engineer needed ports 3100 and 3101 while the QA Executor's builds still held them. The Engineer did not stop them. He asked. The Director had the QA Executor take them down, then released the Engineer. That is the behaviour to expect.

### 2.3 First failures are kept

Held throughout. Every corrected instrument run sits beside the failed first attempt.

---

## 3. The QA Lead's own mistakes

1. **The bound plan contained an impossible route (finding F12).** It told the Store admin to press a button only the Owner has. The QA Executor could not run it. Fixed by amendment Q2-A1 and a re-binding. **Guard:** before binding, walk every planned route against the role rulings, as a named step.
2. **An extra audit check relied on a wrong count (F11).** I added a boundary check from a Q1 figure that was off. Moved to a different owner, where it passed. **Guard:** counts used in a check are re-read at execution, not carried from recon.
3. **A human check named the wrong operating system.** HC-05 said Windows Chrome because the QA entry file calls that the stakeholder baseline. The Director works on Ubuntu. **Guard:** human checks name the Director's actual machine, confirmed at Q1.
4. **"No Stripe call" was too broad.** Two Account & Billing pages read from the Stripe sandbox whenever they load. The Engineer loaded them for a check I had ordered, then reported it as a departure. Mine. **Guard:** effects are written as what the tester may initiate, with the app's own page-load reads named as permitted.
5. **The first add-on created the next defect.** I ordered a "Go to the Top" link at the end of the Help text without saying what surface it sits on. It landed as green text on the light blue page, which our own link rule forbids (F36, 4.04 to 1). **Guard:** any instruction that adds a visible element names its surface and the contract rule it must meet.
6. **I asked for a check no criterion requires.** The scripts-off check on Help produced finding F38, which is true of the whole signed-in app and is not a defect. It cost the QA Executor time and the Director a paragraph to read. **Guard:** every retest row cites the criterion or ruling it serves.
7. **I told seats to read files that were not there.** Three times a document I named as "in the Downloads folder" was not in the machine's Downloads folder, and the Director had to paste the text. Twice a walkthrough sheet was buried inside a ZIP. The certificate in the repository is therefore a transcription that differs from the issued file in three glossary lines. This is the same lesson recorded at the end of APBM-007B, and it was not fixed. **Guard:** the Director confirms the file is visible in the folder before the prompt is pasted; sheets for the Director are always their own file; and the next module settles, at Q1, one reliable way for QA Lead files to reach the repository by hash.
8. **I overstated what two prototypes would prove.** I told the Director that the formula test plus the price-list pulls would show the engine producing a correct owed amount. The Architect corrected it: that claim also needs the reference-selection prototype. Corrected to the Director the same hour.
9. **I flooded the Director once.** Long outputs and a message meant for the QA Executor reached him together and he said he was overwhelmed. Since then: one thing at a time, one combined message per seat, the next step always named with its prompt.

---

## 4. Lessons from the campaign

### 4.1 The Director's eyes found what automation did not

- The header button wrapping and the footer breaking at 768 wide.
- The "Add store" button running off the screen on his iPhone.
- That a "Go to the Top" link in a side menu is useless on a phone, where the menu stacks at the top. His redesign (AM-23) is better than what I had specified.
- The opening-page buttons.

The walkthrough is now mandatory before a certificate (decision DC-001). This campaign is the evidence for keeping it.

### 4.2 "Verify first" was the right instruction for the iPhone finding

The Q2 measurements showed no overflow on the candidate at 375 wide, and the QA Executor had compared the wrong app's page. I corrected the page and still ordered "verify first, change only if needed". The Engineer then found a real overflow at 320 wide on both OwedBook pages and fixed it. **Standard:** phone-width checks include 320, and supplemental human evidence travels with its pictures and the page address.

### 4.3 Certifying uncommitted files, safely

The Director ruled that he commits at the end. My retest order had told the QA Executor to stop if the repairs were not committed, and she did. The fix: identify the candidate by content. The QA Executor fingerprinted every file, built and served from isolated copies that matched, and supplied a read-only check. After the commit, the Director ran it and both commits matched with no mismatches. The evidence carried with nothing rerun. **Standard:** this method is available whenever the Director prefers to commit last. Certification still waits for the commit and the check.

### 4.4 Each mid-rework design change costs a full loop

The fix list was nine items. Three add-ons followed. A1 came from the Engineer's own findings and two Director answers. A2 came from a defect A1 introduced plus a Director redesign. A3 came from a defect the QA Executor found in A2. Each was small and each still needed an Engineer pass, a QA confirmation and, twice, a Director look. **Standard:** when a Director-ordered element is new, ask at the start how it should behave at phone width and by keyboard.

### 4.5 A test tool can create the failure it reports

The Firefox keyboard defect (F37) needed a script scroll step to appear. A real reader could not trigger it. It still exposed a real fault: keyboard focus was left behind on a link the reader could no longer see. The Engineer found the cause before changing anything, which is why the fix was the right one. **Standard:** for a defect seen only under automation, the repair instruction requires the cause first, and the report says plainly what a real user would and would not meet.

### 4.6 One browser session at a time on shared fixtures

Signing out one fixture session ends that account's other sessions. Three engines started together and two lost their sign-in. Now serial.

### 4.7 Keep a spare Member

The planned member-removal journey removed the only pure Member account. Member-only screens could not be retested after the repairs. Accepted as a limit this time.

### 4.8 Payment journeys belong where they can run

The local QA setup shares a Stripe sandbox with alpha and cannot receive Stripe events (F02). Four journeys could never have passed at Gate Q. The Director moved them to Gate D on a throwaway account. **Standard:** the contract places provider-event journeys at the gate where they can actually run, at authoring time.

### 4.9 Save the walkthrough sheet after every check

The Architect's record lost three of the Director's answers in a long conversation. The Director confirmed them to me directly and I accepted that, with the gap recorded.

---

## 5. What went well

- **The QA Executor stayed independent.** She found the Firefox defect in a confirmation run that could have been a formality, stopped correctly at the retest entry check, and never upgraded a partial result to a pass.
- **The Engineer reported honestly.** Every return listed what he noticed and did not fix, and where his own measuring was incomplete.
- **The Architect's review improved the plan** for closeout and for the prototype sprint, including a correction to my own claim.
- **Budgets were never the problem.** Sign-in use: Q2 at least 125 of 150; Q4 57 of 80; A2 14 of 20; A3 12 of 15. No stop for a limit. The APBM-007B lesson was applied.
- **Nothing outside SCRATCH was touched** at any point.

---

## 6. Timeline (Asia/Dhaka)

| When | Event |
|---|---|
| 24 Nov, afternoon | Engineering handoff. QAM Amendment 01 installed. Candidates committed, QA branch cut |
| 24 Nov, about 16:30 | Q1 starts: recon and test planning |
| 24 Nov, evening | Plan approved with amendments and bound. Q2 released with the Director's effects |
| 25 Nov | Q2 runs. F12 found; amendment Q2-A1; plan re-bound. Invitation and member-removal journeys pass. Stripe billing page cannot open on the QA fixtures |
| 25 to 26 Nov | Director's first walkthrough with the Architect |
| 26 Nov, 12:08 | Complete Q2 package |
| 26 Nov, about 12:30 | Adjudication: FAIL, repairable. Nine-item fix list |
| 26 Nov, 12:34 | Director: go on the fix list; QA Lead conducts the rework; payment Option B |
| 26 Nov, 13:26 | Engineer returns. Add-on A1 ordered |
| 26 Nov, 13:51 | A1 returned |
| 26 Nov, 14:36 | Director rules he commits at the end. Retest entry amended to content manifests |
| 26 Nov, 15:36 | Q4 automated run complete |
| 27 Nov, 09:34 | Director finishes walkthrough sheet 04 |
| 27 Nov, 10:20 | Director rules the Help redesign |
| 27 Nov, 10:28 | Complete Q4 package. Adjudication: repairs hold, one defect (F36) |
| 27 Nov, 11:27 | Add-on A2 returned |
| 27 Nov, 11:46 | A2 confirmed, with the Firefox finding (F37). Director chooses to fix it |
| 27 Nov, 12:16 | Engineer blocked on ports; resolved through the Director |
| 27 Nov, 13:39 | Add-on A3 returned |
| 27 Nov, 14:21 | A3 confirmed. Director's final look passes |
| 27 Nov, 14:33 | Final confirmation package |
| 28 Nov, morning | Director commits and pushes. Match check passes on both commits. Certificate issued |
| 28 Nov, 10:51 | Cleanup complete; accepted. Closeout handoff sent to the Architect |

From Q2 release to the certificate: about three and a half days.

---

## 7. Open items

1. The Director's QA records commit, and the Architect's engineering closeout and merge to main.
2. The match check against the resulting main commits.
3. My revised Gate D plan carrying AM-21, for the Director's approval.
4. Deploy and Gate D on 3 December: the ride, the iPhone look, the branded emails, the four payment journeys and the review-screen price.
5. Main and the DEV database stay frozen until Gate D passes.
6. Not closed by this campaign: REG-001; the central playbook sync for the walkthrough rule and the regression strategy.

A Gate D entry will be added here after 3 December.

---

## 8. Addendum — `CUSTOMER_FEEDBACK_RWO_01`, 3 December 2026

### 8.1 The QA Lead broke the one-shot rule again (third time)

**What happened.** The QA Executor's first Q2 Track 1 package came back in fourteen minutes: 14 passed, 2 failed, 35 blocked. One real product finding (T1-F-01: OwedBook's production build fails on an extra export in a route file). The 35 blocked checks were caused by the QA Lead's own kickoff, which put the apps on ports the apps do not accept for sign-in.

**The mistake.** The Lead read "a package came back" as "Q2 is complete", wrote a repair prompt for the Engineer and recommended sending it. The Director caught it. Q2 was not complete. It was stopped on an environment blocker that needed no code change. The right move was: resolve the stop, resume testing, record the finding, repair once at the end. The repair prompt was withdrawn before it was sent.

**No legitimate reason existed.** The Director had the Lead re-read the QAM playbook that same hour.

**Two further Lead errors the same day.**
- The first kickoff was a long custom prompt with whole-run stop rules, and no readiness check. Rewritten after re-reading QAM sections 6, 10, 11 and 13.
- The port rule ignored how the apps fix their local sign-in addresses. A readiness check that included one real sign-in would have caught it before the run.

### 8.2 Guard, tightened

Before sending anything that names the Engineer or a repair, the Lead answers three questions in writing:

1. **Is any check BLOCKED or NOT RUN for a reason that is not a product defect?** If yes, Q2 is not complete. Resolve the stop and resume. No repair prompt.
2. **Is a human walkthrough still pending inside Q2?** If yes, Q2 is not complete.
3. **Would the repair unblock testing?** That is still not a reason. Find a way to keep testing on the current candidate (for example, dev mode with every result labelled) and repair once.

A returned package is not a completed Q2. Only a package with no resolvable blockers is.

### 8.3 Readiness check rule

Every kickoff's entry check includes one real sign-in on the exact addresses the run will use, before any test starts.

### 8.4 Director decisions recorded, 3 December

- Path A: finish Q2 Track 1 first, OwedBook in dev mode for the resumed pass, one repair round afterwards, then the retest on production builds.
- Dev mode allowed for that pass only. Every OwedBook result is labelled.

---

## 9. `CUSTOMER_FEEDBACK_RWO_01`, complete — 2 to 5 December 2026

### 9.1 What overtook sections 1 to 7

- The `ABM007_FINAL` build never went to alpha as it was certified. On 1 December the customer tester reported on the older build that was live on alpha. On 2 December the Director put the deployment on hold until every reported issue was fixed.
- The Gate D promised for 3 December in section 7 did not happen. Its four payment journeys and its price check were carried into this work order and were run on alpha on 4 and 5 December.
- So the first build that reached alpha after APBM-007B was the branding work plus the customer repairs, together.

### 9.2 The result

- **Gate Q: PASS WITH KNOWN RISK,** 4 December, with Amendment 01. The known risk was stated in one sentence: no payment journey had run against the payment provider on the candidate, and those journeys were carried to Gate D in writing by the Director.
- **Gate D: PASS WITH FOLLOW-UP,** 5 December, revision 2.
- **Certified and deployed:** OwedBook `2c1ee17bacd5b8adb130997b50bf54288190acae`, Account & Billing `fabfaea11d73a418d010aa19c555dca3fd7677c4`.
- **Closeout commits, records only:** OwedBook `09f80ed56c6b55f1549134522e31120cba57b3e5`, Account & Billing `ae21c4bb6cfd290efe739ded9a15b2b65ad42927`.
- **`main`:** OwedBook `a0fcaad63ee45fb14ae8d19668be1edc4870ecc5` by two pull requests; Account & Billing `ae21c4bb6cfd290efe739ded9a15b2b65ad42927` by fast-forward.

| Measure | Count |
|---|---|
| Customer items triaged | 15, every one, none deferred silently |
| Engineering returns reviewed before a candidate existed | 3, plus one profile-writer answer |
| Database migrations | 3 (0072, 0073, 0074) |
| Rework rounds after QA started | 1 (two findings) |
| QA Executor runs | 4: Track 1 first pass, Track 1 resumed, rework verification, production re-proof |
| Track 1 checks | 55 |
| Findings from QA | 5 (`T1-F-01` to `T1-F-05`), plus `W-D1` from the Engineer and two logging risks |
| Director walkthroughs | 1 local, on production builds; 2 sessions on alpha |
| Gate D items ruled | 7 (`GD-1` to `GD-7`); 3 closed, 4 open at closure |
| Unit tests on the certified pair, QA's own run | OwedBook 569 of 569; Account & Billing 635 of 635 |
| Charges, real emails or shared-database changes before the deploy | None |

### 9.3 The QA Lead's own mistakes, continued

Numbering continues from section 3. Items 10 and 11 are the two in section 8.

10. **A repair prompt was drafted before Q2 was complete.** Section 8.1.
11. **The kickoff put the apps on ports they do not accept for sign-in,** blocking 35 checks. Section 8.1.
12. **My first Gate D draft deferred customer issues by default.** One of its steps would also have failed on the certified build. The Director rejected it. **Guard:** a deployed-verification plan never decides what the customer waits for. That is the Director's call, asked plainly.
13. **I misread a button name in my own review.** I treated "Finish signing in" as the button. It is the page heading; the button is "Sign in". The Engineer's second return was right and I was wrong. **Guard:** a review that names a control quotes it from the source, with the file.
14. **I overstated a security property.** I said the payment event handler refuses events from another account. It checks the account only when the event carries one; the signature is the real protection. The Director challenged it. **Guard:** a claim about a protection states the condition under which it runs.
15. **Two sandbox prompts could not run as written.** One expected a value the provider's account read does not return. One told the QA Executor to run a script without an argument it requires. She stopped both times before any provider call, correctly. **Guard:** a prompt that runs a script quotes the script's own argument handling.
16. **I told the Director the first candidate could not be deployed.** It could. The build command the deploy uses passed; only the stricter builder failed. The defect was real, my statement of its effect was not. **Guard:** before stating what a failure blocks, name the exact command that failed and the exact command the release uses.
17. **I reissued a day-old prompt after the candidate had moved.** Its checks still compared against the earlier commits. The QA Executor stopped at once. **Guard:** before reusing any prompt, re-read every identity and precondition in it against today's state.
18. **The certificate and the plan disagreed, and the plan assumed a merge the repository forbids.** The certificate put the records commit before the merge. The Gate D plan put it after. Then my fast-forward block failed on OwedBook, whose `main` accepts changes only by pull request. The Director caught the first; the hosting service caught the second. **Guard:** the route to `main` is settled at Q1 for each repository, by reading its rules, and every later document quotes that one route.
19. **A file my prompt pointed at had been archived out of the folder.** The Director's habit of sending a picture of the folder before pasting caught it. **Guard:** keep that habit. It has now caught a missing file twice.

By my count, thirteen of these nineteen are documents that were wrong about the actual state of something: a file, a commit, a setting, a script or a repository rule. That is the pattern to fix, and it is the first doctrine candidate in the companion doctrine journal.

### 9.4 Lessons from the work order

**9.4.1 A hold and a bounded work order was the right answer to customer feedback.** The customer report arrived after a certificate and before a deploy. Triage of every item, one work order, the same QA line and the same gates kept it from becoming a second campaign.

**9.4.2 Splitting the plan by what each check needs kept the work moving.** Track 1 held everything that needs no payment provider and ran on isolated local stacks. Track 2 held the provider journeys. When the provider setup proved long, the Director carried Track 2 to Gate D in writing. Nothing was deferred silently, and the certificate said exactly what it did not cover.

**9.4.3 The separate QA payment sandbox was prepared and never used for a journey.** Four stages were planned; one and a half ran. The place where provider journeys could actually run was alpha, as section 4.8 already said. The preparation cost effort on a day that had none to spare. Decide the venue for provider journeys at planning time, once.

**9.4.4 A broken build did not have to stop testing.** With OwedBook's strict build failing, the QA Executor ran it in development mode, labelled every result, and found the remaining issues. One repair round followed. Then every labelled result was proven again on production builds. That kept the one-shot rule intact.

**9.4.5 Green tests and a green typecheck were true while the build failed.** The route-file rule is enforced by one builder and not the other. Build proof now means the release's own build command and the strict one.

**9.4.6 Certifying by content worked a second time.** The rework was verified uncommitted, identified by a fingerprint of every file. After the Director committed, a read-only check proved the commits held exactly those files. For the merge commit on a protected branch, equal tree fingerprints gave the same proof in one line.

**9.4.7 A separate stack for the Director's walkthrough was worth building.** Its own containers, ports, people and pharmacies, with a build sheet and six entry checks including a real sign-in. The Director walked production builds while QA ran beside him, and neither could disturb the other.

**9.4.8 The deployment bundle found the release's most expensive trap before the deploy.** The dedicated invitation email, the customer's first complaint, is switched on by two settings the deploy file does not carry. A plain deploy would have shipped the fix switched off, with the inviter still told "Invitation email sent". The Engineer's preparation-only bundle found it. The build-information page, which reports the transport in one word, made it checkable in seconds.

**9.4.9 The Director's eyes found the next defect again.** On alpha he reached OwedBook's sign-in page with no navigation and no way back. Automation and two reviews had not flagged it. It is open at closure with his ruling to restore it.

**9.4.10 An executor may decline a check.** The QA Executor twice declined the email-change takeover test as unsafe, though it ran on synthetic local accounts. Asking a third time would have been ceremony. The question was answered another way: her related checks plus the Director's read of the live setting.

**9.4.11 Nobody wrote down the deploy.** At closeout the Engineer could verify the result and none of the run: no revision names, no times, no name for the new secret. He marked each one unverified, which was right. A deploy needs a recorder.

**9.4.12 Fewer hops, shorter messages.** After Q1 the QA Lead instructed both the Engineer and the QA Executor directly. Orders went as files with a one-line start. The Director relayed, committed and decided. On the day this was not followed, 3 December, the morning was lost.

### 9.5 What went well

- **The QA Executor's stops were all correct.** She stopped before every provider call that was not properly specified, and she never turned a partial result into a pass. Her consolidated table of all 55 checks, with the candidate and build mode for each, made the certificate possible.
- **The Engineer reported against himself.** He told QA that the default build had passed on the candidate, which lowered the severity of QA's main finding. He flagged the trace file and the handoff logging without being asked. At closeout he refused to infer what he could not read.
- **The Architect kept the walkthrough honest.** His Gate D sheet marks every observation as Director-observed and every gap as unverified, including that nobody had yet opened the migration receipts.
- **The Director's checks.** The folder picture before each paste. The challenge on the handler claim. The catch on the certificate sequence. The one-shot rule, enforced a third time.
- **Nothing shared was touched before the deploy,** and the migrations on the shared database preserved every existing record.

### 9.6 Timeline (Asia/Dhaka)

| When | Event |
|---|---|
| 1 Dec | Customer tester's walkthrough report on the live alpha build |
| 2 Dec | Director: deployment on hold. Triage of all 15 items. Work order opened. Engineering returns 01 and 02 reviewed |
| 3 Dec, morning | Return 03 reviewed; Q2 plan version 2; profile-writer question cleared; QA payment sandbox reconciled; candidate committed and bound |
| 3 Dec, afternoon | Track 1 first pass and resumed pass. Rework 01 authorized by the Director as an exception, repaired and independently verified |
| 4 Dec, morning | Rework committed; commits matched to tested content. Walk stack rebuilt on production builds. Director's local walkthrough. Production re-proof |
| 4 Dec, midday | Gate Q issued. Cleanup accepted. Deployment bundle and Gate D plan. Amendment 01 |
| 4 Dec, afternoon | Certified code to `main`. Three migrations applied to the shared database. Both apps deployed. Alpha session 1 |
| 5 Dec | Alpha session 2. Gate D verdict, then revision 2. Closeout records, commits, merges. Closed |

### 9.7 Open at closure

Carried in the closure record `QA_LEAD_CLOSURE_CUSTOMER_FEEDBACK_RWO_01_2026-12-05.md`:

1. `GD-1`: restore navigation on OwedBook's sign-in page. Director ruling given. To run as its own small fix with independent QA.
2. `GD-2`: the sign-in confirmation address in the hosting request log. Accepted for alpha with test data only. Must be closed before any real customer data.
3. `GD-3` and `GD-4`: two quick looks on alpha.
4. `GD-6`: the customer tester's existing pharmacy details. Director decision.
5. The deploy file does not carry the invitation settings. Until it does, every OwedBook deploy switches the fix off.
6. Removal at a period end and re-adding a removed pharmacy were not run on alpha.
7. From Gate Q: `T1-F-03`, `W-D1`, `R-2`, `L-1`, `N-1`, `P-1`, `P-3`.
8. From section 7, still open: REG-001, and the central playbook sync for the walkthrough rule (DC-001) and the regression strategy (DC-002).

---

## Glossary

- **Alpha** — the two deployed apps the customer tester uses.
- **Build information** — each app's page showing which commit is running and, for OwedBook, which invitation email it sends.
- **Candidate** — the pair of commits under QA.
- **Content manifest** — a fingerprint of every file, used to identify work that is not yet committed.
- **Gate Q / Gate D** — the QA Lead's verdict before deployment / verification of the deployed release.
- **One-shot rule** — QA finishes the whole run and reports once; repairs happen once, afterwards.
- **Track 1 / Track 2** — the checks that need no payment provider / the ones that do.
- **Walk stack** — a separate local stack built only for the Director's walkthrough.
- **Work order** — a bounded set of repairs with its own QA, run on the existing QA line.
