"""One-off: settle set-level template rows and Version History rows to one final text each. Usage: python -I -X utf8 finalize_wording.py <run_dir>"""
import re, sys
from pathlib import Path
run = Path(sys.argv[1]); W = run / "UPDATE_MAP_WORDING"
rd = lambda n: (W / n).read_text(encoding="utf-8")
wr = lambda n, t: (W / n).write_text(t, encoding="utf-8", newline="\n")
# --- C_REGRESSION: keep no superseded landing block for TPL-R2
t = rd("C_REGRESSION.md")
i = t.index("- **TPL-R2 (the README's v0.4 line)** is replaced by this text (`E`):"); j = t.index("- **TPL-R5 (per-file notes)** gains two files:")
t = t[:i] + "- **TPL-R2 (the README's v0.4 line):** the final text is in Row TPL-R2 of `C_QAM_TEMPLATES.md`.\n" + t[j:]
i = t.index("- **One consequential correction to the README text above (Row TPL-R2):**")
tail = t[i:]; m = re.search(r"<<<BEGIN\n(.*?)\nEND>>>", tail, re.S); readme = m.group(1)
t = t[:i] + "- **One consequential correction:** Row TPL-R2's README line now names thirteen changed files, because Rows TPL-14a, TPL-14b and TPL-14i change `QAM_ENTRY.md` and `QAM_STATE.md`. The final text is in Row TPL-R2 of `C_QAM_TEMPLATES.md`.\n"
t = re.sub(r"- \*\*TPL-R5 \(per-file notes\)\*\* gains two files:.*?\n(?=- )", "- **TPL-R5 (per-file notes):** the final text for every file is in Row TPL-R5 of `C_QAM_TEMPLATES.md`.\n", t, flags=re.S)
wr("C_REGRESSION.md", t)
# --- C_QAM_TEMPLATES
t = rd("C_QAM_TEMPLATES.md")
def seg(start, end):
    a = t.index(start); return a, t.index(end, a)
a, b = seg("#### Row TPL-R2 ", "#### Row TPL-R3 "); r = t[a:b]
r = re.sub(r"<<<BEGIN\n.*?\nEND>>>", lambda _: "<<<BEGIN\n" + readme + "\nEND>>>", r, count=1, flags=re.S)
k = r.index("- Span marking:")
r = r[:k] + "- Span marking: ENGINEER-PROPOSED (whole line). FINAL text (rulings K-18, SA-2; Gate 2 conditional approval).\n\n"
t = t[:a] + r + t[b:]
a, b = seg("#### Row TPL-R4 ", "#### Row TPL-R5 "); r = t[a:b]
k = r.index("- Proposed text (exact)")
label = re.findall(r"<<<BEGIN\n(.*?)\nEND>>>", r, re.S)[1]; assert "APPROVED BY THE DIRECTOR AT GATE 2" in label
r = r[:k] + f"- Proposed text (exact, FINAL; Variants A and C considered earlier are withdrawn, ruling K-18):\n\n~~~text\n<<<BEGIN\n{label}\nEND>>>\n~~~\n\n- Span marking: ENGINEER-PROPOSED; confirmed as Additional G in the Gate 2 conditional approval.\n\n"
t = t[:a] + r + t[b:]
a, b = seg("#### Row TPL-R5 ", "**Three further places that need a matching row"); 
notes = [
 ("QAM_ENTRY.md", "records the Q4 dispatch as the QA Lead's in the state table (§5)."),
 ("QAM_STATE.md", "records the Q4 dispatch as the QA Lead's in the state log."),
 ("QAM_PREFLIGHT.md", "adds Section 0 (basics first) and the QA runtime owner line."),
 ("QAM_RISK_REQUIREMENTS.md", "adds two prompts at the end of §2 (one-time effects; effect accounting). §1 is unchanged."),
 ("QAM_TEST_PLAN.md", "adds three plan-level prompts under §2, a regression pointer in §3, §9 (effects envelope) and §10 (Director walkthrough), and replaces the stop-conditions line in §5."),
 ("QAM_APPROVAL.md", "adds the series-name line in §1 and the retest-budget line in §4, and records the Q4 dispatch as the QA Lead's."),
 ("FINDINGS.md", "adds the finding ID form and the \"Found by (layer)\" column in §1, and records the Q4 dispatch as the QA Lead's."),
 ("QAM_CERTIFICATION.md", "adds the known-risk table, the limitation and backlog lines and the final regression disposition in §2."),
 ("QAM_CLEANUP_REPORT.md", "adds the provider-objects row and the review-ZIP archive row in §3."),
 ("QAM_MANIFEST.md", "adds the build-proof rows in §3."),
 ("QAM_EXECUTION_REPORT.md", "adds the Director walkthrough record in §5 and three metric rows in §8, and records the Q4 dispatch as the QA Lead's."),
 ("QAM_PACKAGING.md", "adds the regression files to the inclusion list in §3."),
 ("HANDOFFS/ENGINEERING_HANDOFF.md", "adds the production-build walk table in §1, the existing-suites table in §2 and the event-delivery line in §4."),
]
body = "\n".join(f"{f}:\n<<<BEGIN\nSet v0.4 (<EXECUTION-DATE>) {x}\nEND>>>" for f, x in notes)
r = ("#### Row TPL-R5 — per-file note on the thirteen changed files\n\n- File: the thirteen files listed below (the README has Row TPL-R2 instead)\n- Contributing IDs: none (mechanics)\n"
     "- Placement: line 3 of each file, end of line (the header blockquote; heading at line 1)\n- Anchor: end of line 3 in each file\n- Operation: INSERT-AFTER (appended to the end of line 3, after one space)\n- Proposed text (exact, FINAL), one per file:\n\n~~~text\n" + body +
     "\n~~~\n\n- Span marking: ENGINEER-PROPOSED (all). Each clause names what the approved rows change in that file.\n\n")
