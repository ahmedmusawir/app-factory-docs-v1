# Cyber Pharma P7 doctrine journal — APBM-007A lessons for DocSet Sync intake

Date: 2026-12-24, Asia/Dhaka. Prepared by Friday (007A reviewing Architect, then QA Lead) for Tony.
Type: proposed standing-doctrine updates from the first APBM run on a production project. This is an intake artifact. It does not claim the Factory DocSet is patched.

## How to read this

- **Standing** — proposed as a reusable Factory rule.
- **Engagement-specific** — a 007A Director ruling. Recorded so the sift step does not mistake it for a general rule.
- **Technical** — a provider or platform fact for the reference manuals, not a process rule.
- **Already in flight** — later labs (007B, ABM007_FINAL) carried a version of this lesson. The sift step should merge rather than duplicate.

Governing versions read on 16 Nov 2026: QAM_PLAYBOOK v1.0, QA_PLAYBOOK v1.2, APBM_PLAYBOOK v1.0 (module snapshots), RRM_PLAYBOOK v1.0 (project copy).

Version gaps for the sync owner:
- The 007A module `GOVERNING/` folder carried no RRM snapshot.
- The APBM playbook cites QA playbook v1.1, while the snapshot is v1.2.

## Authority classification

These 007A rulings are engagement-specific. Do not generalise them:
- Mission Control outside 007A scope.
- Placeholder legal text accepted for local QA.
- Option B: post-certification UI changes accepted by the Director.
- The extra identity and purchase allowance.
- Live renewal and reminder email deferred to 007B.
- Restore accepted as not proven.

The standing rules below are what those rulings taught.

---

## D-01 — The QA Lead reads the governing playbooks before issuing process instructions

**Standing.** Suggested homes: QAM_PLAYBOOK.md §§6–11, QA_PLAYBOOK.md (QA Lead authority).

Before writing an approval, release, binding or stop instruction, the QA Lead reads the current QAM, QA, RRM and APBM text that governs it, not memory or summaries. The QA Lead may not add stop types, entry gates or confirmation ceremonies the playbooks do not define. A QA Lead amendment that narrows or widens a playbook rule names the section it departs from and why.

Evidence: B11 ("stop on any high-severity finding") contradicted QAM §10 and caused STOP-002. The B1 entry gate added a Lead-confirmation stop outside QAM §§8–10. Both were withdrawn in the 16 Nov process reset.

Already in flight: the 16 Nov "standing expectation for the QA Lead seat".

## D-02 — Q2 and Q4 run to completion; stops are the QAM §11 list, applied to affected work only

**Standing.** Suggested home: QAM_PLAYBOOK.md §§10–11.

A product failure, of any severity, is a finding: record it, mark dependent checks BLOCKED with the finding ID, and continue all unaffected work. Only the eight QAM §11 stop types (identity, contract, environment, auth, authority, instrument, evidence, privacy) stop work, and only the affected items unless isolation is impossible. A decision the Executor would otherwise ask the Lead for mid-run is taken conservatively inside the approved plan and logged as a Lead-review item for ratification.

Add an example to QAM §11 showing that an authority boundary (for example, a fixture script that would touch Auth identities) blocks that item, not the run.

Evidence: STOP-001 and STOP-002; the Director's challenge that 007A "feels like the old BIMs".

Already in flight: the 13 Nov run-to-completion rule; the 17 Nov "no rework until Q2 is completely done".

## D-03 — Preflight first, Director-owned failures reported immediately

**Standing.** Suggested homes: QAM_PLAYBOOK.md §10 (entry); QAM_PREFLIGHT template.

The first action of every QA run, within about two minutes, is a basics check:
1. Both HEADs equal the bound pair.
2. Each served app is a build of the bound commit. Compare build ID or source-map bytes; a process start time is not proof.
3. Webhook listener running, and its secret equal to the app's by in-memory comparison.
4. Private credential file present, mode 600, expected keys.
5. Database ledgers match the manifest.
6. Browser engines present.
7. Enough free disk.

If an item the Director owns fails, the Executor stops at once and sends one short message: what is missing, the exact fix, and "reply done". It is never buried in a package after other work.

