# Cyber Pharma — pre-Phase 5 prototype campaign — QA doctrine journal

**Version:** 1.0 · **Date:** 24 December 2026 (Asia/Dhaka)
**Author:** the QA Lead (Friday) · **Requested by:** the Director (Tony)
**For:** the Factory doc-set intake and sift
**Covers:** twelve prototypes run in the lab "QA: CyPh New Plan - P7 - PROTOTYPES", 30 November to 24 December 2026

---

## 1. What this is, and its limits

This journal holds only what should change in the Factory's own playbooks. The story is in the companion file, `QA_CAMPAIGN_JOURNAL_PROTOTYPES_P7.md`. The method, written out as a candidate playbook, is `PROTOTYPING_PLAYBOOK.md`.

- Every entry is a **candidate**. Nothing here amends a playbook. The sift and the Director decide.
- Each entry says where its evidence is and whether the Director already ruled on it during the campaign.
- Entry IDs (`PDC-nn`) are local to this file. The sift renumbers.
- It is written from the QA Lead's seat. The Architect's own journal, if one is written, is separate and is not restated here.
- **Evidence limit.** I ran #2's reopening, #10, #8's reopening and #11 in this session. For the other prototypes I worked from their closure records and the session handoffs. I did not see the product repositories or any product database.

**Status words used below**

| Word | Meaning |
|---|---|
| RULED | The Director ruled this during the campaign. Proposed here for the Factory at large |
| PRACTISED | Done in the campaign and it worked. Not yet a written rule |
| PROPOSED | The QA Lead's proposal from a failure or a near miss |

---

## 2. The short list

If the sift takes only five things, take these.

1. **PDC-01** — The Factory needs a Prototyping Playbook. It has none.
2. **PDC-04** — The QA Lead writes independent expected results, a hidden set and planted defects before the Engineer builds.
3. **PDC-08** — A contract cites only what the Engineer has been given. Second campaign in a row for this family of error.
4. **PDC-11** — The release gate for any real source file.
5. **PDC-16** — Honest dispositions: PARTIAL, BLOCKED, PAUSED and DEFERRED are valid closures, and statements about made-up data never stand in for statements about real data.

---

## 3. Entries

### A. The method

#### PDC-01 — Add a Prototyping Playbook to the build methodology

- **Status:** PROPOSED (the Director asked for it on 24 December)
- **What happened:** The plan called for eleven proofs of concept, each with a question, a target, permitted effects and a consuming module. The Factory doc set had no playbook for running one. The method was worked out in the lab over twelve prototypes.
- **Proposed rule:** Adopt `PROTOTYPING_PLAYBOOK.md` as a Tier 3 document. A prototype is not a module: no module identity, no QAM, no Gate Q, no Gate D.
- **Touches:** `03_BUILD_METHODOLOGY/`; `SOFTWARE_FACTORY_PLAYBOOK.md` phase vocabulary; `ARCHITECT_PLAYBOOK.md`; `QA_PLAYBOOK.md` (a note that prototype closures are not certificates).
- **Evidence:** the candidate playbook; every closure under `LABS/PROTOTYPES/`.

#### PDC-02 — The QA Lead's lifecycle for a prototype

- **Status:** PRACTISED on every prototype from #8 onward; RULED in part (the Architect's briefs assigned preparation to the QA Lead)
- **What happened:** The order that worked: initiation brief, preparation and reconciliation, Director rulings, contract, Stage 0, build, independent verification, closure. Where preparation was skipped or thin, the contract contradicted an earlier ruling or named something that was not true of the machine.
- **Proposed rule:** Preparation is a named stage with its own record. It recovers every source, reconciles older documents against later rulings in writing, and lists what earlier prototypes already settle.
- **Touches:** the playbook, section 4.
- **Evidence:** `QA_LEAD_PREP_PROTO_…` records for #9, #10, #11; `QA_LEAD_REOPEN_ASSESSMENT_…` for #2 and #8.

#### PDC-03 — Stage 0: the Engineer challenges the contract before building

- **Status:** PRACTISED
- **What happened:** Every Stage 0 report found real defects in a contract. On #11 the Engineer raised 17 points, none blocking, and was allowed to keep building what was unaffected. No round trip was lost.
- **Proposed rule:** The Engineer's first deliverable is a written challenge: contradictions, anything unbuildable, anything where two readings give different numbers, and every disagreement with the issued expected results. A minor ambiguity is stated, the closest reading taken, and work continues. A defect that makes the expected results wrong is a stop.
- **Touches:** `ENGINEER_PLAYBOOK.md` (Plan Mode already covers intent; this names the output); the playbook, section 4.
- **Evidence:** Stage 0 reports in the #8, #10 and #11 packages.

