# Cyber Pharma — pre-Phase 5 prototype campaign — QA campaign journal

**Version:** 1.0 · **Date:** 24 December 2026 (Asia/Dhaka)
**Author:** the QA Lead (Friday) · **Requested by:** the Director (Tony)
**Covers:** the prototype lab "QA: CyPh New Plan - P7 - PROTOTYPES", parts 1 and 2, from 30 November to 24 December 2026
**Companions:** `PROTOTYPING_PLAYBOOK.md` (the method) and `CYPH_P7_PROTOTYPES_QA_DOCTRINE_JOURNAL.md` (what should change in the Factory)

---

## 1. What this is, and its limits

This is the story of the campaign from the QA Lead's seat: what ran, what was found, what went wrong and what I would keep.

- It is a narrative. Verdicts live in the closure records, which are the authority. Where this journal and a closure differ, the closure wins.
- **Evidence limit.** I wrote this in the session that handled the reopening of #2, #10, the reopening of #8, the final return to #2, and #11. For those I have the work in front of me. For #1, #3, #4, #5, #6, #7, #9 and #12 I worked from the closure records, the two session handoffs and the lab's running notes. I have kept their entries short and pointed at the records.
- I never saw the product repositories or any product database in this campaign. I never saw the real AAC workbooks. I did hold the PBM directory, under a written Director exception.

## 2. The board at the end

| # | Prototype | Question, in a line | Final state |
|---|---|---|---|
| 1 | PROTO-MATH-VECTORS | Does the settled formula give the expected money, exactly? | CLOSED — PASS |
| 2 | PROTO-AAC-HISTORY | Can the Alabama weekly lists give usable price history? | CLOSED — PARTIAL |
| 3 | PROTO-FUL-API | Can the federal upper limit prices be retrieved for the period? | CLOSED — APPROVED TO STORE |
| 4 | PROTO-REFDATA | Can reference prices be loaded, versioned and looked up without losing history? | CLOSED — APPROVED TO STORE |
| 5 | PROTO-PDF | Can the review report be produced as a long, correct PDF? | CLOSED |
| 6 | PROTO-EMAIL | Can a report email be prepared, tracked and never sent twice? | CLOSED — APPROVED TO STORE |
| 7 | PROTO-LIBERTY | Can claims be imported per store from Liberty? | Part A CLOSED. Live test **PAUSED** |
| 8 | PROTO-PBM-SHEET | Are the PBM directory and matching rules good enough to identify the payer? | CLOSED |
| 9 | PROTO-PIONEER-PARSE | Can a Pioneer export be read into clean rows? | CLOSED — APPROVED TO STORE |
| 10 | PROTO-REVIEW-SHEET | Can a human review workbook be produced and read back safely? | TECHNICALLY CLOSED |
| 11 | PROTO-REFERENCE-VENDOR | Can any commercial drug-data vendor come in through one path? | CLOSED — PARTIAL |
| 12 | PROTO-STRIPE-REUSE | What of the Payment Portal's Stripe work can be reused, and does it behave? | CLOSED in full |

Eleven closed. One paused on an outside answer. Two of the eleven are PARTIAL by honest necessity, and one is technically closed with business validation pending.

## 3. Timeline

### 30 November to 2 December — setup and #1

- The lab opened to finish the prototypes before Phases 4, 5 and 6. The Director wanted the work environment settled before strategy.
- Machine: an Ubuntu VM. Prototype repository `cyph-v1-protos`. PostgreSQL installed natively, by the Director's choice, so it could be reused.
- The VM also held product source, cloud logins and a DEV settings file. The Director moved the settings file out of the repository and issued an **isolation waiver** with six conditions.
- **The arithmetic ruling of 1 December** is the most reused decision of the campaign: exact decimal arithmetic, half to even at five decimals, the documented WAC cut, floor to cents. It replaced the older instruction to reproduce binary floating-point.
- **#1 closed PASS** on 2 December after two rework items. My reference agreed with the build on 30,000 random claims. The Engineer added a mutation control I had not asked for.

### 7 to 9 December — #3, #4, #6, #5

- **#3 PROTO-FUL-API** closed on 7 December. Retrieval is supported; the official file route was blocked by budget; use in the math is not established. The QA Executor ran an independent replay. Raw extracts stay in the private ZIP and out of the public repository.
- **#4 PROTO-REFDATA** closed on 8 December after one rework. The contract had tested UPDATE and DELETE on published data and left INSERT open; the runtime role could change what a lookup returned by inserting. Found in verification, sealed in rework. My own lookup agreed with the database on 14,916 lookups.
- **#6 PROTO-EMAIL** closed on 8 December: preparation, outcome tracking and duplicate prevention against a simulated provider. Nothing in it is evidence about a real mail provider.
- **#5 PROTO-PDF** closed on 9 December. The Director ruled that a claim with no estimate is listed as "Not priced" and left out of the filters and summary cards.

