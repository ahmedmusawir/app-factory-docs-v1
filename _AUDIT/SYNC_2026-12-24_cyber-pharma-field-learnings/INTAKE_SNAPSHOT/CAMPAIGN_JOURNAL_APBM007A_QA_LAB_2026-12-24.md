# Cyber Pharma campaign journal — APBM-007A (Payment Portal backend, "money in")

Date written: 2026-12-24, Asia/Dhaka. Covers 10–16 November 2026.
Author: Friday — reviewing Architect for 007A planning (10–13 Nov), then QA Lead for 007A (13–16 Nov).
Purpose: an append-ready campaign entry for the first APBM run on a production project, written from this lab's record. It does not claim that any repository journal or Factory playbook has been edited. Doctrine proposals are in the companion file `CYBER_PHARMA_P7_APBM007A_DOCTRINE_JOURNAL.md`.

## 1. Campaign disposition

- **Gate Q issued 16 Nov 2026, about 15:00: PASS WITH KNOWN RISK.** Every listed risk was accepted by the Director.
- **Certified pair:** OwedBook `c976968b20ee724f7390d5e0e008215f50ab6f25`, Payment Portal `54a56b55ea7c72783d17d06ff45cd27b5426803f` (product `6ed09ffc05685a163833cb68fcae4383c67ae349`), both on `qa/apbm-007a`.
- **Contract:** pack v1.0 as amended by Spec Amendment A1 and erratum E-A1-1. Approved plan SHA-256 `2ffbfd8b12b195b06b0e278f2fd487904d338bb0fda2de4c738fbdb2d6c39672`. Final QA package `Q4_REVIEW_a05`, SHA-256 `e700ab73ea2eb42e7329f8d508a84e35ddeb795e025bb1106e5d93f627ba4f4b`.
- **Post-certification changes:** three UI changes (U-1 navigation highlight, U-2 OwedBook admin billing fields, U-3 password show/hide) were merged with 007A under the Director's written acceptance (option B). They are not QA-certified. The QA Lead had recommended merging the certified bytes first (option A).
- **Merge:** Director-reported in the 007B lab on 16 Nov — OwedBook merged by GitHub PR #10, Payment Portal pushed to main. This lab did not inspect those receipts. Capture them read-only from the repositories rather than relying on this journal.
- **Deployment:** none. Standing Director ruling: no deployment before 007B.

## 2. Seats and how they worked

| Seat | Who | Role in 007A |
|---|---|---|
| Director | Tony | All rulings, sole Git committer, relay between every seat, the human in the Director walk |
| Chief Architect | JARVIS (GPT chat) | Authored the pack (v0.1 → v0.2 R1 → v1.0) and the repair instructions |
| Reviewing Architect, then QA Lead | Friday (Claude chat, this lab) | Reviewed plan, E1 returns and E2 return; from 13 Nov approved the QA plan, adjudicated findings, certified |
| Engineer | Claudy (Claude Code) | E1 recon inside the module, E2 build, repairs r02–r06 |
| QA Executor | Cody (Codex) | Q1 recon and plan, Q2 and Q4 runs, read-only verification during the Director walk, cleanup |

The Director moved every message by copy-paste between four seats. That cost is the main reason the lessons below emphasise fewer round trips.

## 3. Chronology

**10 Nov — choosing the module.** The lab opened as "review APBM-004". Reading the 8-Phase Plan v3.0 showed that "004" was only the next number, not a scope. The Director chose the Payment Portal backend (Phase 7) so Coach would have something real to test. He split it into 007A (owner signs up, pays, is provisioned, gets access, billing) and 007B (Add Store, staff, admin actions, ownership transfer), saying he would "rather be slow than wrong". Early recon across three repos (new portal repo, Stripe learning app, OwedBook) ran before the pack.