t = t[:a] + r + t[b:]
i = t.index("The README's v0.4 line (Row TPL-R2) names thirteen"); j = t.index("\n", i)
t = t[:i] + "The final texts of Rows TPL-R2, TPL-R4 and TPL-R5 stand in those rows, in §0.4." + t[j:]
i = t.index("- **TPL-R4 (the label):** Variant B is final."); j = t.index("- **§1.2 (credential file outside repositories):** WITHDRAWN", i)
t = t[:i] + "- **TPL-R2, TPL-R4, TPL-R5:** final text now stands in those rows, in §0.4. **TPL-R3:** not landed (a link from a template set to one run's audit folder would go stale).\n" + t[j:]
wr("C_QAM_TEMPLATES.md", t)
# --- Version History rows: merge the additions into the one row
def vh(name, extra):
    t = rd(name); L = t.split("\n")
    k = next(n for n, l in enumerate(L) if re.match(r"^\s*`?\| \d+\.\d+ \| <EXECUTION-DATE> \|", l)); l = L[k]
    pos = max(l.rfind(" IDs:"), l.rfind(" [IN-")); assert pos > 0, (name, l[-200:])
    head, ids = l[:pos], l[pos:]
    m = re.match(r"^(.*?)(\]?)(\.?\s*\|?`?\s*)$", ids, re.S)
    ids = m.group(1).rstrip() + ", IN-2026-12-24-111" + m.group(2) + m.group(3)
    L[k] = head + " " + extra + ids; t = "\n".join(L)
    a = t.index("- **Version History row:** the row proposed above lands with two exact additions"); b = t.find("\n", a)
    t = t[:a] + "- **Version History row:** the row above now holds the final text, with the regression sentence and IN-2026-12-24-111 merged in." + t[b:]
    wr(name, t); print(name, "...", L[k][-330:])