#### PDC-04 — Independent expectations first

- **Status:** PRACTISED
- **What happened:** From #1 onward the QA Lead built her own reference and issued expected files. On #8 and #11 she added a hidden set and named planted defects in the contract. Both closed with no rework and byte-identical results.
- **Proposed rule:** Before the Engineer starts, the QA Lead holds: a reference checked against an already-banked result; expected files for the issued set; a hidden set; a wrong-expectation control; and a list of planted defects, each already shown to be catchable by the fixtures. The Engineer records fixture hashes before any code runs.
- **Touches:** the playbook, section 6; `QAM_PLAYBOOK.md` (the same idea is available to module QA where a calculation is involved); `TESTING_PLAYBOOK.md`.
- **Evidence:** #1 closure (30,000 random claims); #4 closure (14,916 lookups); #8 and #11 closures.

#### PDC-05 — Split every prototype into parts by dependency

- **Status:** RULED (the Architect's briefs for #7, #8 and #11 and the Director's instruction not to wait for outside parties)
- **What happened:** Part A of #7, #8 and #11 closed while the real-world parts waited on a stakeholder or a vendor.
- **Proposed rule:** Part A is the rules on made-up data and depends on nothing. Parts that need a real source, a real system or a contract are separate and are graded separately. Nobody asks a stakeholder for what a fixture can model.
- **Touches:** the playbook, section 7.2; `ARCHITECT_PLAYBOOK.md`.
- **Evidence:** #7 Part A closure and pause brief; #8 addendum 02; #11 contract.

#### PDC-06 — A fresh Engineer session for each prototype

