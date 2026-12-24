# Cyber Pharma — ABM007_FINAL and CUSTOMER_FEEDBACK_RWO_01 — QA doctrine journal

**Version:** 1.0 · **Date:** 24 December 2026 (Asia/Dhaka)
**Author:** the QA Lead (Friday) · **Requested by:** the Director (Tony)
**For:** the Factory doc-set intake and sift
**Covers:** the first ABM run on a production project, from the engineering handoff on 24 November to closure on 5 December 2026

---

## 1. What this is, and its limits

This journal holds only what should change in the Factory's own playbooks. The story of the campaign is in the companion file, `QA_CAMPAIGN_JOURNAL_ABM007_FINAL.md`.

- Every entry is a **candidate**. Nothing here amends a playbook. The sift and the Director decide.
- Each entry says where its evidence is and whether the Director already ruled on it during the campaign.
- Entry IDs (`QDC-nn`) are local to this file. The sift renumbers.
- It is written from the QA Lead's seat. The Architect's journal carries DC-001 (the Director's walkthrough inside Q2) and DC-002 (regression strategy). This file does not restate them; it adds to them where the campaign tested them.
- **Evidence limit.** I worked from the packages, returns and reports relayed to me, and from two reads of alpha's public build pages. I did not see the repositories, the databases or the cloud console. Where a fact was only reported to me, the entry says so.

**Status words used below**

| Word | Meaning |
|---|---|
| RULED | The Director ruled this during the campaign. Proposed here for the Factory at large |
| PRACTISED | Done in the campaign and it worked. Not yet a written rule |
| PROPOSED | The QA Lead's proposal from a failure or a near miss |

---

## 2. The short list

If the sift takes only five things, take these.

1. **QDC-01** — A document that states a fact about disk, a commit, a setting or a rule must say where that fact was read. Most of the QA Lead's errors in two campaigns were this one error.
2. **QDC-02** — A returned package is not a finished Q2. Three questions decide it.
3. **QDC-09** — A fix that is switched on by a runtime setting is not delivered by a deploy. Before deploying, list every setting the release needs and whether the deploy file carries it.
4. **QDC-05** — Build proof means the release's own build command and the strict builder, run by QA.
5. **QDC-12** — Settle each repository's route to `main` at Q1, by reading its rules.

---

## 3. Entries

### A. How the QA Lead and the Executor work

#### QDC-01 — State where each fact was read

- **Status:** PROPOSED
- **What happened:** Across this campaign and the work order, the QA Lead recorded nineteen of her own mistakes. By her count thirteen were documents that were wrong about the actual state of something: ports the apps accept, a script's required argument, which build command the release uses, a repository's merge rule, a file's presence in a folder, the commits a day-old prompt compared against.
- **Proposed rule:** Any instruction, plan or verdict that asserts a fact about a file, commit, setting, script, port or repository rule names where it was read: the file and line, the command, or the report. If it was not read, it is written as an assumption and the first step of the instruction is to check it.
- **Touches:** `QAM_PLAYBOOK.md` sections 8 and 9; the QA Lead standing requirements; the prompt engineering manual.
- **Evidence:** QA campaign journal, sections 3, 8 and 9.3.

#### QDC-02 — When Q2 is complete

- **Status:** RULED (the Director has enforced the one-shot rule three times; the three questions are the QA Lead's guard)
- **What happened:** The first package came back with 35 of 55 checks blocked by the QA Lead's own port instruction. The Lead treated the package as a completed Q2 and drafted a repair prompt. The Director stopped it.
- **Proposed rule:** Q2 is complete only when no check is blocked or unrun for a reason that could be resolved without changing the product. Before any message that names the Engineer or a repair, the QA Lead answers in writing:
  1. Is any check blocked or unrun for a reason that is not a product defect? Then resolve the stop and resume.
  2. Is a planned human walkthrough still pending inside Q2? Then Q2 is open.
  3. Would the repair unblock testing? That is still not a reason; find a way to keep testing first.
- **Exception path, also RULED:** the Director may authorize an early, bounded repair in writing. He did once, for two findings, when his walkthrough had to move a day.
- **Touches:** `QAM_PLAYBOOK.md` sections 10 and 11.
- **Evidence:** QA campaign journal section 8; `ENGINEER_PROMPT_REWORK_01_…`.

#### QDC-03 — The entry check proves one real sign-in at the exact addresses

- **Status:** PRACTISED
- **What happened:** The apps accept sign-in only at fixed local addresses. A kickoff that chose other ports blocked every signed-in check. After the fix, every kickoff and every stack build sheet carried "one real sign-in completes on each app at these addresses" as an entry condition, and no run was blocked that way again.
- **Proposed rule:** The preflight for any run that needs a session includes one real sign-in, through the app's own flow, at the exact addresses the run will use, before the first test. Ports are taken from the app's own address rules, never chosen for convenience.
- **Touches:** QAM preflight template; `QAM_PLAYBOOK.md` section 8, check 4.
- **Evidence:** Track 1 first and resumed packages; both walk-stack build sheets.

#### QDC-04 — Orders travel as files with a one-line start

- **Status:** PRACTISED
- **What happened:** Long pasted prompts and files named but not present cost time in three campaigns. What worked: the order is a file in a known folder; the Director pastes one line pointing at it; he sends a picture of the folder first. That picture caught a missing file twice.
- **Proposed rule:** After Q1, each instruction to the Engineer or the Executor is a file with a fixed name in a known folder, started by one stable line. The sender lists the exact filenames the recipient will read. The Director confirms they are present before pasting.
- **Touches:** `QAM_PLAYBOOK.md` section 6; `HANDOFF_PACKAGE_PLAYBOOK.md`.
- **Evidence:** QA campaign journal 3.7 and 9.3 item 19.

#### QDC-05 — Build proof is the release's build command and the strict one

- **Status:** PROPOSED
- **What happened:** OwedBook's tests, typecheck and lint were green while one production builder failed: a route file exported a helper, which the framework forbids. The other builder, the one the deploy uses, passed. Engineering's evidence had not included a production build. The QA Lead then misreported the effect, because she had not asked which command failed.
- **Proposed rule:** Engineering's completion evidence and QA's Part A both run (a) the exact build command the deployment uses and (b) the strictest builder available, and report both exit codes with the command text. A framework rule that only one builder enforces gets its own scan.
- **Touches:** `ENGINEER_PLAYBOOK.md` completion duties; `TESTING_PLAYBOOK.md`; QAM manifest template.
- **Evidence:** finding T1-F-01; rework return section 4a; Q4 verification V-1.

#### QDC-06 — Keep testing through a broken build, and label it

- **Status:** RULED for this campaign (the Director allowed development mode for one pass)
- **What happened:** With the strict build failing, the Executor ran OwedBook in development mode, labelled every result, and found the remaining issues. One repair round followed. Every labelled result was then proven again on production builds before the certificate.
- **Proposed rule:** When a defect blocks the required runtime mode, the QA Lead may ask the Director for a labelled degraded pass so the run can finish. Results from it never support a certificate by themselves. The plan names the re-proof that follows the repair.
- **Touches:** `QAM_PLAYBOOK.md` section 10; the runtime-mode rule (production builds in QA).
- **Evidence:** Track 1 resumed package; `QA_EXECUTOR_PROMPT_Q4_PRODUCTION_REPROOF_…`.

#### QDC-07 — When the Executor declines a check

- **Status:** PROPOSED
- **What happened:** The Executor twice declined one security test as unsafe, although it used synthetic local accounts. The QA Lead did not ask a third time. The question was closed by related checks plus the Director's read of the live setting.
- **Proposed rule:** A declined check is recorded as BLOCKED with the Executor's reason. The QA Lead may clarify once. After a second refusal she plans other evidence or carries the question as an open risk. She does not reword the request to get it through.
- **Touches:** `QAM_PLAYBOOK.md` section 11.
- **Evidence:** checks E-8 in both Track 1 packages; Gate D verdict section 5.

#### QDC-08 — Re-read any prompt before reusing it

- **Status:** PROPOSED
- **What happened:** A prompt written on one day was issued the next, after the candidate had moved. Its preconditions named the old commits. The Executor stopped correctly.
- **Proposed rule:** A prompt carries the date and the candidate it was written against. Before reuse, the sender checks every identity and precondition in it against the current state, or reissues it.
- **Touches:** QA Lead standing requirements.
- **Evidence:** sandbox stage 2 stop report of 4 December.

### B. Release and deployment

#### QDC-09 — A setting-gated fix is not delivered by a deploy

- **Status:** PROPOSED. This is the most valuable finding of the campaign.
- **What happened:** The customer's first complaint was fixed by a new email path that is switched on by two runtime settings. The deploy file sets neither. A plain deploy would have shipped the fix switched off, and the inviter would still have been told "Invitation email sent". The Engineer's preparation-only deployment bundle found it before the deploy. A second trap sits behind it: the deploy step replaces the service's whole settings list, so every later deploy switches the fix off again.
- **Proposed rule:**
  1. Before any deployment, Engineering lists every setting the release reads that the previous release did not, and for each one: whether the committed deploy files carry it, and what the app does when it is missing or wrong.
  2. A feature switched by a setting reports its live state on the app's build-information page, in a word a person can read.
  3. If the deploy files do not carry a needed setting, the release record carries a standing warning until they do, and that file change is scheduled as its own release.
- **Touches:** `DEPLOYMENT_PLAYBOOK.md`; `ENGINEER_PLAYBOOK.md`; the acceptance spec template (a "how do we know it is on" line for any switched feature).
- **Evidence:** deployment bundle sections 0, 3 and 7; Gate D verdict section 1.

#### QDC-10 — A preparation-only deployment bundle, then a deployed-verification plan

- **Status:** PRACTISED
- **What happened:** Before the deploy the Engineer wrote one bundle, running nothing: the migration commands with expected output and stop conditions, the required order and why, the settings, the deploy commands, read-only smoke checks, rollback, and what cannot be undone. The QA Lead reviewed it against QA's evidence and wrote the Gate D plan on top: decisions for the Director first, then the order, then the checks on the deployed system.
- **Proposed rule:** A release that includes a database change or a new setting gets both documents before the first command. The bundle states plainly what cannot be undone. The plan opens with the decisions only the Director can make.
- **Touches:** `DEPLOYMENT_PLAYBOOK.md`; Gate D section of `QA_PLAYBOOK.md`.
- **Evidence:** `CUSTOMER_FEEDBACK_RWO_01_DEPLOY_BUNDLE.md`; `QA_LEAD_GATE_D_PLAN_…_2026-12-04.md`.

#### QDC-11 — Someone records the deploy while it happens

- **Status:** PROPOSED
- **What happened:** At closeout the Engineer could verify the result of the deployment and none of the run: no revision names, no times, no name for the new secret, no record that the quiet window was kept. He marked each unverified, correctly.
- **Proposed rule:** Each deployment has a named recorder. The record holds, by name and never by value: what ran before, the commands run, the revision names, the times, any secret or setting created, and the smoke results. The migration tool's console output is saved with its receipts.
- **Touches:** `DEPLOYMENT_PLAYBOOK.md`.
- **Evidence:** Engineer's closeout return, section 3.

#### QDC-12 — Settle the route to main at Q1

- **Status:** PROPOSED
- **What happened:** The certificate, an amendment and the Gate D plan gave three different accounts of when records are committed and how `main` moves. A fast-forward was then refused: one repository's `main` accepts changes only by pull request, which always creates a new commit. The other repository accepts a fast-forward. Nobody had read the rules.
- **Proposed rule:** Q1 recon reads each repository's branch rules and records the route to `main`: fast-forward, or pull request with which merge method, and who must approve. The certificate's conditions quote that route. Where the route creates a new commit, the proof is equal tree fingerprints with the certified commit.
- **Touches:** `QAM_PLAYBOOK.md` sections 8 and 14; `RRM_PLAYBOOK.md` section 7.
- **Evidence:** certificate Amendment 01; closure record section 1.

#### QDC-13 — Deploy the certified commit; file the records afterwards

- **Status:** RULED (the Director accepted the sequence in Amendment 01)
- **What happened:** Committing records before deploying would have put a new commit on top of the certified one, so the live build would report a commit that is not on the certificate. Records sit in a folder that is never uploaded. The sequence used: deploy the certified commits; one records-only commit after Gate D; a guard in the commit command that refuses any path outside the records folders and proves no product file differs from the certified commit.
- **Proposed rule:** Deploy exactly the certified commits. Records are committed once, after deployed verification, behind a path guard and a diff against the certified commit.
- **Touches:** `QAM_PLAYBOOK.md` section 14.
- **Evidence:** Amendment 01; the two closeout commits.

#### QDC-14 — Certify by content when the Director commits last

- **Status:** PRACTISED, twice
- **What happened:** Rework was verified while uncommitted. The Executor fingerprinted every file, built only from matching copies, and supplied a read-only check. After the commit the check showed nothing missing, extra or changed, and the evidence carried with nothing rerun.
- **Proposed rule:** Make this a named, standard method in the QAM playbook, with its three parts: the manifest, building only from matching copies, and the after-commit check.
- **Touches:** `QAM_PLAYBOOK.md` sections 9 and 11.
- **Evidence:** QA campaign journal 4.3 and 9.4.6; Q4 verification package.

### C. Planning and scope

#### QDC-15 — A hold and a bounded work order for customer feedback

- **Status:** RULED
- **What happened:** Customer feedback arrived after a certificate and before a deploy. The Director held the deploy, had every item triaged, and released one work order on the existing QA line with the same gates. The QA Lead's first deployed-verification draft had deferred customer items by default; the Director rejected it.
- **Proposed rule:** Feedback from a customer tester between certification and deployment triggers a hold, a triage of every item with a cause traced in source, and a Director ruling on scope. No item is deferred by a planning document. The work order reuses the module's QA line and QAM.
- **Touches:** `RRM_PLAYBOOK.md`; the ABM playbook, as its own track decides.
- **Evidence:** `QA_LEAD_PREDEPLOY_TRIAGE_AND_REPAIR_PROPOSAL_…_2026-12-02.md`.

#### QDC-16 — Split the plan by what each check depends on, and carry forward in writing

- **Status:** RULED (the Director carried the provider journeys to Gate D in writing)
- **What happened:** The plan was split into checks that need no payment provider and checks that do. The first ran at once on isolated stacks. The second waited on setup that proved long, and the Director carried it to deployed verification with a written ruling. The certificate named the risk in one sentence.
- **Proposed rule:** A QA plan groups checks by external dependency. A group that cannot run before certification is carried forward only by a written Director ruling that names the journeys and the gate. The certificate states what it does not cover.
- **Touches:** `QAM_PLAYBOOK.md` sections 9 and 14.
- **Evidence:** Q2 plan version 2; Gate Q certificate sections 5 and 6.

#### QDC-17 — Decide where provider journeys run when the contract is written

- **Status:** PROPOSED. Second campaign in a row.
- **What happened:** A separate QA payment sandbox was created and four setup stages were planned. One and a half ran. No journey ever ran there. The journeys ran on alpha, where the provider was already wired. The earlier campaign had recorded the same lesson.
- **Proposed rule:** The acceptance contract names, for every journey that needs a provider event, the environment where it will run and what must exist there. If that environment does not exist when QA starts, the journey is assigned to the gate where it does.
- **Touches:** ABM and APBM pack authoring; `STRIPE_SUBSCRIPTIONS_PLAYBOOK.md` section on testing.
- **Evidence:** QA campaign journal 4.8 and 9.4.3.

#### QDC-18 — A separate stack for the Director's walkthrough

- **Status:** PRACTISED. Extends DC-001.
- **What happened:** The Engineer built a second local stack only for the Director: its own containers, ports, people and pharmacies, prepared states made through the database's own functions and labelled so, and a build sheet with six entry checks. The Director walked production builds while QA ran beside him.
- **Proposed rule:** Where the walkthrough and automated QA would share data, the walkthrough gets its own stack and a build sheet. The sheet states the commits, the build mode, the addresses, how each prepared state was made, and what could not be done.
- **Touches:** DC-001; QAM human-check template.
- **Evidence:** both walk-stack build sheets; `ENGINEER_PROMPT_WALK_STACK_…`.

#### QDC-19 — After Q1, one coordinator for both seats

- **Status:** RULED (the Director has given this instruction in successive campaigns)
- **What happened:** The Director had the QA Lead instruct the Executor and the Engineer directly from Q1 approval to certification. The Architect returned for the walkthrough record and the closeout. Fewer hops meant fewer lost answers.
- **Proposed rule:** Record this as an allowed operating mode in the QAM and RRM playbooks, with its limits: the QA Lead scopes repairs to adjudicated findings and never repairs product code; the Architect still owns the contract.
- **Touches:** `QAM_PLAYBOOK.md` section 3; `RRM_PLAYBOOK.md` section 2.
- **Evidence:** Director's instructions of 26 November and 3 December.

### D. Security and privacy findings with reach beyond this product

#### QDC-20 — Sign-in secrets in addresses reach logs

- **Status:** PROPOSED. One part is an open risk accepted for test data only.
- **What happened:** The one-time sign-in secret travels in the link's address. It appeared in the development server's request log, in the development server's trace file, and in the hosting platform's request log. The first was closed with one framework setting. The second stays on development machines. The third is accepted by the Director for alpha with test data only and must be closed before real customer data.
- **Proposed rule:** For any link that carries a secret: QA counts occurrences in every log the request passes through, in both run modes, using a sink that stores no secret. The release record names each place it can land. Before real customer data, the hosting platform's logs and anything connected to them are checked.
- **Touches:** the authentication manual; `QA_PLAYBOOK.md` privacy section; `DEPLOYMENT_PLAYBOOK.md`.
- **Evidence:** findings T1-F-02, T1-F-03, R-1, R-2, GD-2.

#### QDC-21 — Scripts that read the real settings file are run by the Director

- **Status:** RULED for this campaign
- **What happened:** The repository's migration tool reads connection settings from the real local settings file, which no agent may open. The Director ran the three commands himself.
- **Proposed rule:** State in the QAM and deployment playbooks which tools read real settings files, and that those are run by the Director or under a written, one-time exception. QA builds use their own settings files with names only ever reported, never values.
- **Touches:** `QAM_PLAYBOOK.md` section 12; `DEPLOYMENT_PLAYBOOK.md`.
- **Evidence:** SCRATCH release sheet, decision D-S1; Gate D plan Part 2.

---

## 4. What the campaign says about doctrine already in force

| Doctrine | What the campaign showed |
|---|---|
| DC-001, the Director's walkthrough inside Q2 | Confirmed three times over. His walkthroughs found the header and footer faults, the phone overflow, and on alpha the sign-in page with no way out. None was found by automation. Keep it mandatory |
| One-shot Q2 | Held in `ABM007_FINAL`. Broken once by the QA Lead in the work order and caught by the Director. QDC-02 is the guard |
| One writer at a time | Held. Tested once over shared ports and resolved through the Director |
| First failures are kept | Held throughout by the Executor |
| DC-002, regression strategy | Not advanced. No maintained regression pack exists yet (REG-001 is open). Each campaign rebuilt its own probes |
| Central playbook sync for DC-001 and DC-002 | Still open at closure |

## 5. Suggested order for the sift

1. QDC-01, QDC-02, QDC-03: they change how every QA run starts and ends.
2. QDC-09, QDC-10, QDC-11, QDC-12, QDC-13: they change how a release reaches a live environment.
3. QDC-05 and QDC-20: they add checks Engineering and QA both run.
4. The rest record practice that already works.

## 6. Source records

All are in the project under `LABS/ABM007_FINAL/` or `LABS/CUSTOMER_FEEDBACK_RWO_01/`. The QA and engineering records are also committed in both repositories.

| Record | What it holds |
|---|---|
| `QA_CAMPAIGN_JOURNAL_ABM007_FINAL.md` | The narrative, the QA Lead's nineteen mistakes with guards, lessons, timelines |
| `QAM_CERTIFICATION_ABM007_FINAL_GATE_Q_2026-11-28.md` | First certificate |
| `QAM_CERTIFICATION_CUSTOMER_FEEDBACK_RWO_01_GATE_Q_2026-12-04.md` and Amendment 01 | Second certificate and the sequence correction |
| `QAM_GATE_D_VERDICT_CUSTOMER_FEEDBACK_RWO_01_2026-12-05.md` | Deployed-verification verdict, revision 2 |
| `QA_LEAD_GATE_D_PLAN_CUSTOMER_FEEDBACK_RWO_01_2026-12-04.md` | The deploy order and the checks on alpha |
| `QA_LEAD_CLOSURE_CUSTOMER_FEEDBACK_RWO_01_2026-12-05.md` | Final identities and everything open |
| `QA_LEAD_REVIEW_RETURN_03_AND_Q2_PLAN_V2_…` and Amendment 01 | The plan split into tracks |
| The Engineer's deployment bundle and closeout return | Settings, order, rollback; what was and was not recorded |
| The Architect's campaign journal and Gate D sheet | DC-001, DC-002; both alpha sessions |

---

## Glossary

- **Build information** — a page each app serves showing which commit is running and the state of any switched feature.
- **Candidate** — the pair of commits under QA.
- **Certificate** — the QA Lead's Gate Q verdict for an exact candidate.
- **Content manifest** — a fingerprint of every file, used to identify work that is not yet committed.
- **Deployed verification, or Gate D** — checks on the live environment after a deploy.
- **Route file** — a file that defines a server address; the framework restricts what it may export.
- **Sift** — the Factory step that collects doctrine candidates, removes duplicates and sends conflicts to the Director.
- **Tree fingerprint** — one value that identifies every file in a commit. Equal values mean identical files.
- **Walk stack** — a separate local stack built only for the Director's walkthrough.
- **Work order** — a bounded set of repairs with its own QA, run on the module's existing QA line.