vh("C_TESTING_PLAYBOOK.md", "Regression across modules: who owns the durable tests and who owns the plan (Director ruling SA-2).")
vh("C_ARCHITECT_PLAYBOOK.md", "The contract names the functionality to be preserved, for the regression plan (Director ruling SA-2).")
vh("C_RRM_PLAYBOOK.md", "§8 pointer to the regression component (Director ruling SA-2).")
vh("C_ENGINEER_PLAYBOOK.md", "Regression: existing suites named at handoff; durable tests for repaired defects (Director ruling SA-2). Commit-kit rehearsal bounded to disposable, isolated clones (Director ruling K-17).")
t = rd("C_SOFTWARE_FACTORY_PLAYBOOK.md"); o = "§2.5 gains the one-lab-per-module rule, with a one-sentence definition of \"lab\","
assert t.count(o) == 1; wr("C_SOFTWARE_FACTORY_PLAYBOOK.md", t.replace(o, "§2.5 gains one lab per module as the default operating practice, with a definition of \"lab\" and Director discretion,"))
t = rd("C_QAM_PLAYBOOK.md"); o = "Additions, no renumbering: §3 QA Lead reads governing text before instructing; optional direct QA Lead routing for one named module."
assert t.count(o) == 1; t = t.replace(o, "Additions, no renumbering; one live clause replaced (§10: an isolated FAIL yields only to a §11 stop type). §3 QA Lead reads governing text before instructing; optional direct QA Lead routing for one named module.")
o = "\"approved Playwright tests\" is the Director's wording, kept verbatim (map §K.4 item 2)."
assert t.count(o) == 1; t = t.replace(o, "The tool wording was settled by open reading 4 (see the amendments section at the end of this file).")
wr("C_QAM_PLAYBOOK.md", t)
# --- approval record
raw = (run / "_approval_raw.txt").read_text(encoding="utf-8")
rec = f"""# Gate 2 conditional approval — the Director, with the Architect's review reply (2026-12-24)

> Recorded by Claudy, Sync Engineer seat. §1 is the Director's message word for word, extracted by script. §2 maps each item to where it is applied.

## 1. The message, verbatim

~~~~
{raw}
~~~~

## 2. Where each item is applied

| Item | Outcome | Applied in |
|---|---|---|
| Sensitive row 1 (QAM-17) | Confirmed; wording settled by open readings 1 and 4 | Row QAM-17 |
| Sensitive row 2 (QAM-23, first paragraph) | Confirmed; seats named by open reading 2 | Row QAM-23 |
| Sensitive row 3 (QAM-21, item 5) | Amended; archival verified first; Director-controlled archive; receipt fields | Rows QAM-21, TPL-07b |
| Sensitive row 4 (QAM-15) | Option (a); template line replaced; two binding sentences added; line 161 reconciled | Rows QAM-15, QAM-15b (new), TPL-13 (new) |
| Sensitive rows 5, 6 | Confirmed | Rows QA-06, QA-03 — unchanged |
| Sensitive row 7 | SFP-01 replaced; SFP-02, SFP-03 confirmed | `C_SOFTWARE_FACTORY_PLAYBOOK.md` |
| Sensitive row 8 | Confirmed as dated field notes only | Row UIUX-01 — unchanged |
| Additional A, C, D, E, F, G | Confirmed | Unchanged |
| Additional B (QAM-23, second paragraph) | Confirmed; one limiting sentence added | Row QAM-23 |
| Open reading 1 (retest release) | `RELEASED FOR Q4` is a QA Lead dispatch and readiness state | Rows QAM-17, TPL-14a … TPL-14i (new) |
| Open reading 2 (cosmetic successor) | Four seats named | Row QAM-23 |
| Open reading 3 (private archive) | Director-controlled, project-specific, receipts named, no workstation path | Rows QAM-21, TPL-07b |
| Open reading 4 (Playwright) | "approved browser tests, including Playwright where applicable" | Row QAM-17 |
| Open reading 5 (ruling identifiers) | RUL-16 (campaign reference K-14) and RUL-17 (campaign reference K-20); highest existing was RUL-15 | Rows DEP-02, DEP-01 |

## 3. Why the map is not frozen on this message

The message permits a freeze "provided the governing skill permits that approval mechanism", and otherwise asks for the exact final revision to be returned "for that final approval". The skill requires the second path. `_SKILLS/factory-docs-update/CLAUDE.md` D15: "Any words Claudy adds … appear explicitly in the UPDATE MAP §C row, marked ENGINEER-PROPOSED, before Gate 2, where Tony approves or strikes them." `sync-engineer/SKILL.md`, Stop Gate 2: the approval covers "every ENGINEER-PROPOSED wording span". Reconciliation created such spans after the Director's message: Row QAM-15b, Rows TPL-14a to TPL-14i, the two assigned ruling numbers, and the revised set-level notes. They carry out the instruction and add no new policy, but the Director has not seen them.
"""
(run / "GATE2_CONDITIONAL_APPROVAL_2026-12-24.md").write_text(rec, encoding="utf-8", newline="\n"); (run / "_approval_raw.txt").unlink()
print("done")