- **Status:** RULED (the Director's standing practice from #8 Part A)
- **Proposed rule:** Each prototype starts in a new Engineer session with a self-contained prompt and one inputs ZIP. Nothing is assumed from an earlier session.
- **Touches:** the playbook, section 8; `ENGINEER_PLAYBOOK.md`.
- **Evidence:** session handoffs of 17 and 22 December.

#### PDC-07 — The smallest environment that answers the question

- **Status:** PRACTISED; one failure
- **What happened:** The prototypes that used a database needed an isolation waiver, guard scripts and a second server on the QA Lead's side. #8 Parts B and C, #9, #10 and #11 used plain Python and nothing else. On #8 the QA Lead promised a database in one prompt and ruled it out in the next.
- **Proposed rule:** The contract names the environment and why. A database is used only when the question is about database behaviour.
- **Touches:** the playbook, section 8.
- **Evidence:** the isolation waiver of 1 December; #8 closure, finding QF-B4.

### B. Contracts and instructions

#### PDC-08 — A contract cites only what the reader has been given

- **Status:** PROPOSED. Same family as QDC-01 and QDC-04 of the previous campaign's journal.
- **What happened:** On #2 the QA Lead told the Engineer to cover a section of a brief he never received. On #11 she asked for a matrix against "the Architect's list" and did not supply it; the Engineer marked the criterion FAIL, correctly. The previous campaign recorded files named but not present, three times.
- **Proposed rule:** Every document a contract or prompt names is inside the inputs package, and the package's own index lists it. Before issue the author searches the contract for every reference to another document and ticks each against the package.
- **Touches:** `HANDOFF_PACKAGE_PLAYBOOK.md`; the prompt engineering manual; the playbook, section 5.
- **Evidence:** #2 closure finding QF-B6; #11 closure finding QF-V1.

#### PDC-09 — Say each rule once, and name the fixture that exercises it

- **Status:** PROPOSED
- **What happened:** Most Stage 0 findings were two sentences about the same rule that disagreed, or a rule that no fixture exercised. On #11, fifteen of twenty points were of the second kind.
- **Proposed rule:** A rule is stated in one place and referred to elsewhere. For each rule the contract names the fixture that exercises it, or marks it "not exercised" so the reader knows it is untested.
- **Touches:** the playbook, section 5; the acceptance spec template.
- **Evidence:** #8 findings QF-B2, QF-B3; #11 Stage 0 report.

#### PDC-10 — Self-contained instructions, as text and as a file

- **Status:** RULED (the Director's standing instruction)
- **Proposed rule:** Every next-step message carries the full prompt, names its recipient, and is also delivered as a file. The Director confirms the inputs are in the folder with a picture before pasting.
- **Touches:** `QAM_PLAYBOOK.md` section 6; the playbook, section 13. Agrees with QDC-04.
- **Evidence:** every `ENGINEER_PROMPT_…` record.

### C. Real data, permission and privacy

#### PDC-11 — The release gate for a real source file

- **Status:** RULED for one file (rulings R-1 to R-7 of 23 December). Proposed as the standard.
- **What happened:** The PBM directory was confirmed by a file-specific Director exception, placed in private scratch, scanned by a counts-only program, reviewed by the Director at the flagged lines, released in a file carrying its SHA-256, and read only by programs that check that file first. The gate's refusal was demonstrated on stand-ins.
- **Proposed rule:** The six steps of the playbook's section 7.3, in order, for any real source in any prototype or module. An exception is recorded as an exception, bound to the file's fingerprint, and never worded as a confirmation nobody gave.
- **Touches:** the playbook; `QA_PLAYBOOK.md` privacy section; the Director's D-2 ruling on real data.
- **Evidence:** `QA_LEAD_RECORD_PROTO_PBM_SHEET_REOPEN_RULINGS_2026-12-23.md`; the privacy scan prompt and return; #8 closure.

#### PDC-12 — Nothing real leaves, and a program proves it

- **Status:** RULED
- **What happened:** No value from the directory appears in any package. A sanitization check searched every file for every distinct real value and reported only file, line and source column. The QA Lead's first scope for it included closed files that could not be changed, which produced 113 hits of noise.
- **Proposed rule:** Outputs from real data carry counts, line-number identifiers and listed vocabulary only. A sanitization check over every new file is a required criterion. Its scope is what can be fixed.
- **Touches:** the playbook, section 7.4; `HANDOFF_PACKAGE_PLAYBOOK.md`.
- **Evidence:** #8 closure, criteria on sanitization; finding QF-B1.

#### PDC-13 — Expected results for real data are never shipped

- **Status:** PRACTISED
- **What happened:** On #8 the QA Lead computed the real-directory results privately, issued only the made-up ones, and compared on delivery. They matched byte for byte.
- **Proposed rule:** As stated. The private comparison is the independent check; shipping the answers would end it and would move real-derived data.
- **Touches:** the playbook, section 6.
- **Evidence:** #8 closure, section on checks.

#### PDC-14 — Classify permission by its evidence and by the activity

- **Status:** RULED (the Architect's brief and Director rulings of 23 December)
- **What happened:** #2 was blocked by a publisher's terms, reopened on a verbal permission relayed through two people, and finished on a reproduction of written correspondence. The Director instructed that the evidence no longer be called verbal, and that uncertainty about archive collection and commercial use be kept.
- **Proposed rule:** A record of permission states its kind (verbal and relayed; a reproduction of writing; an authenticated original) and which activities it covers (one-time download, recurring collection, archive collection, commercial use, redistribution). Permission for one activity is not carried to another. No seat gives a legal view.
- **Touches:** the playbook, section 7.5; the reference manual for outside data sources, if one is written.
- **Evidence:** `QA_LEAD_SUPPLEMENTAL_CLOSURE_PROTO_AAC_HISTORY_2026-12-23.md`.

#### PDC-15 — A fixed request plan for any collection from a public source

- **Status:** RULED for one run (17 December)
- **What happened:** One run: 17 requests, 60 seconds apart, no retries, no redirects followed, fixed addresses, a ledger, a hash on arrival. All 14 lists arrived.
- **Proposed rule:** As the playbook's section 7.5. A further live request needs its own ruling with the exact request, the reason, the limits and the expected evidence.
- **Touches:** the playbook.
- **Evidence:** `PROTO_AAC_HISTORY_COLLECTION_RELEASE_2026-12-17.md`; the R0 acceptance record.

### D. Verdicts and records

#### PDC-16 — Honest dispositions, and statements that must not blur

- **Status:** RULED ("A technically justified PARTIAL verdict is perfectly acceptable. Do not manufacture a PASS." "Do not force a PASS.")
- **What happened:** #2 closed BLOCKED, then PARTIAL, then PARTIAL on narrower grounds. #7 is PAUSED. #11 is PARTIAL with one part DEFERRED. #10 is TECHNICALLY CLOSED with business validation pending. Each summary on #11 separates four statements: the internal design, made-up data, real vendor data, production readiness.
- **Proposed rule:** Adopt the disposition vocabulary of the playbook's section 11. Every summary page separates the four statements, each with its own status. A result on made-up data, or on a source tested against itself, is never called accuracy.
- **Touches:** the playbook; `QA_PLAYBOOK.md` section 11 (verdict vocabulary: a note that prototype dispositions are a separate set).
- **Evidence:** #2, #7, #10 and #11 closures.

#### PDC-17 — Reopen by supplement; never edit a closed package

- **Status:** RULED
- **What happened:** #2 and #8 were reopened. Each got an addendum to its contract and a new closure that adds to the earlier one. No closed package was changed. When the QA Lead's own closure was found wrong, it was reissued as version 1.1 stating what changed.
- **Proposed rule:** As stated. A closed package's checksum is the record.
- **Touches:** the playbook, section 11; `HANDOFF_PACKAGE_PLAYBOOK.md`.
- **Evidence:** #8 closure version 1.1; #2 supplemental closure.

#### PDC-18 — Every number in a verdict's narrative is a number in one of its tables

- **Status:** PROPOSED
- **What happened:** The QA Lead's #8 closure said 278 results were silent errors. The evidence showed 258 silent and 20 flagged. The Architect's review caught it.
- **Proposed rule:** As stated, and the Architect's review of a closure is a standing step before the Director's disposition.
- **Touches:** the playbook, section 10; `QAM_PLAYBOOK.md` certification section, as its own track decides.
- **Evidence:** #8 closure, finding QF-B6.

#### PDC-19 — Exploratory numbers are labelled until reproduced

- **Status:** PROPOSED
- **What happened:** Early figures from a loose script (18 keys, 2,146 rows) were quoted before the contract's own rules gave 17 and 2,144.
- **Proposed rule:** A number from an early look carries the word "exploratory" wherever it is written. When the formal number differs, both are reported with the reason.
- **Touches:** the playbook, section 7.6.
- **Evidence:** #8 reopening assessment and closure.

#### PDC-20 — Fix prototype numbers at the start

- **Status:** PROPOSED
- **What happened:** One prototype is #8 in its contract, four addenda and two closures, and #12 in the index.
- **Proposed rule:** The Architect's index assigns numbers once, before the first contract. Signed records that carry a wrong number stand as issued and are explained, not edited.
- **Touches:** the playbook, section 2.
- **Evidence:** `QA_LEAD_CLEANUP_RECORD_PROTO_STRIPE_REUSE_12_2026-12-15.md`.

### E. Business decisions and stakeholders

#### PDC-21 — Experimental baselines and a decisions register

- **Status:** RULED ("Business decisions go to a written register, never settled by engineering.")
- **What happened:** Where the records did not decide a point, the contract set a marked baseline and ran the alternatives as variants. #8 ended with 29 decisions and 18 stakeholder questions, each with the count that makes it matter. #11 ended with 10 and 11.
- **Proposed rule:** As the playbook's section 12. The register separates what a stakeholder said, quoted, from how the team read it.
- **Touches:** the playbook; `ARCHITECT_PLAYBOOK.md`; the acceptance spec template (open decisions with evidence).
- **Evidence:** the registers in the #8 and #11 packages.

#### PDC-22 — Consolidate stakeholder questions; drafts stay drafts

- **Status:** RULED (the Director's final disposition on #8)
- **Proposed rule:** Questions are held and consolidated across prototypes for one review. A prepared request to an outside party is a draft until the Director sends it. No seat contacts a stakeholder or vendor.
- **Touches:** the playbook, section 12.
- **Evidence:** the Director's disposition of 23 December; the vendor information request in the #11 package.

#### PDC-23 — AI agreement is not domain correctness

- **Status:** RULED (the Director's rulings for #10)
- **What happened:** The Director declined to act as the domain reviewer, assigned a blind exercise to the QA Executor, and ruled that agreement between AI seats does not establish pharmacy-domain correctness, that his visual approval does not establish calculation correctness, and that disagreements are not settled by majority.
- **Proposed rule:** Record these three sentences in the Factory's QA doctrine. Technical closure and business validation are separate statuses.
- **Touches:** `QA_PLAYBOOK.md`; `SOFTWARE_FACTORY_PLAYBOOK.md`.
- **Evidence:** the Director's rulings D-RS1 to D-RS13; #10 closure.

### F. Design findings with reach beyond one prototype

These are recorded here because several prototypes reached them independently. They are for the module contracts, not the playbooks.

#### PDC-24 — Keep every delivery; never overwrite; look up as of a date

- **Status:** PRACTISED in #4 and #11
- **Finding:** Reference data that is replaced in place cannot answer "what did we believe on that day". Both prototypes kept every accepted delivery and made the current view a pure function of them.
- **Touches:** the Phase 4 contract.
- **Evidence:** #4 and #11 closures.

#### PDC-25 — The unit a price is quoted in is one open question, not three

- **Status:** PROPOSED
- **Finding:** The billing unit is not evidenced for AAC (#2), is unsettled for FUL (#3, #4), and two vendors quoting the same product in different units produce a difference the calculator cannot see (#11).
- **Touches:** the consolidated business review; the Phase 4 and Phase 5 contracts.
- **Evidence:** #2 supplemental closure; #4 closure (OD-3); #11 closure.

#### PDC-26 — An identifier missing on the claim is where silent errors come from

- **Status:** PROPOSED
- **Finding:** On #8, rows tested without their network identifier resolved to a wrong payer type without any flag far more often than with one. On #11, a ten-digit drug code with no separators cannot be padded safely.
- **Touches:** Phase 5 import rules: an unresolved identifier stays unresolved and is counted.
- **Evidence:** #8 closure (the no-Network test); #11 contract, NDC rule.

---

## 4. What the campaign says about doctrine already in force

| Doctrine | What the campaign showed |
|---|---|
| The Director is the sole committer | Held. No prototype committed or pushed anything |
| The PHI wall | Held. No patient data in any prototype. One real source was used, under a written exception and a gate |
| QDC-01, state where each fact was read | Still not habit. Mistakes 2, 3 and 4 of the campaign journal are this error |
| QDC-04, orders travel as files | Held, and extended: prompts are also pasted in full |
| First failures are kept | Held by the Engineer throughout |
| One-shot runs | Held for the one live collection |
| Verification on a second machine and version | Held. It found nothing version-dependent, which is itself a finding |

## 5. Suggested order for the sift

1. PDC-01 with PDC-02 to PDC-07: together they are the playbook.
2. PDC-08, PDC-09, PDC-18: they address the QA Lead's recurring errors.
3. PDC-11 to PDC-15: real data and permission.
4. PDC-16, PDC-17, PDC-21 to PDC-23: verdicts and decisions.
5. PDC-24 to PDC-26: to the Architect for the Phase 4 and Phase 5 contracts.

## 6. Source records

All under `LABS/PROTOTYPES/` in the project.

| Record | What it holds |
|---|---|
| `QA_CAMPAIGN_JOURNAL_PROTOTYPES_P7.md` | The narrative, the board, the QA Lead's mistakes with guards, lessons |
| `PROTOTYPING_PLAYBOOK.md` | The candidate playbook |
| `QA_LEAD_CLOSURE_PROTO_…` for each prototype | Verdicts and findings |
| `CONTRACT_PROTO_…` and addenda | The contracts as issued |
| `QA_LEAD_RECORD_PROTO_PBM_SHEET_REOPEN_RULINGS_2026-12-23.md` | Rulings R-1 to R-7 |
| `DIRECTOR_RULING_PROTO_MATH_VECTORS_NUMERIC_ARITHMETIC_2026-12-01.md` | The arithmetic ruling |
| `DIRECTOR_WAIVER_PROTO_MATH_VECTORS_ISOLATION_2026-12-01.md` | The isolation waiver |
| `SESSION_HANDOFF_FRIDAY_2026-12-17.md`, `…_2026-12-22.md` | State between sessions |

---

## Glossary

- **Baseline, experimental** — a choice the contract makes because the records do not decide, marked so a person can change it.
- **Disposition** — how a prototype ends: closed, partial, blocked, paused, or with a part deferred.
- **Hidden set** — test data the Engineer never sees.
- **Planted defect** — a deliberate bug used to prove a test can fail.
- **Release gate** — the steps before any real source may be analysed.
- **Sift** — the Factory step that collects doctrine candidates, removes duplicates and sends conflicts to the Director.
- **Stage 0** — the Engineer's challenge of the contract before building.