### 9 to 11 December — #7

- **#7 PROTO-LIBERTY** was scoped as a local rehearsal, then the Director added a live test inside the prototype.
- Part A, the offline rehearsal, was accepted with three rework items and closed on 10 December. My attacks found that one store's session could write to another store's run, and that one bad row could stop an import. Both fixed.
- Parts B and C stopped before sign-in. Live access questions went to Frank through the Director. **Paused on 11 December** with a restart brief. Still paused.

### 11 to 15 December — #12

- **PROTO-STRIPE-REUSE** started from a preparation pass and six Director rulings. Parts A and C closed on 13 December.
- Part B needed the Stripe QA sandbox, which turned out to be empty. The Director ruled to set it up now. Part B closed on 15 December and the Director declared the prototype closed in full.
- Two test subscriptions were left active. A bounded cleanup cancelled exactly those two, behind a guard that refused 22 other actions.
- **The numbering slip:** the contract, four addenda and two closures call this #8. The index calls it #12. The signed records were left as issued and every later record explains it.

### 15 to 17 December — #2, #8 Part A, #9

- **#2 PROTO-AAC-HISTORY** stopped on the publisher's terms of use and robots file before any workbook was downloaded. **Closed BLOCKED** on 16 December.
- **#8 PROTO-PBM-SHEET Part A** ran in a fresh Engineer session and closed on 16 December. Parts B and C needed the real directory.
- **#9 PROTO-PIONEER-PARSE** closed on 16 December on made-up workbooks. Midway, the Architect read the header row of the original export, and all 21 real column names replaced the placeholder profile by a controlled addendum.
- **#2 reopened** on 17 December on a verbal permission relayed through Coach. One polite run: 17 requests, 60 seconds apart, no retries. All 14 lists collected. **Closed PARTIAL** the same day.

### 18 to 22 December — #10

- **#10 PROTO-REVIEW-SHEET**: two separate workbooks, no formulas, a stand-in calculator with deliberate wrong results, 150 made-up cases.
- Candidate 1 accepted with minor rework. The QA Executor did a ten-case blind exercise and exposed both planted defects. Reconciliation, an addendum and Candidate 2 followed.
- The Director did the Windows Excel walkthrough himself, one step at a time. Both saved workbooks were read back and accepted.
- **Technically closed** on 20 December. Business validation by Frank and Heather is a separate, pending status.

### 23 December — #8 reopened and closed, #2 finished, #11 started

- Frank answered the matching question in Slack and supplied the PBM directory. **#8 reopened.** The Director ruled seven points, including two file-specific exceptions.
- Privacy scan, the Director's own review of the flagged lines, a written release, then one build. **The Engineer's results on the real directory equalled mine byte for byte. Closed, no rework.**
- The Architect's review caught a wording error in my closure. Corrected as version 1.1.
- **#2 returned to** with a written record of agency correspondence and two answers from Frank. One offline counts-only run on the stored lists. Supplemental closure: still PARTIAL, on narrower grounds.
- **#11 PROTO-REFERENCE-VENDOR** opened. No original brief existed.

### 24 December — #11 closed

- The Engineer's Stage 0 challenge raised 17 points, none blocking, all against my contract.
- All 16 result files matched on the issued set and on the hidden set. A third made-up vendor was added with one new file and one registry line.
- **Closed PARTIAL**: Parts A and B pass, Part C deferred until a real vendor is chosen.

## 4. What worked

1. **Independent expected results, written first.** On #8 and #11 the first complete candidate matched my results exactly and needed no rework. That is not luck; the contract had been forced to be exact by the act of building a reference from it.
2. **The hidden set.** It turns "it matches the answers" into "it implements the rule".
3. **Planted defects named in the contract.** The Engineer's controls became a checklist, and he added his own.
4. **Stage 0.** Every Stage 0 report found real flaws in a contract. On #11 the Engineer challenged first and kept building what was not affected, which cost no round trip.
5. **Parts by dependency.** Part A of #7, #8 and #11 closed while their real-world parts waited. Without that split, three prototypes would have shown nothing.
6. **The release gate on #8.** The directory was scanned by counts, reviewed by the Director, released in writing bound to its fingerprint, and the programs refused to run without it.
7. **Reopening by supplement.** #2 has three closures and #8 has two. Each adds. No closed package was touched.
8. **Reuse of settled work.** The arithmetic ruling carried #1 into #10 and #11. The normalizer from #8 Part A anchored Parts B and C. The reader from #9 was reused in #10.
9. **The Engineer's honesty.** He marked a criterion FAIL when my contract could not be met as written, reported his own slips first, and refused to work around a safety check that stopped him seeing directory values.
10. **The Director's own hands, guided.** The Excel walkthrough and the review of flagged directory lines were each done one step at a time and took little of his time.

