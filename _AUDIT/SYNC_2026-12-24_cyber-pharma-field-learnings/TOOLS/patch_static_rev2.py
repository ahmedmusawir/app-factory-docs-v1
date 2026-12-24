"""One-off patch: bring MAP_STATIC.md to revision 2 (Director's Gate 2 policy rulings). Usage: python -I patch_static_rev2.py <tools_dir>"""
import sys
from pathlib import Path

T = Path(sys.argv[1])
p = T / "MAP_STATIC.md"
s = p.read_text(encoding="utf-8")


def sub(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:80])
    s = s.replace(old, new)


def section(start, new, level="## "):
    global s
    i = s.index(start)
    cands = [x for x in (s.find("\n" + level, i + len(start)), s.find("\n## ", i + len(start))) if x != -1]
    end = min(cands) if cands else len(s)
    s = s[:i] + new.rstrip("\n") + "\n" + s[end:]


sub("| Status | **DRAFT — presented at Gate 2, awaiting Operator APPROVED.** Frozen when the Gate 2 line in §O is written. |",
    "| Status | **REVISED DRAFT (revision 2) — incorporates the Director's Gate 2 policy rulings of 2026-12-24. Awaiting the Chief Architect's review of the sensitive rows and the Director's explicit approval.** Frozen when the Gate 2 line in §O is written. |")
sub("| Execution route | Local git at a Hub clone (standing ruling 2026-08-05) — subject to decision K-14 |",
    "| Execution route | Local git at a Hub clone (standing ruling 2026-08-05; reaffirmed by Director ruling K-14, 2026-12-24: the designated Sync Engineer performs the Hub's Git operations; publication after Gate 4; the Director alone opens the pull request and merges) |")
sub("Final dispositions. Classes and IDs were approved at Gate 1. **Tally of the 103 journal entries, counted from the rows below:** {{A_TALLY}}.",
    "Final dispositions. Classes and IDs were approved at Gate 1. Two items were admitted afterwards by Director rulings SA-1 and SA-2 (IN-2026-12-24-110 and -111). **Tally of the 103 journal entries and those two items, counted from the rows below:** {{A_TALLY}}.")
sub("\"CHANGE + NO-CHANGE\" and \"CHANGE + DEFERRED\" mark an entry of which one part lands and one part does not; the Note column says which. The NO-CHANGE and DEFERRED parts are proposals that become valid only when the Operator approves this map (D17).",
    "\"CHANGE + NO-CHANGE\" and \"CHANGE + REJECTED\" mark an entry of which one part lands and one part does not; the Note column says which. A NO-CHANGE part is a proposal that becomes valid only when the Operator approves this map (D17). The REJECTED part is the Director's ruling K-13.")
sub("or are deliberately left standing (rulings K-04 and K-08, decisions K-13 and K-15).", "or are deliberately left standing (rulings K-04, K-08, K-13 and K-15).")
sub("**Rows that exist in a wording file but are NOT proposed:** Row QAM-18 (credential file outside repositories — decision K-13) and the whole of `ALT_NOT_PROPOSED_HANDOFF_PACKAGE_PLAYBOOK.md`. They are kept as recorded alternatives and land only if the Operator says so.",
    "**Rows that exist in a wording file but do NOT land:** Row QAM-18 (credential file outside repositories — REJECTED, ruling K-13), the five conditional spans in `C_QAM_TEMPLATES.md` §1.2 (same ruling), Row TPL-R3, and the whole of `ALT_NOT_PROPOSED_HANDOFF_PACKAGE_PLAYBOOK.md`. They are kept as the record of what was considered.\n\n**Where the rows are.** Rows named `QAM-R…`, `QA-07`, `TEST-02`, `ENG-03`, `ARCH-03`, `RRM-06`, `TPL-11…` and `TPL-12…` are in `C_REGRESSION.md` (rulings SA-1, SA-2). Row `QAM-S1` is in `Q_SCOPE_AMENDMENT_01.md`. Row `QAM-00` is in the revision log at the end of `C_QAM_PLAYBOOK.md`. Row `DEP-02` is at the end of `C_DEPLOYMENT_PLAYBOOK.md`. All other rows are in the wording file named in the table. Each wording file ends with a \"Revision after the Director's Gate 2 policy rulings\" section; where that section gives a revised Version History row, it replaces the one at the top of the file.")