**11 Nov — business rules and decisions.** Coach and Frank answered the portal questions in Slack. Decisions settled that day: one account, one subscription, many stores; USD 99 first store plus 49 each additional, as one graduated price; NPI required and unique, plus a permanent internal store ID; owner-only billing; one admin per store; APA through a server-allowlisted code. A store-sale letter went to Coach and Frank: identity first, and any later billing-structure change is a separate project. One sign-in across both apps by automatic handoff, with distinct cookie names per app. Everything was consolidated into `LABS/APBM-007/APBM007_DECISIONS_2026-11-11.md` for JARVIS to author from. Plan v0.1 was reviewed; pack v0.2 R1 followed.

**12 Nov — E1 inside the module.** E1 recon is built into the APBM; there is no separate prep run (a Director correction to the reviewer). Six E1 review returns (a01, r2–r6) were reviewed. Sign-in email moved to Resend through the Supabase SMTP settings, with a confirm-button template. Redirect allowlists use exact entries, not wildcards. SCRATCH identities were verified. Migrations 0053–0060 were applied to DEV. Pack frozen at v1.0.

**13 Nov — E2 accepted, QA begins.** Engineering return r02 was accepted as factual. The Director switched Friday from reviewer to QA Lead and released Cody on Q1.
- Q1 a01: HOLD with nine amendments. Cody's source reading found F-Q1-01 — handled-but-unmapped Stripe events were recorded "ignored" and answered 200, so a paid owner could silently go unprovisioned.
- Director rulings: repair F-Q1-01; defer the test-clock seam and live failed-renewal journey to 007B; in-app reminder banner plus notification record now, email in 007B; one new DEV identity for the new-owner journey; no deployment before 007B.
- Repair r02 committed. Q1 a02 approved with eleven amendments, including an entry gate (B1) and a whole-run stop rule (B11).
- Q2 stopped twice: STOP-001 (the SCRATCH reset script would delete Auth identities) and STOP-002 (registration could not reach review). The Director challenged why Q2 kept stopping. The QA Lead traced both stops to her own added rules and issued a run-to-completion rule. Inbox-dependent checks were moved to a later Director walk so Q2 could run unattended.

**16 Nov — repair loop to certification.**
- Q2 a01 adjudicated FAIL: F-Q2-001 (registration blocks review, HIGH) and F-Q2-002 (cancellation undo with both fields set, LOW-to-MEDIUM).
- Process reset by Director instruction: the QA Lead re-read the QAM, QA, RRM and APBM playbooks in full, confirmed "repairs stay on the QA branch" and "continuous Q2", and withdrew six of her own earlier instructions (record: `LABS/APBM-007/QA_LEAD_PROCESS_RESET_2026-11-16.md`).
- r03 repair. Q4 a01 stopped on identity (stale served build). Q4 a02 found F-Q4-001 (lost Stripe answer plus a new-key retry duplicates provider objects); live work was blocked on a stale Portal build and a missing listener. Standing preflight-first rule issued.
- Q4 a03: F-Q2-001 closed in three engines.
- r04 repair. Q4 a04: two sandbox purchases and the one approved identity. F-Q4-003 (a paid new owner got no account or store, HIGH), F-Q4-002 (same-key retry after edit returns a stale-revision Checkout), F-Q4-004 (access email 429). Pair FAIL.
- Director ruling: one more identity and one more purchase, spent last; preserve the stuck paid operation as a recovery test.
- r05 repair. Q4 a05: real-SCRATCH concurrency proof passed; the stuck paid operation was recovered by the operator command, idempotent on rerun; a fresh live purchase provisioned once with one email.
- Director walk, done manually after an Executor-driven attempt failed: every journey passed.
- Gate Q issued. Director chose to fix three UI items now (r06) under option B. Cleanup prompt issued. Closeout and merge followed (§1).

## 4. Findings and how each closed

