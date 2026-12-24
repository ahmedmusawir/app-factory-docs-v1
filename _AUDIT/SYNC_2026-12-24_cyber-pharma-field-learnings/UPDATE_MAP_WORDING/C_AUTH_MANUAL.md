# DRAFT touch-list rows — AUTH_MANUAL
- Path: 04_REFERENCE_MANUALS/AUTH_MANUAL.md
- Live header at BASE: `> **Version:** 1.5 · **Date:** 2026-10-18 · **Status:** Active` (line 3)
- Proposed version: 1.5 → 1.6   (pattern seen in its Version History: one minor step per sync — 1.0 → 1.1 → 1.2 → 1.3 → 1.4 → 1.5, lines 1369–1374)
- Version History order in this document: newest-last (evidence: line 1369 = 1.0 … line 1374 = 1.5; the new row is appended after line 1374). Note: the 1.4 row (line 1373) carries an extra fourth cell, "| navbar-saga |". The other rows have three cells. The proposed row uses three.
- Proposed Version History row (exact text, in the document's own row format; use <EXECUTION-DATE> for the date; cite the IN-2026-12-24-NNN IDs):

```
| 1.6 | <EXECUTION-DATE> | Field-learnings sync (SYNC_2026-12-24_cyber-pharma-field-learnings). Security Best Practices: new sub-section "Field Notes — Emailed Sign-In Links (November to December 2026)" — four dated field notes from one project (identity creation by `generateLink`, 429 on concurrent magic-link requests, link redemption / redirect allowlist / cookie names, sign-in secrets reaching request logs), not standing rules; states that the kit's `GET /api/auth/confirm` route is unchanged and unruled. Addition only; no existing text changed. IDs: IN-2026-12-24-035, IN-2026-12-24-036, IN-2026-12-24-037, IN-2026-12-24-082 (product part) |
```

## Row AUTH-01
- Contributing IDs: IN-2026-12-24-035 (T-09), IN-2026-12-24-036 (T-10), IN-2026-12-24-037 (T-11), IN-2026-12-24-082 (QDC-20, product part only)
- Placement: 04_REFERENCE_MANUALS/AUTH_MANUAL.md:1166 — under heading "## Security Best Practices" (heading at line 1076); directly after the last item of "### Security Checklist" (heading at line 1149) and before the section rule `---` at line 1168 that precedes "## Advanced Topics" (line 1170).
- Anchor (exact text at BASE, quoted): "- [ ] CSRF tokens implemented (if needed)" (line 1166)
- Operation: INSERT-AFTER
- Blank-line handling: one blank line is added between line 1166 and the first line of the block. The existing blank line 1167 and the `---` at line 1168 then follow the block's last line unchanged.
- Proposed text (exact; everything between the markers lands as written):
<<<BEGIN
### Field Notes — Emailed Sign-In Links (November to December 2026)

These are dated field notes, not standing rules, from one project that used emailed sign-in links. The kit does not provide magic-link sign-in. The first three notes: observed November 2026 (APBM-007A). The fourth: observed November to December 2026 (ABM007_FINAL). The instruction sentences record the practice that project adopted. Verify each note against current provider documentation before relying on it.

**Supabase `generateLink`** creates users for unknown addresses even when sign-up is disabled. Create identities explicitly with the admin create call.

**Supabase Auth returns 429** to concurrent magic-link requests for the same address. Claim the notification before sending, so only one caller sends. (The 429 was observed twice; concurrency is recorded as its probable cause.)

**Emailed sign-in links.** GET must not redeem; show a confirm page whose button POSTs. (Adopted as a preventive practice; no incident was recorded.) Use exact redirect allowlist entries, never wildcards. Use distinct session-cookie names per app, even locally, so a shared session cannot hide a broken handoff.

**Sign-in secrets in addresses reach logs.** The one-time sign-in secret travels in the link's address. It appeared in the development server's request log and in the development server's trace file. The first was closed with one framework setting. On the hosting platform the address was seen truncated in the request log, and what that log retains was not verified. For any link that carries a secret, name each place it can land. The QA check for such links is in `QA_PLAYBOOK.md` §29.

The kit's `GET /api/auth/confirm` route, described under "API Routes Reference", redeems its token on GET and receives `token_hash` in the address. These notes do not change that route. Whether it should follow the same practice has not been ruled.
END>>>
- Span marking:
  - Heading — ENGINEER-PROPOSED (no heading in the intake; H3 to match "### Security Checklist").
  - Lead-in paragraph — ENGINEER-PROPOSED (the K-06 frame for four notes from two campaigns; "The kit does not provide magic-link sign-in" restates live line 89, "(kit doesn't provide this)"; "The instruction sentences record the practice that project adopted" keeps the imperatives from reading as timeless rules).
  - "**Supabase `generateLink`** creates users …" — INTAKE-VERBATIM (T-09), local ID dropped from the bold title.
  - "**Supabase Auth returns 429** to concurrent …" — INTAKE-VERBATIM (T-10), local ID dropped.
  - "**Emailed sign-in links.** GET must not redeem …" — INTAKE-VERBATIM (T-11), local ID dropped.
  - "**Sign-in secrets in addresses reach logs.**" — INTAKE-VERBATIM (QDC-20 title).
  - "The one-time sign-in secret travels in the link's address. It appeared in the development server's request log, in the development server's trace file, and in the hosting platform's request log. The first was closed with one framework setting." — INTAKE-VERBATIM (QDC-20, "What happened", sentences 1 to 3).
  - "For any link that carries a secret, name each place it can land." — ENGINEER-PROPOSED (the product part of the QDC-20 rule, shortened from two intake sentences: "For any link that carries a secret: QA counts occurrences …" and "The release record names each place it can land." The QA and release-record wording is left to the primary home).
  - "The QA check for such links is in `QA_PLAYBOOK.md` §29." — ENGINEER-PROPOSED (one-sentence pointer to the primary home of the QA part).
  - Last paragraph ("The kit's `GET /api/auth/confirm` route … has not been ruled.") — ENGINEER-PROPOSED (so the note does not silently contradict lines 494–540; see the CONFLICT below. Its two factual statements are read from live lines 498–499 and 507–519.)
- Translations flagged (K-07):
  1. QDC-20: two "What happened" sentences are NOT carried — "The second stays on development machines." and "The third is accepted by the Director for alpha with test data only and must be closed before real customer data." They are one engagement's risk acceptance and name a seat and an environment.
  2. QDC-20: the rule's QA sentences ("QA counts occurrences in every log the request passes through, in both run modes, using a sink that stores no secret"; "Before real customer data, the hosting platform's logs and anything connected to them are checked") are NOT carried here; they belong to QA_PLAYBOOK §29 and DEPLOYMENT_PLAYBOOK per the allocation.
  3. Local IDs ("T-09", "T-10", "T-11", "QDC-20") removed from the bold titles.
  4. Provenance: module identifiers "APBM-007A" and "ABM007_FINAL" kept as labels; "CUSTOMER_FEEDBACK_RWO_01" dropped. Dates from the journals' "Covers" lines.
  5. Seat words: none used. The last paragraph says "has not been ruled" without naming who rules.
  6. No addresses, tokens, SHAs, ports or finding numbers appear in the text.
- Minimal-form note: one inserted block under one sub-heading, at the end of the existing security section. Nothing is renumbered; the Table of Contents (lines 107–118, H2 only) is unaffected. The live `GET /api/auth/confirm` example is left exactly as it is.

## Existing text on the same subject
| Path:line | Quote | Relation (AGREES / SILENT / CONFLICTS) | Note |
|---|---|---|---|
| 04_REFERENCE_MANUALS/AUTH_MANUAL.md:494–540 | "### GET /api/auth/confirm" · "**Purpose:** Confirm email via OTP token" · inside `export async function GET`: "const { error } = await supabase.auth.verifyOtp({ type: type as any, token_hash, });" | **CONFLICTS** with T-11 ("GET must not redeem; show a confirm page whose button POSTs") — scope-dependent | The live kit route redeems an emailed one-time token on a GET request. T-11 speaks of "emailed sign-in links"; the live route is the email-confirmation callback ("`type` - Confirmation type (usually \"signup\")", line 500), but it passes `type as any`, so it redeems whatever emailed token type arrives. **Needs the Operator's ruling:** does T-11 reach the kit's confirm route? If yes, the route example needs its own approved change (not in the intake, not drafted). If no, the last paragraph of the block already says the route is unchanged. Either way the field note does not overrule the route. |
| …AUTH_MANUAL.md:498–499 | "**Query Parameters:**" · "- `token_hash` - OTP token from email" | SILENT (QDC-20) | The kit route carries its one-time token in the address, so it is in the class QDC-20 describes. The live text says nothing about request logs. Stated in the block's last paragraph; no change to the route proposed. |
| …:524 | "const allowedPaths = new Set([\"/\"]); // Extend only with approved local destinations." | AGREES (T-11 "exact redirect allowlist entries, never wildcards") | This is the app-side destination allowlist. The provider-side redirect allowlist is not mentioned anywhere in the manual (SILENT). |
| …:89 | "- ✅ A `magicLinkService.ts` for magic-link auth (kit doesn't provide this)" | AGREES (context) | Basis for the lead-in sentence "The kit does not provide magic-link sign-in." |
| …:31 and :553 | "Each invocation checks caller, current role, allowed target and privileged-target protection before elevated capability" · "the server action itself must authenticate and authorize each invocation before any privileged client call" | AGREES (T-09 "Create identities explicitly with the admin create call") | SILENT on `generateLink` (no occurrence in any tier document). |
| …:396 (same sentence at :490 and :836) | "The provider-side creation path must also ignore or reject public role keys, so direct provider signup cannot bypass the endpoint." | AGREES in direction (T-09) | Both say a provider path can create users outside the application's own gate. |
| …:449 (same text at :817 and :966) | "Log only an allow-listed structured record: correlation ID, operation, normalized failure class and safe provider code. Exclude raw exceptions, request bodies, credentials, payment details and personal data." | AGREES in direction (QDC-20) | Covers what application code logs. SILENT on request logs written by the server or the hosting platform, which is where QDC-20 found the secret. |
| …:746–748 | "**Cookie Names:**" · "- `sb-<project-ref>-auth-token` - Access token" | SILENT (T-11 "distinct session-cookie names per app, even locally") — tension | The live text documents the default name, derived from the project reference. Two apps on one project would share it. The manual does not say to set a name. Not a contradiction. |
| …:1109–1112 | "7. **Implement rate limiting**" · "- Use Supabase rate limiting or middleware" | AGREES (T-10) | Live text treats rate limiting as something to add; T-10 records the provider's own limit answering 429. |
| …:1127–1130 | "3. **Don't expose API keys**" · "- Don't log in production" | AGREES in direction (QDC-20) | About keys, not one-time link secrets. |
| …:1174–1177 | "3. Use variables: `{{ .ConfirmationURL }}`, `{{ .Token }}`" (Custom Email Templates) | SILENT (T-11, QDC-20) | The template variable for a link is where a one-time secret enters an address. Nothing on redemption or logs. |
| …:1183–1189 | "3. User receives email with reset link" (Password Reset Flow, "Not currently implemented") | SILENT | Another emailed link that carries a secret. Not addressed by the intake; nothing added. |
| …:819–827 | "router.replace(target);" inside the LoginForm `useEffect` | SILENT (T-12) | An example of an effect that calls `router.replace`. Recorded for the STATE_MANAGEMENT_MANUAL draft. |
| …:797–828 | "### LoginForm Component" (password field schema at :812) | SILENT (T-14) | The only live section that documents a password field. See open question 4. |
| 04_REFERENCE_MANUALS/STRIPE_SUBSCRIPTIONS_PLAYBOOK.md:421 | "**Fix:** Validate all `next` values: must start with `/`, no `//`, no `:`, no `\`." | SILENT (T-11) | A pattern check on a local path, not an allowlist of exact entries. Different mechanism from T-11's redirect allowlist; recorded so the Engineer sees both. |

**CONFLICTS found in this document: one — T-11 against the live `GET /api/auth/confirm` route (lines 494–540). Not resolved here.**

## Open questions for the Engineer
1. **The CONFLICT above needs a ruling.** Options for the Operator: (a) T-11 is about a project's own sign-in links only; the kit confirm route stands; keep the last paragraph as drafted. (b) T-11 reaches the kit route; then a separate approved change to lines 494–540 is needed, and the last paragraph should be reworded to point at it. (c) Strike the last paragraph and leave the two texts side by side — not recommended, because the block would then contradict the route silently.
2. **Dependency on QA_PLAYBOOK §29.** The pointer "The QA check for such links is in `QA_PLAYBOOK.md` §29" is true only if this run lands the QA part of QDC-20 there ("# 29. Security, Privacy, and Evidence Handling", QA_PLAYBOOK line 1473, exists at BASE; the check itself does not yet). If that row is struck, strike this sentence.
3. **"One framework setting".** The intake entry does not name the setting, and neither does the campaign journal in INTAKE_SNAPSHOT. It is left unnamed. If the Operator wants it named, it must be sourced from the executed-module records and approved.
4. **T-14 (password show/hide) could live here instead of in UI_UX_BUILDING_MANUAL.** Natural anchor if chosen: under "### LoginForm Component" (heading at line 797), after the closing fence of the "Redirect Logic" code block (line 828), before the `---` at line 830. Cost: a second insertion point in this document, or a UI note inside a security block. Recommendation and reasons are in DRAFT_C_UI_UX_BUILDING_MANUAL.md.
5. **Placement alternative for the whole block.** "## Advanced Topics" (line 1170) holds the manual's add-on features (email templates, password reset, OAuth, MFA). The block could go there instead: after "5. Require on login" (line 1223), before the `---` at line 1225. "Security Best Practices" is recommended because all four notes are security hazards and that section is the one read before production.
6. **T-09, "the admin create call".** Kept as written. The intake does not name the method; none was added.
7. **Evidence strength.** T-09 is recorded in the 007A campaign journal (INTAKE_SNAPSHOT, line 97) as a recon finding that became a pack requirement. T-10 and T-11 have empty `evidence` fields in the intake. QDC-20 cites five findings; its status is "PROPOSED. One part is an open risk accepted for test data only."

## Engineer review (Claudy) — changes made to the helper draft

- **Evidence strength added (supplemental review of the executed records, `REFERENCE_INDEX.md` Part B).** T-10's cause is recorded as "probable"; T-11's confirm page is a preventive ruling with no incident established; the hosting-log statement in QDC-20 is overstated by the journal — the record says "truncated… retention… remains unverified". The three notes in the proposed block now say so. All added qualifiers are `E`. (Any span-marking line above that still quotes the helper's earlier sentence describes the text before this review; the block between the markers is what lands.)
- **Conflict kept visible — map §K, decision K-16.** The last paragraph of the block (the kit's `GET /api/auth/confirm` redeems on GET and takes `token_hash` in the address, `AUTH_MANUAL.md:494–540`) stays as the helper drafted it. The field note and the live route example disagree. This run does not change the route: no approved intake authorizes it, and the kit's session and cookie architecture is already an open external follow-up from the October run. The Operator may strike that paragraph, or rule on the route in a separate job.