sub("**Consequential rows** (carry no intake ID of their own): {{ORPHAN_ROWS}} — the field-note sentence after the \"pilot did not exercise a repair round\" statement.",
    "**Rows that carry no intake ID of their own:** {{ORPHAN_ROWS}}. RRM-03 is the field-note sentence after the \"pilot did not exercise a repair round\" statement; DEP-02 implements Director ruling K-14; QAM-00 is the template-set header line.")

section("### The QAM template set (not a canonical document; decision K-18)", """### The QAM template set (not a canonical document; ruling K-18 — approved in principle)

`03_BUILD_METHODOLOGY/_templates/QAM/` — set v0.3, 25 files. **Proposed: set v0.4, 28 files.**

| Reconciled figure | Value | How it is checked |
|---|---|---|
| Files in set v0.3 at BASE | 25 | `git ls-tree -r --name-only <BASE> 03_BUILD_METHODOLOGY/_templates/QAM` |
| New files in v0.4 | 3 — `REGRESSION/REGRESSION_PLAN.md`, `REGRESSION/REGRESSION_MATRIX.md`, `REGRESSION/REGRESSION_RESULTS.md` (full text in `PROPOSED_CONTENT/`) | present at the candidate, equal to the proposed text with the date filled in |
| Files in set v0.4 | 28 | count at the candidate |
| Existing files that gain content | 12 — `QAM_PREFLIGHT.md`, `QAM_RISK_REQUIREMENTS.md` (§2 only), `QAM_TEST_PLAN.md`, `QAM_APPROVAL.md`, `FINDINGS.md`, `QAM_CERTIFICATION.md`, `QAM_CLEANUP_REPORT.md`, `QAM_MANIFEST.md`, `QAM_EXECUTION_REPORT.md`, `QAM_PACKAGING.md`, `HANDOFFS/ENGINEERING_HANDOFF.md`, and `README.md` (set-level rows and the files table) | rows below |
| Existing files changed by the label only | 13 | the label span and nothing else differs from BASE |
| Label occurrences reworded | 47, in all 25 existing files | count of the old string at the candidate = 0 |
| Archive of the superseded set | `_ARCHIVE/QAM_TEMPLATES_v0_3/` — 25 files, same relative paths | Git-object method, file by file |
| Rows | {{N_TPL_ROWS}} entries: {{TPL_ROWS}} (`NEW-TPL` stands for the three new files) | `C_QAM_TEMPLATES.md`, `C_REGRESSION.md` Part 3 |

**The label (ruling K-18: "Ensure accurate authority and review labels. Director approval must not be represented as independent QA Lead acceptance. Do not claim QA Lead review until that review actually occurs."):** `TEMPLATE SET v0.4 — SET v0.3 ACCEPTED BY THE QA LEAD WITH EXACT AMENDMENTS (2026-10-14), AMENDMENTS ARCHITECT-VERIFIED; v0.4 ADDITIONS APPROVED BY THE DIRECTOR AT GATE 2 OF DOCSET SYNC SYNC_2026-12-24, NOT REVIEWED BY THE QA LEAD; INSTALLED BY DOCSET SYNC.` The README's v0.4 line says the same and is to be updated when the QA Lead's review happens.

**What is not touched in the set:** the locked standing requirements QAM-SR v1.0 (`QAM_RISK_REQUIREMENTS.md` §1), including SR-5 (credential file — retained by ruling K-13), SR-10 (human checks) and SR-11 (regression scope). The new playbook rules are stricter than SR-10 and more detailed than SR-11 and contradict neither; bringing the standing requirements up to them is the QA Lead's next adoption record (XB-2026-12-24-06).

**Regression structure and rationale (ruling SA-2):** `C_REGRESSION.md` §0 — what exists today, why three files in their own folder, what is extended instead of duplicated, and the line-by-line reconciliation with DC-002.

**Row QAM-00** (the "Template set" header line of `QAM_PLAYBOOK.md`, L8) lands with the set.
""", level="### ")