## 5. The QA Lead's own mistakes

These are the ones I can evidence from this session and its records. Each has the guard I would now apply.

| # | Mistake | Prototype | Guard |
|---|---|---|---|
| 1 | My counts-only script read a title row as the header, so its official output was wrong for every count. The Engineer found it and left my script unchanged | #2 | Test a QA script on a fixture shaped like the real file's first rows, not only on a clean table |
| 2 | I told the Engineer to cover "section 4G of the Director's brief". He was never given the brief | #2 | A contract cites only what is inside the QA inputs package |
| 3 | I asked for a matrix against "the Architect's list" and did not supply the list. The Engineer marked the criterion FAIL, correctly | #11 | Same guard. This was the second time |
| 4 | My preparation said a tool was installed on the Engineer's machine. It was not | #10 | State where each fact about a machine was read |
| 5 | Two acceptance criteria could not be met as written | #10 | Walk every criterion against the rules before issuing |
| 6 | Rule-card wording defects, found by the QA Executor | #10 | A blind reader finds what the author cannot |
| 7 | The return path had no intake requirement; the Excel checklist missed a step | #10 | Trace each human step end to end on paper first |
| 8 | I wrote a reopening assessment before I had the file or the stakeholder's words | #8 | Ask for the source before assessing it |
| 9 | Early figures from a loose script (18, 2,146) differed from the formal ones (17, 2,144) and had already been quoted | #8 | Label an early number exploratory every time it is written |
| 10 | My closure said 278 results were silent errors. 258 were silent; 20 were flagged. The Architect caught it | #8 | Every narrative number is a number in a table |
| 11 | I told the Engineer to leak-scan closed files he could not change. 113 of his 118 hits were noise | #8 | Scope a check to what can be fixed |
| 12 | I promised a database in one prompt and ruled it out in the next | #8 | Decide the environment before the first prompt |
| 13 | My contract said a part had "no gate" and also "same code for both". They conflict | #8 | Say each rule once |
| 14 | An observation I designed could not show the difference it was built to show | #11 | Run the observation on the fixtures and look at it before issuing |
| 15 | Fifteen unclear rules that no fixture exercised | #11 | For each rule, name the fixture that exercises it, or mark it unexercised |
| 16 | My December closure counted 1,536 back-dated additions and named only the 138 corrections as the open question | #2 | Ask of every count: is this the same problem as the one I am reporting |
| 17 | The contract tested UPDATE and DELETE on published data and not INSERT | #4 | List every way a state can change, then test each |
| 18 | I overstated to the Director what two prototypes would together prove | #1, #3 | Say what a prototype shows and stop |

Most of these are one error in different clothes: **a document that was wrong about the actual state of something, or that pointed at something the reader did not have.** The previous campaign's journal reached the same conclusion.

## 6. Lessons

