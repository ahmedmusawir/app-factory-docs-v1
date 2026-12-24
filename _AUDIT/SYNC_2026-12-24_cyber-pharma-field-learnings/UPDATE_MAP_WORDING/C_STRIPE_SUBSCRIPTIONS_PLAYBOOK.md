# DRAFT touch-list rows — STRIPE_SUBSCRIPTIONS_PLAYBOOK
- Path: 04_REFERENCE_MANUALS/STRIPE_SUBSCRIPTIONS_PLAYBOOK.md
- Live header at BASE: `> **Version:** 1.2 · **Date:** 2026-10-18 · **Status:** Active` (line 3)
- Proposed version: 1.2 → 1.3   (pattern seen in its Version History: one minor step per sync — 1.0 → 1.1 → 1.2, lines 609–611)
- Version History order in this document: newest-last (evidence: line 609 = 1.0, line 610 = 1.1, line 611 = 1.2; the new row is appended after line 611)
- Proposed Version History row (exact text, in the document's own row format; use <EXECUTION-DATE> for the date; cite the IN-2026-12-24-NNN IDs):

```
| 1.3 | <EXECUTION-DATE> | Field-learnings sync (SYNC_2026-12-24_cyber-pharma-field-learnings). §11: new sub-section "Field Notes — November 2026 (APBM-007A)" — seven dated provider field notes from one project, not standing rules. §12: new sub-section "Provider Events and Deadlines" — clock, delivery lane and environment, with the QA-plan rule owned by QAM_PLAYBOOK §8. Additions only; no existing text changed. IDs: IN-2026-12-24-027, IN-2026-12-24-028, IN-2026-12-24-029, IN-2026-12-24-030, IN-2026-12-24-031, IN-2026-12-24-032, IN-2026-12-24-033, IN-2026-12-24-050, IN-2026-12-24-052, IN-2026-12-24-079 |
```

## Row STRIPE-01
- Contributing IDs: IN-2026-12-24-027 (T-01), IN-2026-12-24-028 (T-02), IN-2026-12-24-029 (T-03), IN-2026-12-24-030 (T-04), IN-2026-12-24-031 (T-05), IN-2026-12-24-032 (T-06), IN-2026-12-24-033 (T-07)
- Placement: 04_REFERENCE_MANUALS/STRIPE_SUBSCRIPTIONS_PLAYBOOK.md:429 — under heading "## 11. Common Gotchas & Lessons Learned" (heading at line 381); directly after the last line of "### Gotcha 7: Free Tier Supabase Pauses" (heading at line 424) and before the section rule `---` at line 431.
- Anchor (exact text at BASE, quoted): "**Lesson:** Webhook-driven systems need always-on infrastructure." (line 429)
- Operation: INSERT-AFTER
- Blank-line handling: one blank line is added between line 429 and the first line of the block. The existing blank line 430 and the `---` at line 431 then follow the block's last line unchanged.
- Proposed text (exact; everything between the markers lands as written):
<<<BEGIN
### Field Notes — November 2026 (APBM-007A)

These are dated field notes, not standing rules. Recorded November 2026 (APBM-007A), on one project. Most were observed directly; where a note rests on provider documentation read at the time, or on one person's observation, it says so. The instruction sentences record the practice that project adopted. Verify each note against current provider documentation before relying on it.

**Stripe hosted portal cancel.** Cancelling in the hosted portal sets `cancel_at` (a date), not `cancel_at_period_end`. Mirror both. An undo must clear both: clear the flag, re-read, then clear the date if it is still set.

**Stripe idempotency.** A repeated key returns the original object only when every parameter is identical; otherwise Stripe refuses the request. Store values such as a Checkout `expires_at` before the first create and reuse them on retries. Derive keys from a durable operation ID. Keys last at least 24 hours. (The replay was observed. The refusal on changed parameters and the 24-hour figure were taken from provider documentation, not observed live.)

**A missing local reference is not proof of non-payment.** After a lost provider answer, resume the same operation under its own keys. Release an operation as unpaid only on provider proof (session expired and unpaid).

**Webhooks and status polls advance provisioning concurrently.** A lease owner must be unique per call, never per process. Writes are conditional on still holding the lease. A newly created identity carries a server-set provenance marker (for example, the operation ID in `app_metadata`), so a concurrent run cannot reclassify it as a pre-existing account. Prove it with a real-database concurrent harness.

**Handled-but-unmapped webhook events.** Never record them "ignored" with HTTP 200. Distinguish owned, foreign and unresolved. Pending is retryable; busy is not processed; duplicates respect the recorded outcome; answer 200 only when a durable retry exists. Provide an exact-ID operator recovery command that preserves history.

**Stripe Checkout.** Disable Adaptive Pricing per session for a single-currency quote (the sandbox showed a non-USD currency). Verify the session total against the server quote before showing it. Always pass your own portal configuration ID. (The total check is recorded as a practice; no executed check was found in the project records.)

**Stripe portal** disables deleting the only card on an active subscription. (One browser observation.)
END>>>
- Span marking:
  - Heading "### Field Notes — November 2026 (APBM-007A)" — ENGINEER-PROPOSED (the intake has no heading for this group; one sub-heading for the whole block; H3 to match the sibling "### Gotcha N" headings).
  - Lead-in paragraph ("These are dated field notes … before relying on it.") — ENGINEER-PROPOSED (the K-06 frame: dated, provenance, verify clause, stated once for the block instead of seven times; the sentence "The instruction sentences record the practice that project adopted" is added so the imperative wording inside the verbatim notes is not read as a timeless rule).
  - "**Stripe hosted portal cancel.** …" — INTAKE-VERBATIM (T-01), except the local ID "T-01" is dropped from the bold title.
  - "**Stripe idempotency.** …" — INTAKE-VERBATIM (T-02), local ID dropped from the title.
  - "**A missing local reference is not proof of non-payment.** …" — INTAKE-VERBATIM (T-03), local ID dropped.
  - "**Webhooks and status polls advance provisioning concurrently.** …" — INTAKE-VERBATIM (T-04), local ID dropped.
  - "**Handled-but-unmapped webhook events.** …" — INTAKE-VERBATIM (T-05), local ID dropped.
  - "**Stripe Checkout.** …" — INTAKE-VERBATIM (T-06), local ID dropped, with ONE substitution: "(the sandbox showed BDT)" → "(the sandbox showed a non-USD currency)". See translations.
  - "**Stripe portal** disables …" — INTAKE-VERBATIM (T-07), local ID dropped.
- Translations flagged (K-07):
  1. T-06: "(the sandbox showed BDT)" → "(the sandbox showed a non-USD currency)". The currency code is local detail of the campaign sandbox. Alternative the Operator may prefer: drop the parenthesis entirely.
  2. All seven notes: local IDs ("T-01" … "T-07") removed from the bold titles; the intake IDs are carried by the Version History row only (drafting rule 7).
  3. No persona names, prices, SHAs, ports or operation IDs occur in the seven entries; none had to be removed.
  4. T-05 keeps the word "operator" ("operator recovery command"). It is used in its general sense (whoever runs the system), not as a Factory seat. Kept verbatim; flagged in case the Engineer wants it checked against seat wording (rule 4).
  5. Provenance clause uses the module identifier "APBM-007A" as instructed. Rule 6 forbids using "APBM" as a Factory-wide stage; here it is only a provenance label.
- Minimal-form note: one inserted block, one new sub-heading, inside the existing section that already holds this document's lessons. No existing line changes, nothing is renumbered, the Table of Contents (lines 16–29, H2 only) is unaffected. The K-06 clause is stated once in the lead-in; repeating "Observed November 2026 (APBM-007A); verify …" after each of the seven notes would be the stricter per-note form and is available if the Operator prefers it.

## Row STRIPE-02
- Contributing IDs: IN-2026-12-24-050 (QDB-10), IN-2026-12-24-052 (QDB-12), IN-2026-12-24-079 (QDC-17)
- Placement: 04_REFERENCE_MANUALS/STRIPE_SUBSCRIPTIONS_PLAYBOOK.md:435 — under heading "## 12. Testing Strategy" (heading at line 433); directly after the section's lead paragraph (line 435) and before "### Pure Function Unit Tests (High Value, Low Effort)" (line 437).
- Anchor (exact text at BASE, quoted): the last sentence of line 435 — "TESTING_PLAYBOOK owns the matrix; commerce, subscription and API manuals refer to it."
- Operation: INSERT-AFTER
- Blank-line handling: one blank line is added between line 435 and the first line of the block. The existing blank line 436 then follows the block's last line, and line 437 follows unchanged.
- Proposed text (exact; everything between the markers lands as written):
<<<BEGIN
### Provider Events and Deadlines

`QAM_PLAYBOOK.md` §8 owns the QA-plan rule for provider events and deadlines. Three points from it bear on this playbook. Field evidence: APBM-007B, November 2026, and ABM007_FINAL, November to December 2026.

**Clock.** Where a plan tests a timer, deadline or grace period with a simulated clock, it includes at least one case with no simulated clock, so a test-clock effect can be told from a real defect on the first pass. The acceptance contract names which clock is authoritative for each deadline.

**Delivery lane.** The plan runs each provider-driven journey on automatically delivered events at least once. Hand-delivered signed events are for forged and negative cases only. Every result states which lane produced it. The provider's native retry on a permanent address is assigned to deployed verification by name.

**Environment.** The acceptance contract names, for every journey that needs a provider event, the environment where it will run and what must exist there.
END>>>
- Span marking:
  - Heading "### Provider Events and Deadlines" — ENGINEER-PROPOSED (no heading in the intake; H3 to match the section's other sub-headings).
  - Paragraph 1 (pointer and provenance) — ENGINEER-PROPOSED (the pointer to the primary home, QAM_PLAYBOOK §8, per allocation principle 1; provenance clause per drafting rule 7; mirrors the way line 435 already says "TESTING_PLAYBOOK owns the matrix").
  - "**Clock.**" label — ENGINEER-PROPOSED. The two sentences after it — INTAKE-VERBATIM (QDB-10), the whole "Proposed rule".
  - "**Delivery lane.**" label — ENGINEER-PROPOSED. The four sentences after it — INTAKE-VERBATIM (QDB-12), the whole "Proposed rule".
  - "**Environment.**" label — ENGINEER-PROPOSED. The sentence after it — INTAKE-VERBATIM (QDC-17), first sentence of the "Proposed rule". The second sentence ("If that environment does not exist when QA starts, the journey is assigned to the gate where it does.") is deliberately NOT carried here: it is QA-plan procedure and belongs to the primary home.
- Translations flagged (K-07):
  1. None inside the verbatim sentences. "Provider" is kept as written and not replaced by "Stripe".
  2. Provenance uses the module identifiers "APBM-007B" and "ABM007_FINAL" (dates taken from the two journals' "Covers" lines: 16–18 November 2026, and 24 November to 5 December 2026). The second campaign label "CUSTOMER_FEEDBACK_RWO_01" is dropped as campaign detail.
  3. Seat words: none used. "The plan" and "the acceptance contract" match the words already used in line 435 and in QAM_PLAYBOOK §8.
- Minimal-form note: one short block under one sub-heading, placed next to the paragraph that already speaks about the acceptance contract. The verbatim rule sentences are used because they are already short; rewording them would only add translations. **Known duplication:** the sibling draft `C_QAM_PLAYBOOK.md` (its §8 row, bullets "Delivery lane" and "Real time as well as simulated time", and the QDC-17 bullet) lands the same sentences in the primary home. So this block restates about seven sentences that QAM_PLAYBOOK §8 will also carry. That follows this document's existing habit (line 435 restates the trust-boundary matrix and then says who owns it), but it is more than the "one-sentence pointer" of allocation principle 1. The Engineer or Operator chooses. STRICTER ALTERNATIVE, if the rule is to be stated in exactly one document: replace the whole block by a single pointer sentence after line 435, with no heading — "For deadlines tested on a simulated clock, for the delivery lane of provider events, and for the environment where provider-event journeys run, follow `QAM_PLAYBOOK.md` §8." (ENGINEER-PROPOSED.) No Stripe-specific mapping (for example "the automatic lane is the Stripe CLI listener of §2 Step 5") is proposed, because the intake entries do not state it.

## Existing text on the same subject
| Path:line | Quote | Relation (AGREES / SILENT / CONFLICTS) | Note |
|---|---|---|---|
| 04_REFERENCE_MANUALS/STRIPE_SUBSCRIPTIONS_PLAYBOOK.md (whole file) | no occurrence of `cancel_at`, `cancel_at_period_end`, "Adaptive", "test clock" or "configuration" (searched) | SILENT (T-01, T-06, QDB-10) | Nothing to reconcile; the notes are new subject matter. |
| …STRIPE_SUBSCRIPTIONS_PLAYBOOK.md:70 | "**Subscription** — the live recurring relationship between a Customer and a Price. Has a status: `active`, `past_due`, `canceled`, `incomplete`, `trialing`, `unpaid`." | SILENT (T-01) | Status list only; no cancellation fields. |
| …:121 | "**Currency:** USD (or your target currency)" | SILENT (T-06) | Price currency only; nothing on what Checkout displays. |
| …:158 | "This is dev-only tooling — production uses a permanent webhook endpoint URL registered in Stripe Dashboard" | AGREES (QDB-12) | Supports "native retry on a permanent address is assigned to deployed verification". |
| …:162–167 | "Stripe Dashboard → Settings → Billing → Customer Portal → Toggle on." | SILENT (T-06 "Always pass your own portal configuration ID"; T-07) | The setup step configures the portal in the Dashboard and does not say whether a session passes a configuration ID. Not a contradiction. A reader could infer the Dashboard default is enough; the field note says otherwise for one project. Changing Step 6 is not proposed. |
| …:233 (same sentence again at :257) | "Scope provider idempotency keys to that attempt and operation, reuse or retrieve existing external objects after an unknown outcome, and reconcile before creating a replacement." | AGREES (T-02, T-03) | T-02 and T-03 add provider detail under this live rule. |
| …:243 | "For supported events, check business persistence or durable enqueue before acknowledging. Pre-acceptance failure returns a retryable failure." | AGREES (T-05 "answer 200 only when a durable retry exists") | |
| …:243 | "Unsupported events are explicitly distinguished from failed supported events. Missing order/user mappings create actionable recovery records, not silent success." | AGREES (T-05) | T-05 adds the owned / foreign / unresolved distinction and the recovery command. |
| …:245 | "Reject stale transitions; check zero-row updates and repair missing mappings." | AGREES (T-04 "Writes are conditional on still holding the lease") | Live text has no lease or provenance-marker wording. |
| …:259 | "A timeout shows pending or unknown and its recovery/support path; it never claims payment receipt." | AGREES in direction (T-03) | Live: unknown is never treated as paid. T-03: unknown is never treated as unpaid. Complementary. |
| …:322 | "the webhook that writes the subscription to Supabase fires independently — it might arrive before, after, or at the same time as the redirect" | AGREES (T-04) | Live §9 polling only reads. T-04 concerns polls that also advance provisioning. |
| …:357 | "**Dependent executable example withdrawn.**" (the portal API route) | SILENT (T-06) | No live code creates a portal session, with or without a configuration ID. |
| …:372–375 | "Cancel subscription (with confirmation)" … "Resume canceled subscription (if within period)" | SILENT (T-01, T-07) | Lists what the portal offers; says nothing about which field a cancel sets or about deleting the only card. |
| …:387 | "**Fix:** Check for active `stripe_subscription_id` before creating a new Checkout Session." | SILENT (T-03) — tension, not conflict | Gotcha 1 decides from the local reference. T-03 says a missing local reference proves nothing. Gotcha 1 does not claim that absence proves there is no subscription, and line 233 already requires retrieval and reconciliation. Tightening Gotcha 1 is not in this run's scope. |
| …:435 | "Cover unauthenticated/wrong-role/wrong-owner calls, forged payment status, tampered totals, duplicate and concurrent requests, invalid signatures, … and stale/out-of-order events." | AGREES (QDB-12 forged and negative cases) | SILENT on delivery lane, clocks and environment. |
| …:468 | "□ Stripe CLI terminal → webhook events visible for all operations" | AGREES (QDB-12) | The manual smoke list already runs on listener-forwarded events. |
| …:520 | "**Events:** Select `checkout.session.completed`, `customer.subscription.updated`, `customer.subscription.deleted`" | SILENT (T-05) | |
| …:596–601 | "## Cross-References (Factory Doctrine)" — four entries, none for QAM_PLAYBOOK | SILENT | Row STRIPE-02 adds a body reference to a document that is not in this document's "Pairs with" header (line 4) or its Cross-References list. See open question 2. |
| 04_REFERENCE_MANUALS/AUTH_MANUAL.md:693–695 | "Reading `user_metadata` for ANY authorization decision" … "Writing role values to metadata outside the protected admin channel." (FORBIDDEN list) | SILENT (T-04 `app_metadata`) | No conflict: T-04 uses `app_metadata` for a server-set provenance marker, not for a role or an authorization decision. Flagged so the Engineer can confirm the note cannot be misread. |

**CONFLICTS found in this document: none.**

## Open questions for the Engineer
1. **Dependency of row STRIPE-02 on QAM_PLAYBOOK §8.** The pointer sentence says QAM_PLAYBOOK §8 "owns the QA-plan rule for provider events and deadlines". At BASE, QAM_PLAYBOOK §8 ("## 8. Shot 1 — Q1 recon and test plan", line 124) does not yet contain that rule (no hit for "test clock", "delivery lane", "provider-driven"). The sentence is true only if the same run lands QDB-10, QDB-12 and QDC-17 in §8, as the allocation plans. If any of the three is struck from QAM_PLAYBOOK at Gate 2, this row must be revised.
2. **Header and cross-reference list.** The block names `QAM_PLAYBOOK.md`, which is not in the "Pairs with" line (line 4) and not in "## Cross-References (Factory Doctrine)" (lines 596–601). No header or cross-reference edit is proposed (minimal diff). The MANIFEST dependency map is header-declared, so it does not change. Engineer to decide whether a Cross-References bullet is wanted.
3. **"Deployed verification".** QDB-12 says "assigned to deployed verification by name". Kept verbatim. The Hub's name for that gate is Gate D (QA_PLAYBOOK §13, "Gate D — Deployed-Environment Verification", line 757). The wording here should match whatever the QAM_PLAYBOOK §8 row uses.
4. **T-06, last sentence.** "Always pass your own portal configuration ID" sits in the intake under the title "Stripe Checkout", although a portal configuration belongs to the customer portal. Kept verbatim and in place. If the Operator wants it moved next to the "Stripe portal" note, that is a reordering to approve.
5. **T-07.** The sentence reads as an observation of the hosted portal's behaviour. The intake does not say whether it is default behaviour or a setting. Nothing was added.
6. **Evidence strength.** The 007A campaign journal (INTAKE_SNAPSHOT, line 97) records that the default-privileges, `generateLink` and Stripe-portal items were recon findings that became pack requirements. No other per-item evidence is given in the intake for T-01 … T-07 (their `evidence` fields are empty).

## Engineer review (Claudy) — changes made to the helper draft

- **Evidence strength added (supplemental review of the executed APBM-007A records, `REFERENCE_INDEX.md` Part B).** The helper's lead sentence said every note was "Observed". The records show T-02's refusal and 24-hour figure came from provider documentation ("modelled from its documented behaviour, not observed live"), T-06's total-versus-quote check was not located as an executed check, and T-07 is a single browser observation. The lead sentence and three notes now say so. All added qualifiers are `E`.
- **Row STRIPE-02 replaced by a one-sentence pointer.** The helper's block restated three rules that land in full in `QAM_PLAYBOOK.md` §8 (Row QAM-08). Allocation rule 1 says each rule is stated once. The row's proposed text is now:

<<<BEGIN
### Provider Events and Deadlines

QA plans for provider events and deadlines follow `QAM_PLAYBOOK.md` §8: at least one real-time case beside any simulated-clock case, each provider-driven journey run on automatically delivered events at least once with its delivery lane named, and the environment for each provider journey named in the acceptance contract.
END>>>

  Placement and anchor are unchanged (INSERT-AFTER line 435). Span marking: sub-heading and sentence `E` (pointer for QDB-10, QDB-12, QDC-17). **The longer block printed above under "Row STRIPE-02" is superseded by this one and does not land.**