sub("| `03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md` | Tier 3 — both candidates name it; the subject is a build method | `> **Version:** 1.0 · **Date:** <EXECUTION-DATE> · **Status:** Active` | Row and Pairs-with in `UPDATE_MAP_WORDING/D_PROTOTYPING_PLAYBOOK.md` §1 | §G | IN-2026-12-24-005, -006, -084 … -105 |",
    "| `03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md` | Tier 3 — both candidates name it; the subject is a build method | `> **Version:** 1.0 · **Date:** <EXECUTION-DATE> · **Status:** Active` | Row and Pairs-with in `UPDATE_MAP_WORDING/D_PROTOTYPING_PLAYBOOK.md` §1 | §G | IN-2026-12-24-005, -006, -084 … -105 |\n\n**New template files (not canonical documents; no header law, no MANIFEST row of their own; part of template set v0.4):**\n\n| File | Purpose | IDs |\n|---|---|---|\n| `03_BUILD_METHODOLOGY/_templates/QAM/REGRESSION/REGRESSION_PLAN.md` | What the module must not break, and how that will be proven | IN-2026-12-24-111 |\n| `03_BUILD_METHODOLOGY/_templates/QAM/REGRESSION/REGRESSION_MATRIX.md` | One traceable row per protected feature or workflow | IN-2026-12-24-111 |\n| `03_BUILD_METHODOLOGY/_templates/QAM/REGRESSION/REGRESSION_RESULTS.md` | What ran, on which candidate, with what outcome | IN-2026-12-24-111 |")

section("## E. Stale / superseded material", """## E. Stale / superseded material

| Path | Action | Evidence | Authority |
|---|---|---|---|
| `session_2026-07-07.md`, `session_2026-07-08.md`, `session_2026-07-12.md`, `session_2026-08-05.md`, `session_2026-08-10.md`, `session_2026-09-26.md` (six tracked files at the repository root, deleted on disk before this run) | **Delete — one separate housekeeping commit covering only these six deletions**, on the run branch, inside the publication workflow (no extra push, nothing written to `main`). Not restored. | Present at clone time; no commit deletes them; shell history holds `del .\\session_2026*` (`GATE1_APPROVAL_AND_RULINGS_2026-12-24.md` §4) | Director ruling K-19: "The deletion … was intentional. Do not restore them. Authorize one separate, clearly identified housekeeping commit covering only those exact six deletions." |
| `03_BUILD_METHODOLOGY/_templates/QAM/` set v0.3 (25 files) | Archive to `_ARCHIVE/QAM_TEMPLATES_v0_3/` before any template row lands | `_templates/QAM/README.md:5` | Director ruling K-18 |

No canonical document is deleted, renamed or moved. All other historical records are preserved: `agent_docs/SESSIONS/session_2026-10-18.md`, every file under `agent_docs/RESPONSES/`, `_AUDIT/` and `_ARCHIVE/` are untouched.
""")

sub("| MANIFEST rows | Version and Date of the {{N_DOCS_EDITED}} bumped documents updated FROM their headers; one new row for `PROTOTYPING_PLAYBOOK` (text in `D_PROTOTYPING_PLAYBOOK.md` §1); MANIFEST header Date bumped; NOT archived (Ruling 7) | header = row for every touched document |",
    "| MANIFEST rows | Version and Date of the {{N_DOCS_EDITED}} bumped documents updated FROM their headers; one new row for `PROTOTYPING_PLAYBOOK` (text in `D_PROTOTYPING_PLAYBOOK.md` §1); MANIFEST header Date bumped; NOT archived (Ruling 7). **One Purpose cell changes** (`MANIFEST.md:47`, the QAM_PLAYBOOK row): \"Mandatory module QAM and accepted _templates/QAM set\" → \"Mandatory module QAM with its regression component; the _templates/QAM set (v0.4)\" — ENGINEER-PROPOSED, so the index does not call set v0.4 \"accepted\" before the QA Lead has reviewed it (ruling K-18). The templates still have no MANIFEST rows of their own (`MANIFEST.md:6`). | header = row for every touched document |")