Evidence: Q4 a01 identity stop; Q4 a02 stale Portal build and no listener after about 20 minutes of other work; Chromium cache lost to low disk in a05.

Already in flight: the 16 Nov standing preflight rule.

## D-04 — QA tests production builds; every new pin means rebuild and restart

**Standing.** Suggested homes: QAM_PLAYBOOK.md §10, ENGINEER_PLAYBOOK.md (handback), DEPLOYMENT_PLAYBOOK.md (local runtime).

Engineering may run in dev mode. QA always runs production builds made from the exact bound commits. Any new pin requires a rebuild and restart, because a running server serves its old build until restarted. The rebuild step in Director instructions shows the build finishing before the start command.

Evidence: F-Q2-001 was invisible in Engineering's dev-mode testing and appeared in the production build. Two later stops came from restarts without rebuilds.

Already in flight: the 13 Nov runtime mode rule.

## D-05 — Engineering handback includes a production-build happy-path walk

**Standing.** Suggested homes: ENGINEER_PLAYBOOK.md, APBM_PLAYBOOK_v1_0.md (E2 exit), ENGINEERING_HANDOFF template.

For every new or changed user journey, the engineering handback includes one full walk on a production build that asserts the final rendered page and the stored state, not a router call or a unit mock. Focused unit tests are claims, not journey proof.

Evidence: F-Q2-001 (clear-then-navigate race). The r06 browser walk caught two cursor bugs in the password toggle that its unit tests could not see.

## D-06 — Repairs stay on the QA branch, with one active writer per checkout

**Standing; confirms RRM §7.** Suggested homes: RRM_PLAYBOOK.md §7, QAM_PLAYBOOK.md §11, APBM_PLAYBOOK_v1_0.md §4.

Once a candidate enters `qa/<module>`, every repair, retest, certification and closeout continues on that branch. No switch back to the engineering branch and no fast-forward dance.

While the Engineer writes, the Executor is paused or strictly read-only (DB and provider reads, answers in the terminal, no file writes). The Engineer byte-copies the Executor's uncommitted files to a private backup and proves them unchanged after the repair.

Evidence: the r02 repair switched both checkouts back and fast-forwarded. Nothing diverged, but it was contrary to RRM §7 and not repeated in r03–r06. A read-only Executor request during r06 let certification proceed in parallel without a writer conflict.

## D-07 — The commit kit: literal manifests, verifier, rehearsal

**Standing; strengthens APBM-003 D-05.** Suggested homes: HANDOFF_PACKAGE_PLAYBOOK.md, ENGINEER_PLAYBOOK.md, engineering commit-handoff template.

Every engineering return ships a commit kit:
- product and records pathspec files;
- a manifest with change kind, git blob ID and SHA-256 per path;
- a verifier run after staging and after committing;
- a guard on branch name and exact HEAD;
- `GIT_LITERAL_PATHSPECS=1` and `--pathspec-from-file`, never a blanket add;
- the Executor's paths excluded by construction;
- an expected count of remaining uncommitted paths;
- a rehearsal of every block in throwaway clones.

The Director receives the blocks verbatim, one per repository, run in order.

Evidence: about a dozen Director commit blocks across r02–r06 with zero Git accidents.

## D-08 — One-time effects are budgeted, cumulative and spent last

**Standing.** Suggested homes: QAM_PLAYBOOK.md (effect capsule), QAM_RISK_REQUIREMENTS template.

Effects that can be spent only once are spent on the final repaired candidate, after the lower-layer proofs for that candidate pass: new Auth identities, sandbox purchases, real emails. Ceilings are cumulative across runs and visible in every package's effect ledger. Extending a ceiling takes a Director ruling naming the exact allowance and when it may be used. The Engineer never consumes QA's allowance.

Evidence: the first identity and two purchases were spent on a candidate that then failed F-Q4-003, so a second allowance was needed. The fix was proven on SCRATCH before the final purchase.

## D-09 — A failed live artifact is preserved and turned into a recovery proof

**Standing.** Suggested homes: QAM_PLAYBOOK.md §14 (retention), QA_PLAYBOOK.md (evidence).