1. **A prototype's product is a finding, not code.** The best closures were short lists of what is now known, what is not, and who must decide.
2. **PARTIAL is a real answer.** #2 and #11 are both PARTIAL and both did everything that could be done. The Director said it plainly: do not manufacture a PASS.
3. **Outside dependencies are the schedule.** The Director said he hates how much the prototypes depend on one stakeholder's answers. The split into parts is the only defence found. Model everything that can be modelled, and hold the rest in a register with counts.
4. **Permission is evidence, and it has kinds.** #2 moved through "blocked by the publisher's terms", "verbal and relayed", and "a reproduction of written correspondence that covers weekly downloads". Each record said exactly which.
5. **Real data needs ceremony, once.** The gate on #8 took four steps from the Director and bought a result nobody has to qualify.
6. **Numbers must be labelled by what they measure.** A directory tested against itself is not claims accuracy. A made-up vendor is not a vendor.
7. **Data tells you things the documents do not.** The stated Friday effective day for new drugs did not appear in 14 weeks of lists. A unit mismatch between two vendors was invisible to the calculator.
8. **The same gap keeps appearing.** The unit a price is quoted in is unknown for AAC (#2), unsettled for FUL (#3, #4), and invisible in vendor data (#11). It is one open business question, not three.
9. **The cheapest environment wins.** #8 Parts B and C, #9, #10 and #11 used no database. The ones that did needed a waiver, guards and a second server on my side.
10. **Agreement between AI seats proves consistency, not correctness.** It never settles a pharmacy rule.

## 7. Director interventions that changed the outcome

- The arithmetic ruling (1 December).
- The isolation waiver and its conditions.
- Adding a live Liberty test, then pausing it instead of forcing it.
- Ruling that #12 Part B's empty sandbox be set up at once instead of carried to deployed verification.
- Proceeding on relayed permission for #2, recorded as exactly that.
- Refusing to do the ten-case exercise himself because neither he nor Coach is a pharmacy-domain expert, and assigning the QA Executor.
- Two file-specific exceptions for the PBM directory, each bound to the file's fingerprint and worded so they cannot be read as a confirmation nobody gave.
- "A technically justified PARTIAL verdict is perfectly acceptable."
- Holding all stakeholder questions for one consolidated review after the holidays.

## 8. Some numbers

| Measure | Value |
|---|---|
| Prototypes | 12: 11 closed, 1 paused |
| Closed with no rework on the first complete candidate | #8 Parts B and C, #11 |
| Reopened and closed again | #2 (twice), #8 |
| Used a database | #1, #4, #6, #7, #8 Part A, #12 |
| Used real outside data | #2, #3, #8 Parts B and C, #12 (a payment sandbox) |
| Business decisions registered on #8 | 29, with 18 questions for the stakeholder |
| Business questions registered on #11 | 10, plus 3 from the Engineer |
| Planted defects named in #11's contract | 18, all caught |
| Stage 0 points on #11 | 17 at Stage 0 and 3 later, none blocking, all against the contract |

## 9. Open at the end of the campaign

| Item | Owner |
|---|---|
| #7 live Liberty test | Director, pending Frank |
| #11 Part C, a real vendor's feed | Frank's vendor choice, then a new contract |
| #10 business validation, and the cosmetic polish run before the stakeholder package goes out | Director; Frank and Heather |
| The consolidated business review across prototypes | Director, after the holidays |
| A two-request check of the Alabama static page before permanent collection | Director ruling |
| The original of the agency email | Director, from Frank or Coach |
| Retention of the AAC workbooks, the PBM directory and its release file in VM scratch | Director |
| Any work on real claims or patient data | A separate Director ruling |
| Automatic retry after an outage and a real payment signature check | Deployed verification |

## 10. Source records

All under `LABS/PROTOTYPES/` in the project unless noted.

| Record | What it holds |
|---|---|
| `PROTOTYPING_PLAYBOOK.md` | The method, written from this campaign |
| `CYPH_P7_PROTOTYPES_QA_DOCTRINE_JOURNAL.md` | Doctrine candidates for the sift |
| `SESSION_HANDOFF_FRIDAY_2026-12-17.md`, `SESSION_HANDOFF_FRIDAY_2026-12-22.md` | State between sessions |
| `DIRECTOR_RULING_PROTO_MATH_VECTORS_NUMERIC_ARITHMETIC_2026-12-01.md` | The arithmetic ruling |
| `DIRECTOR_WAIVER_PROTO_MATH_VECTORS_ISOLATION_2026-12-01.md` | The isolation waiver |
| `QA_LEAD_CLOSURE_PROTO_…` for each prototype | Verdicts, checks, findings, limits |
| `QA_LEAD_SUPPLEMENTAL_CLOSURE_PROTO_AAC_HISTORY_2026-12-23.md` | #2 final |
| `QA_LEAD_CLOSURE_PROTO_PBM_SHEET_PARTS_BC_2026-12-23.md` | #8 final, version 1.1 |
| `QA_LEAD_CLOSURE_PROTO_REFERENCE_VENDOR_2026-12-24.md`, `PART_C_READINESS_…` | #11 |
| `QA_LEAD_PAUSE_AND_RESTART_BRIEF_PROTO_LIBERTY_LIVE_2026-12-11.md` | How to restart #7 |
| `LABS/REPLAN/CYBER_PHARMA_8_PHASE_PLAN_v3_0.md`, section 11 | The prototype programme as planned |

---

## Glossary

- **AAC, FUL, WAC** — three reference prices: Alabama's average acquisition cost, the federal upper limit, and wholesale acquisition cost.
- **Candidate** — a handoff package offered for verification.
- **Counts-only** — a program that reports how many, never which values.
- **Hidden set** — test data the Engineer never sees.
- **Planted defect** — a deliberate bug used to prove a test can fail.
- **Release gate** — the steps before any real source may be analysed.
- **Self-match** — running a directory's own rows through the matcher.
- **Stage 0** — the Engineer's challenge of the contract before building.
- **Supplemental closure** — a closure that adds to an earlier one without replacing it.
