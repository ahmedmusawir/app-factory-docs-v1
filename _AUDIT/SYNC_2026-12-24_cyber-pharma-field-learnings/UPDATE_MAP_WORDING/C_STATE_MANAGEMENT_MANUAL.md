# DRAFT touch-list rows — STATE_MANAGEMENT_MANUAL
- Path: 04_REFERENCE_MANUALS/STATE_MANAGEMENT_MANUAL.md
- Live header at BASE: `> **Version:** 1.3 · **Date:** 2026-10-18 · **Status:** Active` (line 3)
- Proposed version: 1.3 → 1.4   (pattern seen in its Version History: one minor step per sync — 1.0 → 1.1 → 1.2 → 1.3, lines 1108–1111)
- Version History order in this document: newest-last (evidence: line 1108 = 1.0 … line 1111 = 1.3; the new row is appended after line 1111). Note: the 1.2 row (line 1110) carries an extra fourth cell, "| navbar-saga |". The proposed row uses three cells, like the others.
- Proposed Version History row (exact text, in the document's own row format; use <EXECUTION-DATE> for the date; cite the IN-2026-12-24-NNN IDs):

```
| 1.4 | <EXECUTION-DATE> | Field-learnings sync (SYNC_2026-12-24_cyber-pharma-field-learnings). §9: new sub-section "Field Note — Clear-Then-Navigate Race (November 2026)" — one dated field note from one project, not a standing rule. Addition only; no existing text changed. IDs: IN-2026-12-24-038 |
```

## Home confirmed for T-12
**Confirmed: STATE_MANAGEMENT_MANUAL, §9.** Reasons, from the live structure:
- The note is about the order of two client actions: clearing client state and navigating. This manual owns "when to reset a store": line 1033, "**Reset stores** when appropriate (logout, order complete)". The note qualifies exactly that advice.
- The manual has no text on the router at all (no occurrence of `router.`), so there is nothing to merge with and nothing to contradict.
- Candidates checked and not preferred: `APP_ARCHITECTURE_MANUAL.md` §6 "State Synchronization" (line 729) is a diagram of server state and client state, with no reset or navigation guidance. `AUTH_MANUAL.md` has an effect that calls `router.replace` (lines 821–827), but the note is not about sign-in. `COMPONENT_REGISTRY.md` is a lookup list.

## Row STATE-01
- Contributing IDs: IN-2026-12-24-038 (T-12)
- Placement: 04_REFERENCE_MANUALS/STATE_MANAGEMENT_MANUAL.md:1090 — under heading "## 9. Best Practices Checklist" (heading at line 1022); directly after the code block that closes "### Debugging Zustand" (heading at line 1053), which is the end of §9, and before the section rule `---` at line 1092 that precedes "## Cross-References (Factory Doctrine)" (line 1094).
- Anchor (exact text at BASE, quoted): the last lines of the code block — "  (items) => console.log('Cart changed:', items)" (line 1088), ");" (line 1089), closing fence (line 1090).
- Operation: INSERT-AFTER
- Blank-line handling: one blank line is added between the closing fence (line 1090) and the first line of the block. The existing blank line 1091 and the `---` at line 1092 then follow the block's last line unchanged.
- Proposed text (exact; everything between the markers lands as written):
<<<BEGIN
### Field Note — Clear-Then-Navigate Race (November 2026)

This is a dated field note, not a standing rule. Observed November 2026 (APBM-007A), on one project. The instruction sentence records the practice that project adopted. Verify against current provider documentation (here, the framework's) before relying on it.

**Clear-then-navigate race in React.** Clearing client state before `router.push` can trip a guard effect that calls `router.replace`, which wins. Navigate first, or update the loaded state with the saved result before clearing.
END>>>
- Span marking:
  - Heading — ENGINEER-PROPOSED (no heading in the intake; H3 to match the other sub-headings of §9).
  - Lead-in paragraph — ENGINEER-PROPOSED (the K-06 frame; "(here, the framework's)" is added because the ruled phrase says "provider documentation" and this fact concerns a front-end framework, not a service provider).
  - "**Clear-then-navigate race in React.** Clearing client state … before clearing." — INTAKE-VERBATIM (T-12), with the local ID "T-12" dropped from the bold title.
- Translations flagged (K-07):
  1. Local ID "T-12" removed from the bold title.
  2. The K-06 verify sentence carries the added clarifier "(here, the framework's)". If the Operator wants the ruled sentence with no addition, strike the parenthesis.
  3. No business detail, persona name, SHA or port occurs in the entry.
- Minimal-form note: one sub-heading and two short paragraphs appended at the end of §9. The Do's, Don'ts, Performance Tips and Debugging sub-sections keep their order and wording. Line 1033 ("Reset stores when appropriate") is not edited. The Table of Contents (lines 13–21, H2 only) is unaffected.

## Existing text on the same subject
| Path:line | Quote | Relation (AGREES / SILENT / CONFLICTS) | Note |
|---|---|---|---|
| 04_REFERENCE_MANUALS/STATE_MANAGEMENT_MANUAL.md (whole file) | no occurrence of `router.`, `useRouter` or "navigate" as an action (searched; "navigation" appears once, at :105, about server re-verification) | SILENT | |
| …STATE_MANAGEMENT_MANUAL.md:1033 | "- **Reset stores** when appropriate (logout, order complete)" | SILENT — the note qualifies it | Says to reset; says nothing about doing so before or after navigating. No contradiction. |
| …:783 | "Sign-out and account transition reset and invalidate every affected store even when remote logout fails" (first clause of the sentence) | SILENT — tension | This live rule requires the reset at sign-out. T-12 says "Navigate first, or update the loaded state with the saved result before clearing." T-12 describes a save-then-navigate flow, not sign-out, and it does not say to skip a reset. No contradiction as written; flagged so nobody reads "navigate first" as leave to delay a sign-out reset. |
| …:961 | "Retire client HOC route protection and post-mount identity fetching as authoritative patterns." | SILENT | T-12 mentions "a guard effect". It does not make a client guard an authorization pattern. |
| 04_REFERENCE_MANUALS/AUTH_MANUAL.md:413–415 | "6. Store clears user state" · "7. Store forces window.location.reload()" (Logout Flow) | SILENT | Clear, then a hard reload. No `router.push`, so the race in T-12 does not arise in this flow. |
| 04_REFERENCE_MANUALS/AUTH_MANUAL.md:821–827 | "const target = localStorage.getItem(\"redirectAfterLogin\");" … "router.replace(target);" | SILENT | A live example of an effect that calls `router.replace`. |
| 01_CONSTITUTION/STARTER_KIT_HANDBOOK.md:536 | "`router.refresh()` BEFORE `router.push()` — else dashboards show stale data after redirect." | SILENT — compatible | A different ordering rule about the same call. The two can both hold. Not touched by this row. |

**CONFLICTS found in this document: none.**

## Open questions for the Engineer
1. **Four-document alternative for T-13.** If the Operator prefers not to touch `05_DESIGN_SYSTEM/` at all, T-13 (menu highlight) can share this block: its first two sentences are about which state drives the "current" style (the route, not a component's internal selection state). The heading would become "### Field Notes — Client State and the Router (November 2026)" and the T-13 paragraph would follow the T-12 paragraph, same anchor. Cost: T-13's last two sentences ("Hover is an outline only. Keep a visible keyboard focus ring.") are styling and accessibility, which this manual does not otherwise cover, and a reader building a menu would not look here. Not recommended; see DRAFT_C_UI_UX_BUILDING_MANUAL.md.
2. **Placement alternative inside §9.** If the Engineer wants the note next to the reset advice, the alternative anchor is after "- **Don't forget hydration** in SSR apps" (line 1043), before "### Performance Tips" (line 1045). The end of §9 is recommended because it leaves the checklist sub-sections contiguous.
3. **Evidence strength.** The intake gives no per-item evidence for T-12 (empty `evidence` field).

## Engineer review (Claudy) — changes made to the helper draft

- Reviewed. No change to the helper's proposed text. Evidence check: T-08 and T-12 are both recorded as observed behaviour in the executed APBM-007A records.