When a live journey leaves a real broken state (a paid owner with no store), QA does not clean it up or repair it by hand. It is retained by ID. After the repair, the product's own operator recovery path is exercised on it, with read-only provenance checks first and an idempotent rerun after.

Evidence: stuck operation `25acbfb9-9969-44b1-8b45-928d71f99ad6` became the AC-038 proof — provisioned once, unchanged on rerun, no new identity, email or charge.

## D-10 — Evidence layers are labelled, and stand-ins must be faithful

**Standing.** Suggested homes: QA_PLAYBOOK.md (evidence levels), TESTING_PLAYBOOK.md.

Every result names its layer:
- unit;
- real database with mocked provider;
- real provider (sandbox);
- live browser;
- deployed.

No layer stands in for another. Engineering's tests are claims. A provider stand-in must model the behaviour under test. In particular, a Stripe stand-in must refuse a repeated idempotency key sent with different parameters, as Stripe does.

Evidence: QA's first same-key control passed only because its stand-in did not compare parameters. Engineering's r04 found that real Stripe would have refused the retry.

## D-11 — Director checks: the QA Lead walks the Director step by step; the Executor verifies read-only

**Standing.** Suggested homes: QAM_PLAYBOOK.md (human checks), QA_PLAYBOOK.md (One-Walk Rule).

Human checks happen in one grouped session near the end of Q2 or Q4. The QA Lead gives one plain action at a time and names the real inbox and the expected screen. The Director sends screenshots. After each step the Executor runs a read-only verification ("check step N") and answers MATCH or MISMATCH.

The Executor does not drive a browser for the Director. Role labels ("second owner") are always translated into the real inbox. Fresh identities use plus-addresses on an inbox the Director already controls.

Evidence: the Executor-driven session failed (page not found, unclear logins). The manual walk passed all journeys in about 40 minutes and surfaced U-1 to U-3.

Already in flight: the 17 Nov Director-intervention pattern; DC-001 (Director walk inside Q2) from ABM007_FINAL.

## D-12 — Readiness gaps found in Q1 are closed in Q1, not turned into Lead gates

**Standing.** Suggested home: QAM_PLAYBOOK.md §§8–9.

The private credential file, fixture manifest, served-build proof and listener check are readiness items. The Executor closes what it can during Q1. The Director gets one batched list for what only he can do. The approved plan then starts Q2 without a further Lead confirmation step, and preflight (D-03) covers drift between approval and execution.

Evidence: the B1 gate cost a full round trip and two packages.

## D-13 — Decisions are asked once, with a recommendation, and do not stall unrelated work

**Standing.** Suggested homes: QA_PLAYBOOK.md (QA Lead), ARCHITECT_PLAYBOOK.md.

When a Director decision gates part of the work, the seat asks once:
- the options, in plain words;
- a recommendation;
- what each option costs;
- what proceeds meanwhile.

Unrelated work continues. The seat does not re-ask in every message.

Evidence: the fix-or-accept decision on F-Q4-001 was asked four times while other work waited.

## D-14 — Issuer-unique names for amendment and finding series

**Standing.** Suggested homes: QAM templates (QAM_APPROVAL, FINDINGS), APBM_PLAYBOOK_v1_0.md (amendment ledger).

Each issuer uses its own prefix:
- Engineering spec amendments: `SA-n`;
- QA Lead plan amendments: `QL-n`;
- Director rulings: `DR-n`;
- findings: `F-<shot>-nnn`.

A bare "A1" is never reused across issuers.

Evidence: the QA Lead's hold amendments "A1–A9" collided with Engineering's "Spec Amendment A1", and the Lead had to re-letter to "B".

## D-15 — Director-facing prompts are labelled, self-contained and audio-friendly

**Standing.** Suggested homes: CYBERIZE PROMPT ENGINEERING MANUAL, HANDOFF_PACKAGE_PLAYBOOK.md.

- Every paste block starts with `PASTE TO: <NAME> (<role>, <where>)`, and its text begins with that name.
- Each block is complete on its own.
- Explanation comes before the block. One terminal command per block.
- Plain language outside blocks; dense technical style only inside agent prompts.
- When a block replaces an earlier one, say so.

Evidence: repeated Director corrections, including "the 'him' must be clearly identified" and requests to slow down to one step at a time.