| ID | What it was | Severity | Closed by |
|---|---|---|---|
| F-Q1-01 | Unmapped or unsettled webhook events recorded "ignored" and acknowledged | Acceptance failure | r02: six required behaviours; unit and real-SCRATCH proofs; operator recovery of a real stuck paid operation |
| F-Q2-001 | New registrant bounced to `/register/owner`, never reached review | HIGH | r03; three engines, both themes, 375 and 1440 |
| F-Q2-002 | `undoCancellation` cleared only one of two cancellation fields | LOW–MEDIUM | r03; Director live: Stripe portal cancel, app undo, Stripe read-back both fields clear |
| F-Q4-001 | Lost provider answer plus new-key retry created a second customer and session and marked the first unpaid without proof | MEDIUM | r04; real SCRATCH with a parameter-comparing stand-in |
| F-Q4-002 | Same-key retry after a draft edit returned the earlier revision's Checkout | MEDIUM | r05; real SCRATCH, same and different key |
| F-Q4-003 | Concurrent webhook and poll runs: a just-created identity was reclassified as pre-existing, and provisioning refused | HIGH | r05: per-call lease owner, leased writes, identity provenance marker; real-SCRATCH concurrency; live purchase; operator recovery |
| F-Q4-004 | Access email 429 from Supabase Auth under the same concurrency | MEDIUM | r05 single-claim email; live email accepted; OWNER_2 provisioned on sign-in |
| U-1 to U-3 | Navigation highlight, admin billing fields, password eye | UI, from the Director walk | r06, Director-accepted (option B), not QA-certified |

Pattern: three of seven findings sat in the money path's concurrency and idempotency, and none was visible in engineering's dev-mode testing. Live sandbox purchases on production builds were what exposed them.

## 5. Accepted limitations at certification

1. Full DEV restore not demonstrated (Director option B).
2. AC-004 graded on reused engineering rehearsal plus independent read-only verification. The SCRATCH reset and seed scripts create or delete Auth identities, so no independent reset was run.
3. Real Supabase Auth crash coverage (T-017) simulated only.
4. Live failed-renewal journey with a test clock (O-1) and reminder email (O-2) deferred to 007B. Required before production billing.
5. Mission Control outside 007A scope by ruling.
6. Placeholder Terms, Privacy, support address and price-consent wording accepted for local only. Must be resolved before staging.
7. Natural Stripe listener HTTP answers not captured; durable ledger rows are the evidence.
8. Exact email count and request-level Stripe mutation count not fully ledgered. At least 3 emails against a ceiling of 8; purchase objects ended exactly at their ceilings.
9. Sign-in links requested from the generic portal form are not in the notification ledger.
10. Stripe idempotency keys last at least 24 hours; a later retry could create a second unpaid session.
11. Not exhausted: keyboard-only journey through every step, the full theme-by-viewport matrix on every screen, and the promotion-change variant of F-Q4-002.

## 6. Effort and loop metrics

| Measure | Count |
|---|---|
| Engineering returns after E2 | 5 (r02–r06) |
| QA packages returned | 12: Q1 a01, a02; B1 a01; Q2 STOP-001, STOP-002, Q2 a01; Q4 a01–a05; cleanup |
| Whole-run stops caused by QA Lead-added rules | 2 (STOP-001 framing, STOP-002 via B11) |
| Environment stops on stale builds or missing tools | 3 (Q4 a01 identity, Q4 a02 build and listener, Chromium missing in a05) |
| Live sandbox purchases | 3 (budget raised once by ruling) |
| New DEV identities | 2 (second by ruling) |
| Director walk | One session, about 40 minutes, 5 journeys, all passed |
| Time from E2 acceptance to Gate Q | About 3 working days, including a weekend pause |

## 7. What worked