sub("| CHANGELOG | One row per bumped or new canonical document ({{N_DOCS_EDITED}} bumped + {{N_NEW}} new), exact ledger format, intake IDs in the last column, under \"## Ongoing entries\"; one further row for template set v0.4 if K-18 is approved; header Date bumped; NOT archived | row count = bumped + new documents (+1) |",
    "| CHANGELOG | One row per bumped or new canonical document ({{N_DOCS_EDITED}} bumped + {{N_NEW}} new), exact ledger format, intake IDs in the last column, under \"## Ongoing entries\"; one further row for template set v0.4 (25 → 28 files; v0.3 archived; three regression templates; Director-approved, QA Lead review pending); header Date bumped; NOT archived | row count = bumped + new documents + 1 |")
sub("Plus `_ARCHIVE/QAM_TEMPLATES_v0_3/` (25 files) if K-18 is approved. | Git-object method per file |", "Plus `_ARCHIVE/QAM_TEMPLATES_v0_3/` (25 files; ruling K-18). | Git-object method per file |")
sub("| README / index files | `_templates/QAM/README.md` rows TPL-R1, TPL-R2 (K-18) | present |", "| README / index files | `_templates/QAM/README.md` rows TPL-R1, TPL-R2 (revised text in `C_REGRESSION.md`), TPL-12a | present |")
sub("| NO | PARKED — no intake item authorizes editing the row; the Operator's confirmation for THIS run is requested in K-14 |",
    "| NO | **REPAIR authorized by Director ruling K-14** — Row DEP-02 replaces the row (no longer parked) |")
sub("| YES if the playbook moves to 1.1 | Carried by Row TPL-R1 if K-18 is approved; if templates are parked, the line is left and recorded as caused drift for the template job |",
    "| YES (the playbook moves to 1.1) | CLEARED by Row TPL-R1 (ruling K-18) |")
sub("| SR-5 for D-16's credential-file rule (K-13); SR-10 if DC-001 is approved (SA-1) | NO |",
    "| SR-10 (human checks) and SR-11 (regression scope) may be brought up to the new playbook rules of rulings SA-1 and SA-2 at the QA Lead's next adoption. SR-5 (credential file) stands as written — retained by ruling K-13. | NO |")

section("## K. Operator decisions", (T / "K_SECTION.md").read_text(encoding="utf-8"))
sub("| \"Preserve default routing with explicitly activated direct QA Lead routing.\" | Ruling K-04 |",
    "| \"Retain the established .env.qa.local convention inside the local application project. … Preserve the existing locked doctrine accordingly.\" | Ruling K-13 | `QAM_PLAYBOOK.md:198`; `_templates/QAM/QAM_RISK_REQUIREMENTS.md:26` (SR-5), `QAM_PREFLIGHT.md:49`, `QAM_ENTRY.md:37`, `:52`, `README.md:57`, `AUTOMATION/README.md:7` | Those lines byte-identical to BASE apart from the set label |\n| Application-module Git authority is Director-only for every mutation; the Hub exception is never generalized | Ruling K-14 | `DEPLOYMENT_PLAYBOOK.md:31–37`; `RRM_PLAYBOOK.md:85`; `BIM_PLAYBOOK.md` §6–§7; `ENGINEER_PLAYBOOK.md:116` | Byte-identical lines |\n| \"Preserve default routing with explicitly activated direct QA Lead routing.\" | Ruling K-04 |")
sub("  1. `chore(sync): run-state checkpoint [2026-12-24]` — the expected run-state set, by explicit paths; `INTAKE_SNAPSHOT/` staged with end-of-line conversion off so the blobs carry the received bytes.",
    "  1. `chore(sync): run-state checkpoint [2026-12-24]` — the expected run-state set, by explicit paths; `INTAKE_SNAPSHOT/` staged with end-of-line conversion off so the blobs carry the received bytes.\n  1a. `chore(housekeeping): remove six historical root session files [K-19]` — exactly the six deletions of §E and nothing else (Director ruling K-19). `git show --stat` on it must list six deleted files. It rides the one authorized push with everything else; nothing is pushed early and nothing touches `main`.")