## D-16 — Private materials live outside repositories; cleanup is required before closeout

**Standing; strengthens APBM-003 D-06.** Suggested homes: QAM_PLAYBOOK.md §14, QA_PLAYBOOK.md (cleanup), RRM_PLAYBOOK.md §10.

Private files never live in a repository, even ignored: QA credential files, inbox maps, login sheets. Cleanup runs after the verdict and before closeout:
1. Scan every retained file and ZIP for credential values, while the source still exists.
2. Delete the QA credential file.
3. Close owned browsers and processes.
4. Remove disposable debris; keep evidence, helpers and receipts.
5. Move review ZIPs to a private archive outside the repository, keeping receipts in the repository.
6. List every retained fixture and provider object by ID.
7. Prove the cleanup changed only QA paths.

The Executor prepares the records commit kit (D-07) for the Director.

Evidence: about 9,800 uncommitted QA paths at certification. The credential file was first proposed inside the OwedBook repository.

## D-17 — Post-certification product changes need either independent QA or a named Director acceptance

**Standing; confirms APBM-003 D-03 and gives a concrete pattern.** Suggested homes: QAM_PLAYBOOK.md (certification), RRM_PLAYBOOK.md §10.

A certificate covers its exact pair only. A product change after certification goes one of two ways:
- **(A)** merge the certified bytes, and the change follows as a separate follow-up with a short independent check; or
- **(B)** the change merges with the module under a written Director acceptance that names the changes and commits, and states that they are not QA-certified.

The closeout records which route was used. The QA Lead recommends; the Director decides.

Engagement note: 007A used B for U-1 to U-3.

## D-18 — Lead dispositions are recorded in the module by the Executor at the next entry

**Standing.** Suggested home: QAM_PLAYBOOK.md (records).

The QA Lead's adjudications, rulings and certificate are issued in chat and saved to the project. The Executor transcribes them verbatim into the module's `FINDINGS.md`, `QAM_APPROVAL.md` or `QAM_CERTIFICATION.md` at the next run or at cleanup, so the repository record is complete without the Lead having file access.

## D-19 — Effect accounting is instrumented from the start

**Standing.** Suggested homes: QAM_RISK_REQUIREMENTS template, QA_PLAYBOOK.md (effects).

From the first live run, QA records:
- every outbound email, including generic sign-in link requests;
- request-level provider mutations;
- the webhook listener's HTTP answers, by running it with a persistent log.

A ceiling that cannot be counted cannot be certified as respected.

Evidence: certification limitations 7, 8 and 9.

## D-20 — One lab per module

**Standing (project practice).** Suggested home: SOFTWARE_FACTORY_PLAYBOOK.md (lab conventions).

A lab works its own module to closeout. Preparing the next module happens in the next module's lab unless the Director says otherwise. Early QA requirements for the next module may be written down and handed over, but no kickoff prompts are sent from the current lab.

---

## Technical findings for the reference manuals

These are facts, not process rules. Suggested homes: STRIPE_SUBSCRIPTIONS_PLAYBOOK.md, AUTH_MANUAL.md, DATABASE_MANUAL.md, API_AND_SERVICES_MANUAL.md.

**T-01 Stripe hosted portal cancel.** Cancelling in the hosted portal sets `cancel_at` (a date), not `cancel_at_period_end`. Mirror both. An undo must clear both: clear the flag, re-read, then clear the date if it is still set.

**T-02 Stripe idempotency.** A repeated key returns the original object only when every parameter is identical; otherwise Stripe refuses the request. Store values such as a Checkout `expires_at` before the first create and reuse them on retries. Derive keys from a durable operation ID. Keys last at least 24 hours.

**T-03 A missing local reference is not proof of non-payment.** After a lost provider answer, resume the same operation under its own keys. Release an operation as unpaid only on provider proof (session expired and unpaid).

**T-04 Webhooks and status polls advance provisioning concurrently.** A lease owner must be unique per call, never per process. Writes are conditional on still holding the lease. A newly created identity carries a server-set provenance marker (for example, the operation ID in `app_metadata`), so a concurrent run cannot reclassify it as a pre-existing account. Prove it with a real-database concurrent harness.