- **E1 inside the pack.** Recon findings (Supabase default privileges, `generateLink` creating users, Stripe portal behaviour) became pack requirements before code existed.
- **Consolidated decisions record.** One file of Director, business and architect decisions gave the pack author a single source.
- **Cody's source reading in Q1** found F-Q1-01 before any test ran.
- **Repair on the QA branch with Engineering's commit kit:** literal pathspec files, a manifest with blob IDs, a verifier after staging and after commit, rehearsal in throwaway clones, and a byte-copy of QA's uncommitted files proven unchanged afterwards. The Director ran many commit blocks with zero Git accidents.
- **Preserving a failed live artifact.** The stuck paid operation became the real AC-038 operator-recovery proof instead of being cleaned up.
- **Spending one-time budget last.** The final new-identity purchase ran only after the concurrency fix was proven on SCRATCH.
- **The manual Director walk.** The QA Lead gave one plain step at a time and Cody verified each step read-only ("check step N"). It found real UI issues and closed F-Q2-002 live.
- **Production builds for QA.** F-Q2-001 surfaced only in the production build.

## 8. What went wrong, and who owned it

QA Lead-owned, recorded honestly:
- **Invented stop rules and ceremonies.** B11 ("stop on any high-severity finding") contradicted QAM §10. The B1 entry gate added a Lead-confirmation stop that QAM §8–10 does not ask for. The SCRATCH reset condition stopped the whole run instead of one item. Root cause: issuing process instructions from memory instead of reading the playbooks first. Corrected by the 16 Nov reset.
- **"Continue on everything else" when the served build was stale.** The Q4 binding let Cody work for about 20 minutes before the Director heard the Portal was stale. Fixed by the preflight-first rule.
- **Decision latency.** The fix-or-accept question on F-Q4-001 was asked four times across messages while other work waited.
- **Lab boundary.** A 007B kickoff prompt was drafted in the 007A lab; the Director has a dedicated 007B lab.
- **Communication.** An early dense, jargon-heavy style; wrong test inboxes named once; role labels ("second owner") the Director could not map to real inboxes during the walk.
- **Overstated blockers and estimates.** A Frank confirmation was called a gate when Coach had already said to build from the Slack thread. Early time estimates were optimistic against the Engineer's factory-terms estimate.
- **Cast file path.** The Executor first proposed the credential file inside a repository (ignored, but still inside); corrected to a private folder.

Environment and process friction:
- The Director's apps were started in dev mode and later restarted without rebuilding. The served build lagged the commits twice.
- Low disk space removed Playwright's Chromium cache mid-run.
- The r02 repair switched both checkouts back to the engineering branch and fast-forwarded the QA branch. Nothing diverged, but it was contrary to RRM §7 and was not repeated.
- An Executor-driven browser session for the Director failed (page not found, no idea which login to use); the manual walk replaced it.
- Naming collision: the QA Lead's hold amendments "A1–A9" and Engineering's "Spec Amendment A1" coexisted; later Lead amendments used a "B" prefix.

## 9. Carried items

| Item | Disposition | Owner |
|---|---|---|
| O-1 live failed-renewal and grace journey with test clock | Deferred to 007B by ruling | 007B lab |
| O-2 reminder email delivery | Deferred to 007B | 007B lab |
| O-3 placeholder legal and support text | Staging precondition | Director, Architect |
| Restore rehearsal | Not demonstrated | Director decision before production |
| Email and Stripe mutation ledgering, listener HTTP capture | Evidence gaps to instrument | Next module's QAM |
| Retained DEV, SCRATCH and Stripe sandbox fixtures | Listed by ID at cleanup; deletion awaits Director ruling | Director |
| Merge receipts (PR #10 and portal main) | Director-reported, not inspected here | Read-only capture |
| Central doctrine sync | This journal plus the doctrine journal are intake only | DocSet Sync owner |

## 10. Sources

Records kept in the project under `LABS/APBM-007/`: decisions record (11 Nov); QA Lead decisions on Q1 a02, the B1 gate, the Q2 stops, the process reset, adjudications of Q2 a01, Q4 a02 and Q4 a04; Director rulings on the retest allowance and post-certification UI changes; and the QAM certification of 16 Nov. QA and engineering ZIP packages are identified by SHA-256 in those records. Governing playbooks read on 16 Nov: QAM v1.0, QA v1.2, APBM v1.0 (module snapshots) and RRM v1.0 (project copy).
