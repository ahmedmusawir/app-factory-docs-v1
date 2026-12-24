"""One-off: bring MAP_STATIC.md to revision 3 (Gate 2 conditional approval) and fix Row RRM-05. Usage: python -I -X utf8 patch_static_rev3.py <tools_dir> <run_dir>"""
import re, sys
from pathlib import Path
T, W = Path(sys.argv[1]), Path(sys.argv[2]) / "UPDATE_MAP_WORDING"
p = W / "C_RRM_PLAYBOOK.md"; t = p.read_text(encoding="utf-8")
for o, n in ((" A product change wanted after certification takes one of the two recorded routes in `QAM_PLAYBOOK.md` §14, which also lists the cleanup order.",
              " A product change wanted after certification follows `QAM_PLAYBOOK.md` §14: functional changes return through QA, and only the narrow cosmetic exception there may follow a certificate without a full retest. The same section lists the cleanup order."),
             ("§10 pointer to the post-certification routes.", "§10 pointer to the post-certification rule.")):
    assert t.count(o) == 1, (t.count(o), o[:60]); t = t.replace(o, n)
t = t.rstrip("\n") + "\n\n## Reconciliation under the Gate 2 conditional approval (2026-12-24)\n\n- **RRM-05 — CORRECTED.** Revision 2 left this pointer saying \"one of the two recorded routes\", although ruling 16 had replaced those routes in Row QAM-23. The block now points to the rule as ruled. Marking `E`.\n"
p.write_text(t, encoding="utf-8", newline="\n")
p = T / "MAP_STATIC.md"; s = p.read_text(encoding="utf-8")
def sub(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:80]); s = s.replace(o, n)
def line(start, new):
    global s
    i = s.index(start); assert s.count(start) == 1, start; j = s.index("\n", i); s = s[:i] + new + s[j:]
line("| Status | **REVISED DRAFT (revision 2)", "| Status | **FINAL CANDIDATE (revision 3) — holds the Director's Gate 2 policy rulings and the exact amendments of the Director's Gate 2 conditional approval (`GATE2_CONDITIONAL_APPROVAL_2026-12-24.md`). NOT FROZEN: awaiting the Director's approval of this exact revision (identity: `GATE2_FINAL_MAP_IDENTITY.md`).** Frozen when the Gate 2 line in §O is written. |")
sub("| Existing files that gain content | 12 — `QAM_PREFLIGHT.md`", "| Existing files that gain or change content | 14 — `QAM_ENTRY.md`, `QAM_STATE.md`, `QAM_PREFLIGHT.md`")
sub("| Existing files changed by the label only | 13 |", "| Existing files changed by the label only | 11 |")
sub("the 12 changed files, the 13 relabelled files and the 3 new files", "the 14 changed files, the 11 relabelled files and the 3 new files")
sub("DEP-02 implements Director ruling K-14;", "DEP-02 implements Director ruling K-14 (RUL-16);")
sub("Row `DEP-02` is at the end of `C_DEPLOYMENT_PLAYBOOK.md`.", "Row `DEP-02` is near the end of `C_DEPLOYMENT_PLAYBOOK.md`. Row `QAM-15b` is at the end of `C_QAM_PLAYBOOK.md`; Rows `TPL-13` and `TPL-14a … i` are at the end of `C_QAM_TEMPLATES.md`.")
i = s.index("### K.3 Sensitive rows"); j = s.index("\n## ", i)
s = s[:i] + """### K.3 Sensitive rows — outcome of the Architect's review, as approved by the Director

| # | Row | Outcome |
|---|---|---|
| 1 | QAM-17, second paragraph | CONFIRMED; retest release and tool wording settled |
| 2 | QAM-23, first paragraph | CONFIRMED; the four seats named |
| 3 | QAM-21, item 5 | AMENDED with the approved clause; archival verified first |
| 4 | QAM-15 | CONFIRMED, option (a): Row TPL-13 lands; line 161 reconciled by Row QAM-15b |
| 5 | QA-06, second paragraph | CONFIRMED |
| 6 | QA-03 | CONFIRMED |
| 7 | SFP-01 · SFP-02 · SFP-03 | AMENDED (replacement text) · CONFIRMED · CONFIRMED |
| 8 | UIUX-01 | CONFIRMED as dated field notes only |
| A–G | DEP-02 · QAM-23 second paragraph · QAM-S1 · regression rows and templates · ENG-01 · QAM-02 · template label and playbook section 1 | CONFIRMED; one limiting sentence added to QAM-23's second paragraph |

### K.4 Formerly open points — all settled

| # | Point | Settled as |
|---|---|---|
| 1 | Release of a retest | `RELEASED FOR Q4` is a QA Lead dispatch and readiness state. Rows QAM-17, TPL-14a … TPL-14i. |
| 2 | "Playwright" | "approved browser tests, including Playwright where applicable" (Row QAM-17) |
| 3 | `FFM_PLAYBOOK.md` says "the accepted template set" (`:266`, `:1818`, `:1842`, `:2072`) | No change, as recommended in revision 2; not raised by the review |
| 4 | Ruling identifiers | RUL-16 (campaign reference K-14) and RUL-17 (campaign reference K-20). Highest at BASE: RUL-15. |
| 5 | Locked SR-10 and SR-11 | Left as written; parked for the QA Lead's next adoption (XB-2026-12-24-06) |
| 6 | Cosmetic successor: who does what | Engineer, QA Lead, QA Executor, Director, as given (Row QAM-23) |
| 7 | Private archive | Director-controlled, project-specific, no workstation path (Rows QAM-21, TPL-07b) |

### K.5 ENGINEER-PROPOSED wording written after the conditional approval

The skill (D15; Stop Gate 2) has the Director approve every such span before the freeze. Each carries out "Reconcile associated template rows … wording"; none adds policy.

| Row | What it does |
|---|---|
| QAM-15b | `QAM_PLAYBOOK.md:161`: "unless the plan's stop conditions require otherwise" → "unless a stop type in §11 applies" |
| TPL-14a … TPL-14i | Nine places in six templates: the Q4 dispatch is the QA Lead's, not a Director release |
| RRM-05 | Pointer corrected: it still named the two post-certification routes that ruling 16 replaced |
| TPL-R2, TPL-R5, TPL-07b | README line, per-file notes and cleanup row brought in line with the rows above |
| DEP-01, DEP-02 | The numbers RUL-16 and RUL-17 |
| Version History rows | `QAM`, `RRM`, `SOFTWARE_FACTORY`, `DEPLOYMENT`, `TESTING`, `ARCHITECT`, `ENGINEER` rows name the final content |
""" + s[j:]
line("- [ ] Chief Architect's review of the sensitive rows", "- [x] Chief Architect's review of the sensitive rows — completed; reply approved by the Director 2026-12-24.")
line("- [ ] Gate 2 — this revised map APPROVED", "- [x] Gate 2 CONDITIONAL APPROVAL given by the Director on 2026-12-24, \"subject to the exact amendments and interpretations below\" — verbatim in `GATE2_CONDITIONAL_APPROVAL_2026-12-24.md`. Amendments applied in this revision.\n- [ ] Gate 2 — this exact revision APPROVED by the Director at `<date/time>` (route LARGE confirmed; NO-CHANGE parts approved: D-06 first paragraph, QDB-13 item 3; PDC-24 … PDC-26 split; §K.5 wording approved) — **MAP FROZEN**")
sub("points for the Architect's review listed in §K.4", "Architect's review completed; all points settled (§K.4)")
p.write_text(s, encoding="utf-8", newline="\n"); print("static at revision 3")
