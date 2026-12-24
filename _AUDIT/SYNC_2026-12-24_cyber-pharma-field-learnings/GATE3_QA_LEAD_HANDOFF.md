# Gate 3 handoff to the QA Lead (Sol)

> Run `SYNC_2026-12-24_cyber-pharma-field-learnings` · Route LARGE · Prepared by Claudy, Sync Engineer seat, 2026-12-24.
> **Status: RELEASED** — map revision 3 was approved and frozen at Gate 2 on 2026-12-24 17:39 Asia/Dhaka. If `UPDATE_MAP.md` does not show that, stop and report BLOCKED, as `sync-qa/SKILL.md` Stage S0 requires.
> This file gives paths, identities and facts. It proposes no acceptance criteria.

## 1. The assignment

Derive `_AUDIT/SYNC_2026-12-24_cyber-pharma-field-learnings/DOCSET_SYNC_ACCEPTANCE_SPEC.md` under the derivation-only rule (`sync-qa/SKILL.md` Stage S1), present it to the Director, and stop at Gate 3.

## 2. Where to work

- The Director's Hub clone, `C:\_MY_PROJECTS\app-factory-docs-v1`, in a fresh session. **Not a new clone:** the run folder is not committed until execution starts, so a new clone does not have it.
- Baseline commit: `bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a` (`main` and `origin/main` when checked on 2026-12-24).
- The tree is dirty by design. The expected paths are in map §N, including six deleted `session_2026-*.md` files (ruling K-19). Do not restore, stage or commit them.
- Python 3.12: `%LOCALAPPDATA%\Programs\Python\Python312\python.exe`. Set `PYTHONDONTWRITEBYTECODE=1` before running the lints.

## 3. The approved map

| Part | Path in the run folder |
|---|---|
| Map | `UPDATE_MAP.md` |
| Exact wording of every row | `UPDATE_MAP_WORDING/` |
| Complete new files (one playbook, three templates) | `PROPOSED_CONTENT/` |
| Entry list and propagation evidence | `INTAKE_ENTRIES.json`, `SEARCH_QUERIES.json`, `PROPAGATION.tsv` |
| Identity and per-file SHA-256 | `GATE2_FINAL_MAP_IDENTITY.md` (use its "Frozen identity" section) |

Facts for reading it: text that lands is between `<<<BEGIN` and `END>>>`. Rows that do NOT land are listed in map §C. In a wording file, a "revised" or "final" Version History row in a later section replaces the one at the top.

## 4. Permitted source materials

1. The approved intake: `INTAKE_SNAPSHOT/` (ten files; hashes in `PHASE1_LEDGER.md`).
2. The approved map set in section 3.
3. The Director's rulings that the map cites as authority: `GATE1_APPROVAL_AND_RULINGS_2026-12-24.md`, `GATE2_POLICY_RULINGS_2026-12-24.md`, `GATE2_CONDITIONAL_APPROVAL_2026-12-24.md`, `GATE2_FINAL_APPROVAL_2026-12-24.md` (use the verbatim messages; the tables after them are the Engineer's index).
4. The skill: `_SKILLS/factory-docs-update/`, including `_shared/references/STANDING_INVARIANTS.md` and the spec template.
5. The Hub at the baseline commit, read-only.

`RECOVERY.md` and the session file are advisory state only.

## 5. Not to be used as evidence

- `agent_docs/RESPONSES/` and `agent_docs/SESSIONS/` reports, and the Engineer's terminal output.
- `GATE2_VALIDATION_AND_BASELINE_RESULTS.md`, `GATE2_REVISION_CHANGE_SUMMARY.md`, `OPERATOR_RECIPE_NOTES.md`: Engineer claims.
- `JARVIS_GATE2_SENSITIVE_ROWS_REVIEW.md` and the 16:15 Downloads package: they hold revision 2 wording, now superseded.
- The external reference ZIPs. They are not approved intake.
- The local `_INBOX/`. Use the snapshot.

## 6. Limits on the seat

Write only `DOCSET_SYNC_ACCEPTANCE_SPEC.md` and the session records the repository protocol requires. No change to the map, the wording, canonical documents or the skill. No Git mutations. Questions go to the Director, not to the Engineer.

## 7. Launch prompt (fresh session, opened in the clone above)

```bash
Go read _SKILLS/factory-docs-update/CLAUDE.md and follow it.
Seat: QA Lead (Sol). Run: SYNC_2026-12-24_cyber-pharma-field-learnings. Derive the acceptance spec.

Then read _AUDIT/SYNC_2026-12-24_cyber-pharma-field-learnings/GATE3_QA_LEAD_HANDOFF.md
for the permitted sources and limits.
First confirm UPDATE_MAP.md is APPROVED at Gate 2 and its hashes match the frozen identity
in GATE2_FINAL_MAP_IDENTITY.md. If not, report BLOCKED and stop.
Write only DOCSET_SYNC_ACCEPTANCE_SPEC.md and required session records.
No canonical edits. No Git mutations.
Present the spec to me criterion by criterion, each with its source, and stop at Gate 3.
```
