# DRAFT touch-list rows — UI_UX_BUILDING_MANUAL
- Path: 05_DESIGN_SYSTEM/UI_UX_BUILDING_MANUAL.md
- Live header at BASE: `> **Version:** 1.5 · **Date:** 2026-10-18 · **Status:** Active` (line 3)
- Proposed version: 1.5 → 1.6   (pattern seen in its Version History: one minor step per change — 1.0 → 1.1 → 1.2 → 1.3 → 1.4 → 1.5, lines 1855–1860)
- Version History order in this document: **newest-first** (evidence: line 1855 = 1.5, line 1856 = 1.4 … line 1860 = 1.0). The new row goes directly under the table's separator line (line 1854), above the 1.5 row (line 1855). This is the only one of the five documents in this batch with that order.
- Proposed Version History row (exact text, in the document's own row format; use <EXECUTION-DATE> for the date; cite the IN-2026-12-24-NNN IDs):

```
| 1.6 | <EXECUTION-DATE> | Field-learnings sync (SYNC_2026-12-24_cyber-pharma-field-learnings). §10: new sub-section "10.9 Field Notes — Menu Highlight and Password Show/Hide (November 2026)" — two dated field notes from one project, not standing rules. Addition only; no existing text changed. IDs: IN-2026-12-24-039, IN-2026-12-24-040 |
```

## Home for T-13 and T-14 — recommendation
**Recommended: confirm UI_UX_BUILDING_MANUAL for both, as one block (row UIUX-01).** This is the five-document package. A four-document package exists and is set out below so the Operator can choose.

Why this document, from its live structure:
- **T-13 has existing text here on both of its subjects.** Line 439 lists "Active link highlighting" as a navbar feature. Line 1709 says "Don't rely solely on hover; provide visible focus states". Line 1793 lists "Rely solely on hover states" under Don't. Allocation principle 4 puts an addition in the document that already owns the subject.
- **§10 describes itself as the right kind of section.** Line 1343: "This section covers advanced patterns extracted from production-grade applications built on this starter kit."
- **The document asks for this kind of update.** Lines 1838 and 1846: lessons land here "After every Factory run", and "Cross-reference Run numbers when adding lessons-driven content".
- **T-13 does not fit any document already being touched for other reasons.** It is not a Stripe, authentication or database fact.
- **T-14 on its own would fit AUTH_MANUAL** (its "### LoginForm Component" section, line 797, is the only live text about a password field; this manual has no occurrence of "password"). But once this document is touched for T-13, placing T-14 beside it costs no extra document and avoids a second insertion point, or a UI note inside a security block, in AUTH_MANUAL.

The four-document alternative (tier 05 untouched):
- T-13 joins T-12 in `STATE_MANAGEMENT_MANUAL.md` §9 (anchor and heading in DRAFT_C_STATE_MANAGEMENT_MANUAL.md, open question 1).
- T-14 goes to `AUTH_MANUAL.md`, under "### LoginForm Component", after line 828 (DRAFT_C_AUTH_MANUAL.md, open question 4).
- Saving: one fewer document bumped; `05_DESIGN_SYSTEM/` stays unchanged, as Phase 1 expected unless a home was chosen there.
- Cost: T-13's styling and accessibility sentences land in a Zustand manual where a reader building a menu will not look; AUTH_MANUAL gets two insertion points.
- The proposed note text is the same in both packages. Only placement and headings differ.

`COMPONENT_REGISTRY.md` and `APP_ARCHITECTURE_MANUAL.md` were checked and are not recommended: the registry is a lookup of which primitive to use (its entries carry purpose and usage, not behaviour notes), and the architecture manual has no section on menus, focus or form inputs.

## Row UIUX-01
- Contributing IDs: IN-2026-12-24-039 (T-13), IN-2026-12-24-040 (T-14)
- Placement: 05_DESIGN_SYSTEM/UI_UX_BUILDING_MANUAL.md:1800 — under heading "## 10. Advanced Design Patterns" (heading at line 1341); as a new last sub-section after "### 10.8 Quick Reference: Do's and Don'ts" (heading at line 1778, last list item at line 1796, section rule `---` at line 1798), and before the closing line "**End of Manual**" (line 1800).
- Anchor (exact text at BASE, quoted): "**End of Manual**" (line 1800; the only occurrence in the file)
- Operation: INSERT-BEFORE
- Blank-line handling: the block starts on the line after the existing blank line 1799. The block ends with its own `---` line, as every §10 sub-section does (compare lines 1741, 1776, 1798). One blank line is added between that `---` and "**End of Manual**".
- Proposed text (exact; everything between the markers lands as written):
<<<BEGIN
### 10.9 Field Notes — Menu Highlight and Password Show/Hide (November 2026)

These are dated field notes, not standing rules. Recorded November 2026 (APBM-007A), on one project, from engineering proof only; the changes behind them were merged under a Director acceptance and were not QA-certified. The instruction sentences record the practice that project adopted. Verify each note against current provider documentation (here, the component library's and the browser's) before relying on it.

**Menu highlight.** A menu component's internal selection state follows the mouse and keyboard and survives navigation. Drive the "current" style from the route. For menu items, hover is an outline only. Keep a visible keyboard focus ring.

**Password show/hide.** Chrome moves the cursor to the start when an input's type is toggled, so restore the selection range. The toggle is `type="button"` with `aria-pressed` and a changing label.

---
END>>>
- Span marking:
  - Heading "### 10.9 Field Notes — …" — ENGINEER-PROPOSED (no heading in the intake; numbered to follow 10.8, so no existing sub-section is renumbered).
  - Lead-in paragraph — ENGINEER-PROPOSED (the K-06 frame; "(here, the component library's and the browser's)" is added because the ruled phrase says "provider documentation" and these facts concern a component library and a browser).
  - "**Menu highlight.** A menu component's internal selection state … focus ring." — INTAKE-VERBATIM (T-13), local ID dropped from the bold title.
  - "**Password show/hide.** Chrome moves the cursor … a changing label." — INTAKE-VERBATIM (T-14), local ID dropped.
  - Closing `---` — ENGINEER-PROPOSED (structure only; matches the rule after each §10 sub-section).
- Translations flagged (K-07):
  1. Local IDs "T-13" and "T-14" removed from the bold titles.
  2. The K-06 verify sentence carries the added clarifier "(here, the component library's and the browser's)". Strike the parenthesis if the ruled sentence must stand alone.
  3. No business detail, persona name, SHA or port occurs in either entry.
  4. Not translated, but flagged: "Hover is an outline only" is one project's visual choice for its menu. It is kept verbatim inside a field note. See open question 2.
- Minimal-form note: one new numbered sub-section at the end of §10, two verbatim notes. No existing sub-section is renumbered, no example is changed. The Table of Contents (lines 154–165) lists neither §10 nor its sub-sections, so it is unaffected. "**End of Manual**" keeps its place after the last §10 sub-section.

## Existing text on the same subject
| Path:line | Quote | Relation (AGREES / SILENT / CONFLICTS) | Note |
|---|---|---|---|
| 05_DESIGN_SYSTEM/UI_UX_BUILDING_MANUAL.md:439 | "- Active link highlighting" (Navbar Components, "Common Features") | SILENT (T-13) | Names the feature; does not say what drives it. T-13 says: the route. |
| …UI_UX_BUILDING_MANUAL.md:1709 | "Don't rely solely on hover; provide visible focus states:" | AGREES (T-13 "Keep a visible keyboard focus ring") | |
| …:1715–1716 | "hover:bg-primary/90" · "focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2" | AGREES on the focus ring; tension on hover | This live button example changes the fill on hover. T-13 says "Hover is an outline only" — about a menu, not a button. Not a contradiction as written, but a reader could take the sentence generally. See open question 2. |
| …:1360 | "${variant === 'ghost' ? 'bg-transparent hover:bg-accent' : ''}" | same tension | A button variant with a fill on hover. |
| …:1793 | "- Rely solely on hover states" (under "#### Don't") | AGREES (T-13) | |
| …:1191–1193 | "- [ ] ARIA labels where needed" · "- [ ] Keyboard navigation support" · "- [ ] Focus indicators" | AGREES (T-13, T-14) | These sit under "Suggestions for Improvement" as a proposed checklist, not adopted doctrine. |
| …:1613 | "7. **State Modifiers**: `hover:`, `focus:`, `disabled:`, `aria-`" | SILENT | Class-ordering convention only. |
| …UI_UX_BUILDING_MANUAL.md (whole file) | no occurrence of "password", `aria-pressed`, `type="button"` or `router.` (searched) | SILENT (T-14) | T-14 is new subject matter for this document. |
| 05_DESIGN_SYSTEM/COMPONENT_REGISTRY.md:271 | "via close-on-nav (`usePathname`), outside-tap, and Esc." | AGREES in direction (T-13) | A kit primitive already takes its cue from the route. |
| 05_DESIGN_SYSTEM/COMPONENT_REGISTRY.md:442 (and :450) | "**🛑 DO NOT** author a custom login form. Use this one." | SILENT (T-14) — tension | T-14 describes a show/hide control on a password input. It does not say to change the kit's login form. Flagged so the note is not read as leave to fork the kit form. |
| 05_DESIGN_SYSTEM/THEMING_MANUAL.md:82 | "| `--ring` | Focus ring color | `:focus-visible` outlines |" | AGREES (T-13) | The token for the focus ring already exists. |
| 04_REFERENCE_MANUALS/AUTH_MANUAL.md:797–828 | "### LoginForm Component" · "password: z.string().min(1, \"Password is required\")," | SILENT (T-14) | The alternative home for T-14. |

**CONFLICTS found in this document: none.**

## Open questions for the Engineer
1. **Package choice (five documents or four).** Set out above. Recommended: five, with this row. The Operator decides.
2. **"Hover is an outline only."** This is a visual-design statement in a tier where hover styles are otherwise set by tokens and component variants (lines 1360, 1715). Inside a field note it reads as what one project did. If the Operator does not want a visual choice recorded here even as a note, strike that one sentence; the rest of T-13 stands without it.
3. **Evidence strength for T-13 and T-14.** The 007A campaign journal in INTAKE_SNAPSHOT (lines 12 and 64) records that the navigation-highlight and password show/hide changes were post-certification UI changes, "Director-accepted (option B), not QA-certified". The doctrine journal lists T-13 and T-14 as technical facts with no evidence field. The drafted provenance clause says only "Observed November 2026 (APBM-007A), on one project". If the Operator wants the weaker evidence stated in the document, that is an addition to approve.
4. **Placement alternative inside this document.** §10.6 "Touch Device Considerations" has the closest existing sentence ("#### Focus States", line 1707). The block could go there as a fourth-level heading: after the closing fence at line 1721, before "#### Scroll and Gesture Handling" (line 1723), with heading "#### Field Notes — Menu Highlight and Password Show/Hide (November 2026)" and no closing `---`. Not preferred: the notes are about mouse, keyboard and one desktop browser, under a heading about touch devices.
5. **The document's own update rule.** Line 1844 says patches go "AT THE END (like this appendix) for evolution notes". The appendix (line 1806) holds incident-style lessons about how this manual changed. A field note about controls is body content, so §10 was chosen. If the Engineer reads line 1844 as binding for this note, the alternative anchor is after line 1830 (end of "### Lesson 9"), before the `---` at line 1832.
6. **Menu component not named.** T-13 says "a menu component" and does not name a library or a kit component. Nothing was added. Whether the kit's own sidebars show this behaviour was not checked (the kit is not in this repository).

## Engineer review (Claudy) — changes made to the helper draft

- **Evidence strength added.** The 007A campaign journal records these two changes as post-certification work "merged with 007A under the Director's written acceptance… not QA-certified", and the executed records show engineering fixture proof only (T-14 in one headless browser). The lead sentence now says so (`E`).
- **"Hover is an outline only" scoped to menu items** (`E`), because the manual's button examples elsewhere use a fill on hover; the intake note is about a menu's "current" state.
- **Blast radius.** This is the only tier-05 document touched, and the only one in this batch whose Version History is newest-first. If the Operator prefers to leave tier 05 untouched, strike this row; T-13 and T-14 then become NO-CHANGE (their content stays in the intake snapshot).

## Status under the Director's Gate 2 conditional approval with the Architect's review reply, 2026-12-24 (`GATE2_CONDITIONAL_APPROVAL_2026-12-24.md`)

- UIUX-01 — CONFIRMED "as dated field notes only". No change.
