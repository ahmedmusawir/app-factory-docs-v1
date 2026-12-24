# DRAFT touch-list rows — DATABASE_MANUAL
- Path: 04_REFERENCE_MANUALS/DATABASE_MANUAL.md
- Live header at BASE: `> **Version:** 1.2 · **Date:** 2026-10-18 · **Status:** Active` (line 3)
- Proposed version: 1.2 → 1.3   (pattern seen in its Version History: one minor step per sync — 1.0 → 1.1 → 1.2, lines 1160–1162)
- Version History order in this document: newest-last (evidence: line 1160 = 1.0, line 1161 = 1.1, line 1162 = 1.2; the new row is appended after line 1162)
- Proposed Version History row (exact text, in the document's own row format; use <EXECUTION-DATE> for the date; cite the IN-2026-12-24-NNN IDs):

```
| 1.3 | <EXECUTION-DATE> | Field-learnings sync (SYNC_2026-12-24_cyber-pharma-field-learnings). §10: new sub-section "Field Note — Default Privileges in `public` (November 2026)" — one dated provider field note from one project, not a standing rule. Addition only; no existing text or SQL example changed. IDs: IN-2026-12-24-034 |
```

## Row DB-01
- Contributing IDs: IN-2026-12-24-034 (T-08)
- Placement: 04_REFERENCE_MANUALS/DATABASE_MANUAL.md:936 — under heading "## 10. Migration Workflow" (heading at line 852); directly after the code block that closes "### Safe Migration Practices" (heading at line 925) and before the section rule `---` at line 938.
- Anchor (exact text at BASE, quoted): the code block at lines 933–936, whose last statement is "CREATE INDEX CONCURRENTLY idx_orders_email ON orders(contact_email);" (line 935), closed by the fence at line 936.
- Operation: INSERT-AFTER
- Blank-line handling: one blank line is added between the closing fence (line 936) and the first line of the block. The existing blank line 937 and the `---` at line 938 then follow the block's last line unchanged.
- Proposed text (exact; everything between the markers lands as written):
<<<BEGIN
### Field Note — Default Privileges in `public` (November 2026)

This is a dated field note, not a standing rule. Observed November 2026 (APBM-007A), on one project. The instruction sentence records the practice that project adopted. Verify against current provider documentation before relying on it.

**Supabase default privileges** in `public` grant new objects to `anon` and `authenticated`. Every migration revokes explicitly and asserts the catalogue state.
END>>>
- Span marking:
  - Heading — ENGINEER-PROPOSED (no heading in the intake; H3 to match the sibling sub-headings of §10).
  - Lead-in paragraph — ENGINEER-PROPOSED (the K-06 frame: dated, provenance, verify clause; "The instruction sentence records the practice that project adopted" keeps "Every migration revokes …" from being read as a timeless rule).
  - "**Supabase default privileges** in `public` grant … asserts the catalogue state." — INTAKE-VERBATIM (T-08), with the local ID "T-08" dropped from the bold title.
- Translations flagged (K-07):
  1. Local ID "T-08" removed from the bold title; the intake ID is carried by the Version History row only.
  2. No business detail, persona name, SHA or port occurs in the entry; nothing else was removed.
  3. Provenance clause uses the module identifier "APBM-007A" as instructed (a label, not a Factory stage).
- Minimal-form note: one sub-heading and two short paragraphs appended to the section that owns migrations. The note speaks about what "every migration" does, so §10 is its subject home rather than §5 (Row Level Security). No SQL is proposed: the intake entry gives none, and writing `REVOKE` or catalogue-query examples would be invention (drafting rule 12). The Table of Contents (lines 14–25, H2 only) is unaffected.

## Existing text on the same subject
| Path:line | Quote | Relation (AGREES / SILENT / CONFLICTS) | Note |
|---|---|---|---|
| 04_REFERENCE_MANUALS/DATABASE_MANUAL.md (whole file) | no `GRANT`, no `REVOKE`, no "default privileges" (searched; the only near hits are "privilege drift" at :156, about roles, and the comment "does not grant access" at :223, about a restrictive policy) | SILENT | The manual treats Row Level Security as the access control and never discusses table privileges. |
| …DATABASE_MANUAL.md:100–101 | "-- Enable RLS" / "ALTER TABLE {table_name} ENABLE ROW LEVEL SECURITY;" (Basic Table Template) | SILENT — tension | The template creates a table and enables RLS, with no revoke. Under the practice in the field note it would be incomplete. Changing the template is not proposed. |
| …:360 | "-- ALWAYS enable RLS on tables with user data" | SILENT | |
| …:407–410 | "-- Anyone can read" / "CREATE POLICY \"Public read\" ON products FOR SELECT USING (true);" (three source lines, joined here) | SILENT | A deliberately public example. T-08 is about what new objects receive by default, not about deliberate public access. No contradiction. |
| …:420–424 | "A service-role client bypasses RLS and is appropriate only inside an independently authorized elevated operation" | SILENT | |
| …:856–885 | "Run in Supabase SQL Editor:" … "-- 3. Enable RLS" … "-- 4. Create policies (as needed)" (Initial Setup) | SILENT — tension | The four-step setup script has no revoke step and no catalogue assertion. Same remark as for line 100. |
| …:927–931 | "1. **Always backup first**" … "5. **Create indexes CONCURRENTLY** to avoid locking" (Safe Migration Practices) | SILENT | Five practices, none on privileges. The field note is placed right after them. |
| …:1148 | "the kit's shipped schema (`setup.sql`: `user_roles`, `handle_new_user()`, RLS baseline)" | SILENT | The kit baseline is described as an RLS baseline; whether `setup.sql` revokes default privileges is not stated here and was not checked (the kit is not in this repository). |

**CONFLICTS found in this document: none.**

## Open questions for the Engineer
1. **Live SQL templates.** Lines 87–105 (Basic Table Template) and 858–885 (Initial Setup) create tables in `public` and enable RLS without any revoke. The field note does not contradict them in words, but a reader who follows both will notice the gap. If the Operator wants the templates changed, that is a separate change needing approved SQL; the intake does not supply any.
2. **Placement alternative.** If the Engineer prefers the note beside the access-control material, the alternative anchor is the end of "## 5. Row Level Security (RLS)": after the code block closing "### Service Role Bypass" (closing fence at line 434), before the `---` at line 436. §10 is recommended because the note's second sentence is about migrations.
3. **Verify clause.** "Provider" here means Supabase (and PostgreSQL underneath). The K-06 sentence is used as ruled, without naming either.

## Engineer review (Claudy) — changes made to the helper draft

- Reviewed. No change to the helper's proposed text. Evidence check: T-08 and T-12 are both recorded as observed behaviour in the executed APBM-007A records.