sub("  3. If K-18 is approved: `docs(QAM-TEMPLATES): set v0.4 - field additions, set v0.3 archived [<IDs>]`.",
    "  3. `docs(QAM-TEMPLATES): set v0.4 - field additions and regression templates, set v0.3 archived [<IDs>]` — the 25-file archive, the 12 changed files, the 13 relabelled files and the 3 new files in one commit.")
sub("**Also expected, and never committed during the run:** the six deleted `session_2026-0*.md` files of §E (ruling K-10).",
    "**Also expected until commit 1a:** the six deleted `session_2026-0*.md` files of §E (rulings K-10, K-19) — committed alone in step 1a, never mixed into another commit.")
sub("template rows (if K-18): {{N_TPL_ROWS}}", "template rows: {{N_TPL_ROWS}} (set v0.3 has 25 files; set v0.4 has 28)")
sub("- Overrides logged before Gate 2: none. Operator instructions recorded: \"Route this campaign LARGE\"; \"Independent QA is required\"; supplemental reference review; `_INBOX/.gitkeep` approved for publication.\n- [ ] Gate 2 — this map APPROVED by the Operator at `<date/time>` (route LARGE confirmed; NO-CHANGE and DEFERRED parts approved: D-06 first paragraph, QDB-13 item 3, D-16 location rule, PDC-24 … PDC-26 split; decisions K-13 … K-23, SA-1, SA-2 as ruled) — **MAP FROZEN**",
    "- Overrides logged before Gate 2: one — \"DIRECTOR OVERRIDE: DO NOT DEFER THE REQUIREMENT\" (ruling SA-2), overriding the Engineer's recommendation to defer DC-002; the regression component is in this map. Operator instructions recorded: \"Route this campaign LARGE\"; \"Independent QA is required\"; supplemental reference review; `_INBOX/.gitkeep` approved for publication and preserved permanently.\n- [x] Gate 2 POLICY RULINGS given by the Director on 2026-12-24 (K-13 … K-23, SA-1, SA-2, standing QA Executor authority, post-certification exception, Architect review required) — recorded verbatim in `GATE2_POLICY_RULINGS_2026-12-24.md`. **\"This is approval of the policy decisions below, NOT final approval of the revised UPDATE MAP.\"**\n- [ ] Chief Architect's review of the sensitive rows — `JARVIS_GATE2_SENSITIVE_ROWS_REVIEW.md` delivered 2026-12-24; outcome pending.\n- [ ] Gate 2 — this revised map APPROVED by the Director at `<date/time>` (route LARGE confirmed; NO-CHANGE parts approved: D-06 first paragraph, QDB-13 item 3; PDC-24 … PDC-26 split; any wording changed by the Architect's review applied first) — **MAP FROZEN**")
sub("| no unresolved conflict | K-13 … K-17 await ruling | NO until ruled |", "| no unresolved conflict | K-13 … K-17 ruled on 2026-12-24; points for the Architect's review listed in §K.4 | route already LARGE |")
section("## Q. Scope Amendment 01 — proposals from the supplemental evidence", """## Q. Scope Amendment 01 — items admitted from the supplemental evidence

Both proposals of `UPDATE_MAP_WORDING/Q_SCOPE_AMENDMENT_01.md` were ruled on by the Director on 2026-12-24:

- **SA-1 (DC-001) — APPROVED.** Minted IN-2026-12-24-110. Row QAM-S1 (the mandatory human Director walkthrough within Q2), Row QAM-R6 (definition of a conforming pack) and template Rows TPL-11a and TPL-11b (the walkthrough plan and record).
- **SA-2 (DC-002) — DIRECTOR OVERRIDE: not deferred.** Minted IN-2026-12-24-111. The regression component: Rows QAM-R1 … QAM-R6, QA-07, TEST-02, ENG-03, ARCH-03, RRM-06, template Rows TPL-12a … TPL-12f, and three new template files. Structure, rationale and the reconciliation with DC-002: `C_REGRESSION.md` §0.

The supplemental evidence also corrected rows already in scope; each correction is recorded in its row and summarized in `REFERENCE_INDEX.md` Part B3.
""")
p.write_text(s, encoding="utf-8", newline="\n")
print("static patched to revision 2:", s.count("\n"), "lines")