**T-05 Handled-but-unmapped webhook events.** Never record them "ignored" with HTTP 200. Distinguish owned, foreign and unresolved. Pending is retryable; busy is not processed; duplicates respect the recorded outcome; answer 200 only when a durable retry exists. Provide an exact-ID operator recovery command that preserves history.

**T-06 Stripe Checkout.** Disable Adaptive Pricing per session for a single-currency quote (the sandbox showed BDT). Verify the session total against the server quote before showing it. Always pass your own portal configuration ID.

**T-07 Stripe portal** disables deleting the only card on an active subscription.

**T-08 Supabase default privileges** in `public` grant new objects to `anon` and `authenticated`. Every migration revokes explicitly and asserts the catalogue state.

**T-09 Supabase `generateLink`** creates users for unknown addresses even when sign-up is disabled. Create identities explicitly with the admin create call.

**T-10 Supabase Auth returns 429** to concurrent magic-link requests for the same address. Claim the notification before sending, so only one caller sends.

**T-11 Emailed sign-in links.** GET must not redeem; show a confirm page whose button POSTs. Use exact redirect allowlist entries, never wildcards. Use distinct session-cookie names per app, even locally, so a shared session cannot hide a broken handoff.

**T-12 Clear-then-navigate race in React.** Clearing client state before `router.push` can trip a guard effect that calls `router.replace`, which wins. Navigate first, or update the loaded state with the saved result before clearing.

**T-13 Menu highlight.** A menu component's internal selection state follows the mouse and keyboard and survives navigation. Drive the "current" style from the route. Hover is an outline only. Keep a visible keyboard focus ring.

**T-14 Password show/hide.** Chrome moves the cursor to the start when an input's type is toggled, so restore the selection range. The toggle is `type="button"` with `aria-pressed` and a changing label.

---

## Crosswalk for the sift step

| Entry | Primary home | Overlaps with |
|---|---|---|
| D-01, D-02, D-12 | QAM_PLAYBOOK §§6–11 | 007A process reset (16 Nov); 007B rules (17 Nov) |
| D-03, D-04 | QAM_PLAYBOOK §10, QAM_PREFLIGHT | Pre-execution readiness (6 Nov, queued); launch-line prerequisite |
| D-05 | ENGINEER_PLAYBOOK, APBM E2 exit | — |
| D-06, D-07 | RRM §7, HANDOFF_PACKAGE_PLAYBOOK | APBM-003 D-04 and D-05 (supersede D-04's disposable-QA-branch default with RRM §7) |
| D-08, D-09, D-19 | QAM effect capsule, §14 | — |
| D-10 | QA_PLAYBOOK evidence levels | RRM §8 "tests must reach the boundary claimed" |
| D-11 | QAM human checks | DC-001 (ABM007_FINAL); 17 Nov Director-intervention pattern |
| D-13, D-15 | QA_PLAYBOOK, prompt manual | Communication preferences in the project record |
| D-14, D-18 | QAM templates | — |
| D-16, D-17 | QAM §14, certification | APBM-003 D-03 and D-06 |
| D-20 | SOFTWARE_FACTORY_PLAYBOOK | — |
| T-01 to T-14 | Reference manuals | Stripe subscriptions playbook; auth manual |

Conflict to surface to the Director: APBM-003 D-04 proposed a disposable QA branch that is not merged wholesale. RRM §7 and 007A practice are the opposite: one continuing QA branch that merges to main. Newest ruling wins (RRM §7, Director ruling RUL-02), but the sift step should record the supersession explicitly.

## Sync checklist

1. Read the current named playbooks. Reconcile; do not append duplicates.
2. Merge D-01, D-02, D-03 and D-11 with their already-in-flight versions from the 007B and ABM007_FINAL labs.
3. Put the commit kit (D-07) and preflight list (D-03) into templates, not only prose.
4. Move T-01 to T-14 into the reference manuals with dates and provenance.
5. Mark the engagement-specific 007A rulings as examples only.
6. Use placeholders for SHAs, inboxes and IDs in templates. No credentials anywhere.
7. Produce an intake disposition (adopted, modified, deferred, rejected) naming each edited document. Do not claim sync until the edits land.
