"""Assemble UPDATE_MAP.md for SYNC_2026-12-24_cyber-pharma-field-learnings.

Computed parts (never typed by hand): the intake ledger (section A), the cluster table (B), the propagation
results (B/F), the touch list (C), all counts (N, P). Static parts come from MAP_STATIC.md (hand-authored).
Also writes dispositions into PROPAGATION.tsv. Read-only on canonical files.
Usage: python -I build_map.py <repo_root> <run_folder> <static_md>
"""
import json
import re
import subprocess
import sys
from pathlib import Path

repo, run, static = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
W = run / "UPDATE_MAP_WORDING"
BASE = "bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a"
entries = json.loads((run / "INTAKE_ENTRIES.json").read_text(encoding="utf-8"))["entries"]
entries += [
 {"id": "IN-2026-12-24-110", "local_id": "DC-001", "file": "(supplemental reference: Architect campaign journal, ABM007_FINAL; admitted by Director ruling SA-1)", "line": 0, "title": "Mandatory human Director walkthrough within Q2 for every future QAM"},
 {"id": "IN-2026-12-24-111", "local_id": "DC-002", "file": "(Director ruling SA-2, with the Architect's DC-002 wording reconciled)", "line": 0, "title": "Mandatory regression component in every future QAM"},
]
by_local = {e["local_id"]: e for e in entries}

# ---------------------------------------------------------------- final dispositions (authored)
NEW = "NEW-DOC"
D = {
 "D-01": ("CHANGE", ["QAM-01"], ""), "D-02": ("CHANGE", ["QAM-15", "QAM-15b", "TPL-13"], "confirmed with the template amendment (Gate 2 conditional approval, option a)"),
 "D-03": ("CHANGE", ["QAM-12", "TPL-01a"], ""), "D-04": ("CHANGE", ["QAM-13"], "one evidence line not supported by the records; rule kept"),
 "D-05": ("CHANGE", ["ENG-01", "QAM-05", "TPL-09a"], "10x Lab part parked XB-01"),
 "D-06": ("CHANGE + NO-CHANGE", ["RRM-01"], "first paragraph already true at RRM_PLAYBOOK.md:87 (NO-CHANGE proposal); 10x Lab part parked XB-01"),
 "D-07": ("CHANGE", ["ENG-01"], "rehearsal bounded to disposable, isolated clones (ruling K-17)"),
 "D-08": ("CHANGE", ["QAM-09", "TPL-02a", "TPL-10a"], ""), "D-09": ("CHANGE", ["QAM-21"], ""),
 "D-10": ("CHANGE", ["QA-02", "TEST-01"], ""), "D-11": ("CHANGE", ["QAM-14", "QA-05"], "timing words not landed; see SA-1"),
 "D-12": ("CHANGE", ["QAM-06"], ""), "D-13": ("CHANGE", ["QA-01", "ARCH-02"], "cited incident not in the records; rule proposed on the journal alone"),
 "D-14": ("CHANGE", ["QAM-10", "TPL-04a", "TPL-05a"], "10x Lab part parked XB-01"),
 "D-15": ("CHANGE", ["QAM-04"], "cited incident not in the records"),
 "D-16": ("CHANGE + REJECTED", ["QAM-21", "QAM-19", "TPL-07b"], "cleanup sequence lands; credential-file relocation REJECTED by the Director (ruling K-13; Row QAM-18 withdrawn)"),
 "D-17": ("CHANGE", ["QAM-23", "RRM-05"], "its two routes replaced by the Director's narrow cosmetic exception (ruling 16)"), "D-18": ("CHANGE", ["QAM-20"], "purpose lands; mechanism superseded by QDB-14 (evidence in row)"),
 "D-19": ("CHANGE", ["QAM-09", "TPL-02b"], ""), "D-20": ("CHANGE", ["SFP-01"], "wording replaced by the approved text (Gate 2 conditional approval)"),
 **{f"T-{n:02d}": ("CHANGE", ["STRIPE-01"], "dated field note (K-06)") for n in range(1, 8)},
 "T-08": ("CHANGE", ["DB-01"], "dated field note (K-06)"),
 **{f"T-{n:02d}": ("CHANGE", ["AUTH-01"], "dated field note (K-06)") for n in (9, 10)},
 "T-11": ("CHANGE", ["AUTH-01"], "dated field note; conflicts with a live route example (K-16)"),
 "T-12": ("CHANGE", ["STATE-01"], "dated field note (K-06)"),
 "T-13": ("CHANGE", ["UIUX-01"], "dated field note; engineering proof only"), "T-14": ("CHANGE", ["UIUX-01"], "dated field note; engineering proof only"),
 "QDB-01": ("CHANGE", ["QAM-16"], ""), "QDB-02": ("CHANGE", ["QAM-15"], ""), "QDB-03": ("CHANGE", ["QAM-17", "TPL-14a", "TPL-14b", "TPL-14c", "TPL-14d", "TPL-14e", "TPL-14f", "TPL-14g", "TPL-14h", "TPL-14i"], "its wording replaced by the Director's standing QA Executor authority (ruling 15); Q4 dispatch reconciled in the templates (open reading 1)"),
 "QDB-04": ("CHANGE", ["QAM-02", "QAM-17", "RRM-02"], "ruling K-04; narrowed to the recorded form"),
 "QDB-05": ("CHANGE", ["QAM-09", "QAM-10", "TPL-03a", "TPL-04b"], ""),
 "QDB-06": ("CHANGE", ["QAM-07", "TPL-01c"], "ruling K-03"), "QDB-07": ("CHANGE", ["QAM-07"], ""),
 "QDB-08": ("CHANGE", ["QAM-14", "QAM-08", "QA-05", "TPL-03d"], ""), "QDB-09": ("CHANGE", ["QAM-08"], ""),
 "QDB-10": ("CHANGE", ["QAM-08", "STRIPE-02", "TPL-03b"], "10x Lab part parked XB-01"),
 "QDB-11": ("CHANGE", ["QAM-08", "TEST-01"], "template field already exists (AC_EVIDENCE_MATRIX.md:11)"),
 "QDB-12": ("CHANGE", ["QAM-08", "QAM-05", "STRIPE-02", "TPL-09b"], ""),
 "QDB-13": ("CHANGE + NO-CHANGE", ["QAM-03", "QAM-04"], "items 1, 2, 4 land; item 3 NOT landed (contradicted by a recorded Director ruling); 10x Lab part parked XB-01"),
 "QDB-14": ("CHANGE", ["QAM-20"], ""), "QDB-15": ("CHANGE", ["RRM-02", "QAM-17"], ""), "QDB-16": ("CHANGE", ["RRM-02", "ENG-02"], ""),
 "QDB-17": ("CHANGE", ["RRM-02"], ""), "QDB-18": ("CHANGE", ["QAM-17"], ""), "QDB-19": ("CHANGE", ["QAM-22", "TPL-06"], ""),
 "QDB-20": ("CHANGE", ["QAM-09", "QAM-21", "TPL-07a"], ""), "QDB-21": ("CHANGE", ["QAM-19"], ""),
 "QDB-22": ("CHANGE", ["QAM-24", "TPL-05b", "TPL-05c", "TPL-10b"], ""),
 "QDC-01": ("CHANGE", ["QAM-04"], ""), "QDC-02": ("CHANGE", ["QAM-16"], ""), "QDC-03": ("CHANGE", ["QAM-06", "QAM-12", "TPL-01b"], ""),
 "QDC-04": ("CHANGE", ["QAM-04"], "ruling K-05"), "QDC-05": ("CHANGE", ["ENG-01", "QAM-05", "QAM-13", "TEST-01", "TPL-08"], ""),
 "QDC-06": ("CHANGE", ["QAM-13"], "lands as the Director-granted exception"), "QDC-07": ("CHANGE", ["QAM-15"], ""),
 "QDC-08": ("CHANGE", ["QAM-04"], "cited incident not in the records"),
 "QDC-09": ("CHANGE", ["DEP-01", "ENG-02"], ""), "QDC-10": ("CHANGE", ["DEP-01", "QA-04"], ""), "QDC-11": ("CHANGE", ["DEP-01"], ""),
 "QDC-12": ("CHANGE", ["QAM-06", "RRM-01"], "high-risk: merge and Git governance"),
 "QDC-13": ("CHANGE", ["QAM-23", "DEP-01"], "approved with eight mandatory conditions as the alternative procedure (ruling K-15)"),
 "QDC-14": ("CHANGE", ["QAM-11"], ""), "QDC-15": ("CHANGE", ["RRM-04"], "10x Lab part parked XB-01"),
 "QDC-16": ("CHANGE", ["QAM-08", "QAM-22", "TPL-03c"], ""), "QDC-17": ("CHANGE", ["QAM-08", "STRIPE-02"], "10x Lab part parked XB-01"),
 "QDC-18": ("CHANGE", ["QAM-14"], ""), "QDC-19": ("CHANGE", ["QAM-02", "QAM-17", "RRM-02"], "ruling K-04; narrowed to the recorded form"),
 "QDC-20": ("CHANGE", ["QA-06", "AUTH-01", "DEP-01"], "high-risk: auth"), "QDC-21": ("CHANGE", ["QAM-19", "DEP-01"], ""),
 "PDC-01": ("CHANGE", [NEW, "SFP-02", "ARCH-01", "QA-03"], "rulings K-01, K-02"), "PDC-02": ("CHANGE", [NEW], ""),
 "PDC-03": ("CHANGE", [NEW, "ENG-02"], "one sentence not carried (conflicts with ENGINEER_PLAYBOOK §15)"),
 "PDC-04": ("CHANGE", [NEW, "QAM-08"], ""), "PDC-05": ("CHANGE", [NEW, "ARCH-01"], ""), "PDC-06": ("CHANGE", [NEW, "ENG-02"], ""),
 "PDC-07": ("CHANGE", [NEW], ""), "PDC-08": ("CHANGE", [NEW, "QAM-04"], "HANDOFF_PACKAGE_PLAYBOOK: no change (conflicts with that package's design)"),
 "PDC-09": ("CHANGE", [NEW], ""), "PDC-10": ("CHANGE", [NEW, "QAM-04"], "ruling K-05"),
 "PDC-11": ("CHANGE", [NEW, "QA-06"], "high-risk: protected data; extension to modules flagged"),
 **{f"PDC-{n}": ("CHANGE", [NEW], "") for n in (12, 13, 14, 15, 17, 19, 20, 22)},
 "PDC-16": ("CHANGE", [NEW, "QA-03"], ""), "PDC-18": ("CHANGE", [NEW, "QAM-22"], ""), "PDC-21": ("CHANGE", [NEW, "ARCH-01"], ""),
 "PDC-23": ("CHANGE", ["QA-03", "SFP-03"], "high-risk: QA verdict authority"),
 **{f"PDC-{n}": ("SPLIT", [], "returned to the project: XB-2026-12-24-03") for n in (24, 25, 26)},
}
D["DC-001"] = ("CHANGE", ["QAM-S1", "QAM-R6", "TPL-11a", "TPL-11b"], "Director ruling SA-1 (approved)")
D["DC-002"] = ("CHANGE", ["QAM-R1", "QAM-R2", "QAM-R3", "QAM-R4", "QAM-R5", "QAM-R6", "QA-07", "TEST-02", "ENG-03", "ARCH-03", "RRM-06", "TPL-12a", "TPL-12b", "TPL-12c", "TPL-12d", "TPL-12e", "TPL-12f", "NEW-TPL"], "Director override SA-2 (not deferred)")
assert set(D) == set(by_local), (set(by_local) - set(D), set(D) - set(by_local))

# ---------------------------------------------------------------- docs and rows
DOCS = [  # execution order: lightest blast radius first (MANIFEST <- count at BASE)
 ("PROTOTYPING_PLAYBOOK", "03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md", None, "D_PROTOTYPING_PLAYBOOK.md", [NEW]),
 ("STRIPE_SUBSCRIPTIONS_PLAYBOOK", "04_REFERENCE_MANUALS/STRIPE_SUBSCRIPTIONS_PLAYBOOK.md", "STRIPE", "C_STRIPE_SUBSCRIPTIONS_PLAYBOOK.md", None),
 ("DEPLOYMENT_PLAYBOOK", "03_BUILD_METHODOLOGY/DEPLOYMENT_PLAYBOOK.md", "DEP", "C_DEPLOYMENT_PLAYBOOK.md", None),
 ("RRM_PLAYBOOK", "03_BUILD_METHODOLOGY/RRM_PLAYBOOK.md", "RRM", "C_RRM_PLAYBOOK.md", None),
 ("QAM_PLAYBOOK", "03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md", "QAM", "C_QAM_PLAYBOOK.md", None),
 ("DATABASE_MANUAL", "04_REFERENCE_MANUALS/DATABASE_MANUAL.md", "DB", "C_DATABASE_MANUAL.md", None),
 ("STATE_MANAGEMENT_MANUAL", "04_REFERENCE_MANUALS/STATE_MANAGEMENT_MANUAL.md", "STATE", "C_STATE_MANAGEMENT_MANUAL.md", None),
 ("UI_UX_BUILDING_MANUAL", "05_DESIGN_SYSTEM/UI_UX_BUILDING_MANUAL.md", "UIUX", "C_UI_UX_BUILDING_MANUAL.md", None),
 ("AUTH_MANUAL", "04_REFERENCE_MANUALS/AUTH_MANUAL.md", "AUTH", "C_AUTH_MANUAL.md", None),
 ("QA_PLAYBOOK", "03_BUILD_METHODOLOGY/QA_PLAYBOOK.md", "QA", "C_QA_PLAYBOOK.md", None),
 ("ARCHITECT_PLAYBOOK", "02_PIPELINE_AGENTS/ARCHITECT_PLAYBOOK.md", "ARCH", "C_ARCHITECT_PLAYBOOK.md", None),
 ("ENGINEER_PLAYBOOK", "02_PIPELINE_AGENTS/ENGINEER_PLAYBOOK.md", "ENG", "C_ENGINEER_PLAYBOOK.md", None),
 ("SOFTWARE_FACTORY_PLAYBOOK", "01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md", "SFP", "C_SOFTWARE_FACTORY_PLAYBOOK.md", None),
 ("TESTING_PLAYBOOK", "03_BUILD_METHODOLOGY/TESTING_PLAYBOOK.md", "TEST", "C_TESTING_PLAYBOOK.md", None),
]
NOT_PROPOSED = {"QAM-18"}
manifest = (repo / "MANIFEST.md").read_text(encoding="utf-8")


def back_count(name):
    m = re.search(rf"^\| {name} \| .*\| (\d+) \|\s*$", manifest, re.M)
    return int(m.group(1)) if m else 0


def live_version(path):
    p = repo / path
    if not p.exists():
        return None
    for ln in p.read_text(encoding="utf-8").split("\n")[:10]:
        m = re.search(r"\*\*Version:\*\* ([0-9.]+) ·", ln)
        if m:
            return m.group(1)


def bump(v):
    parts = v.split(".")
    parts[1] = str(int(parts[1]) + 1)
    if len(parts) == 3:
        parts[2] = "0"
    return ".".join(parts)


def rows_in(fname, prefix):
    ids = []
    for f in (fname, "C_REGRESSION.md", "Q_SCOPE_AMENDMENT_01.md"):
        t = (W / f).read_text(encoding="utf-8")
        for r in re.findall(rf"^#+ Row ({prefix}-[0-9A-Za-z]+)", t, re.M):
            if r not in ids and r not in NOT_PROPOSED:
                ids.append(r)
    if prefix == "QAM":
        ids.insert(0, "QAM-00")
    return ids


doc_rows, row_doc = {}, {}
for name, path, prefix, wfile, fixed in DOCS:
    rows = fixed or rows_in(wfile, prefix)
    doc_rows[name] = rows
    for r in rows:
        row_doc[r] = name
tpl_rows = []
for f in ("C_QAM_TEMPLATES.md", "C_REGRESSION.md"):
    for r in re.findall(r"^#+ Row (TPL-[0-9A-Za-z]+)", (W / f).read_text(encoding="utf-8"), re.M):
        if r != "TPL-R3" and r not in tpl_rows:
            tpl_rows.append(r)
tpl_rows.append("NEW-TPL")
for r in tpl_rows:
    row_doc[r] = "QAM template set"

used = {r for (_, rows, _) in D.values() for r in rows}
missing = sorted(r for r in used if r not in row_doc)
assert not missing, missing
orphan = sorted(r for r in row_doc if r not in used and not r.startswith("TPL-R") and r != "NEW-TPL")
ids_for_row = {}
for lid, (_, rows, _) in D.items():
    for r in rows:
        ids_for_row.setdefault(r, []).append(by_local[lid]["id"])

# ---------------------------------------------------------------- propagation dispositions
NOTE = {
 "S01": "live rule retained by Director ruling K-13; relocation rejected", "S02": "default routing preserved (ruling K-04)",
 "S03": "existing procedure kept; the alternative is added beside it under ruling K-15", "S04": "governs the engagement; Row QAM-21 item 5 governs after cleanup",
 "S06": "ordinary sense (a working source app or demo), not the experiment the new playbook defines in its §1; no pointer needed",
 "S07": "the eight stop types are unchanged", "S08": "agrees with D-04 / D-05 / QDC-05", "S09": "agrees; extended in QAM_PLAYBOOK §10",
 "S10": "agrees; the effects envelope is defined in QAM_PLAYBOOK §8", "S11": "agrees with ruling K-03", "S12": "verdict vocabulary unchanged",
 "S13": "agrees with D-10", "S14": "existing duty restated by QDC-11", "S15": "branch flow unchanged (RUL-02)",
 "S16": "live regression rules unchanged; operationalized by the regression component (ruling SA-2)", "S17": "no section is renumbered; the citation still resolves",
 "S18": "", "S21": "names the sync process or an October ruling; not a statement of who mutates Git in the Hub", "S22": "label of set v0.3 or a general use of \"accepted\"; see map §K note on FFM_PLAYBOOK", "S24": "names the state, the Q2 release or the Director's commit; none says the Director releases each retest", "S25": "a heading or a pointer to the stop table; no plan-specific stop condition is invited", "S23": "application-module Git authority; unchanged and reaffirmed by Director ruling K-14 part A", "S19": "agrees; extended in QAM_PLAYBOOK §6 and §13", "S20": "no seat is renamed",
}
SPECIAL = {
 ("S05", "03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md", 190): ("CHANGE", "QAM-17 (operation B)", "sentence appended; the original sentence stays"),
 ("S05", "03_BUILD_METHODOLOGY/RRM_PLAYBOOK.md", 107): ("CHANGE", "RRM-03", "sentence appended; the original sentence stays"),
 ("S07", "03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md", 161): ("CONSISTENT", "QAM-15", "narrowed, not edited: a plan applies the eight stop types and adds none"),
 ("S09", "03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md", 165): ("CONSISTENT", "QAM-14", "anchor line; text added after it"),
 ("S02", "03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md", 188): ("CONSISTENT", "QAM-02, QAM-17", "not edited; option stated in §3"),
 ("S02", "03_BUILD_METHODOLOGY/RRM_PLAYBOOK.md", 105): ("CONSISTENT", "RRM-02", "extended, not replaced"),
 ("S04", "03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md", 208): ("CONSISTENT", "QAM-21", "not edited; modified in effect after cleanup — flagged for the Operator"),
 ("S03", "03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md", 224): ("CONSISTENT", "QAM-23", "not edited; the alternative procedure is added after it (K-15)"),
 ("S21", "03_BUILD_METHODOLOGY/DEPLOYMENT_PLAYBOOK.md", 38): ("CHANGE", "DEP-02", "row replaced under Director ruling K-14"),
 ("S23", "03_BUILD_METHODOLOGY/DEPLOYMENT_PLAYBOOK.md", 38): ("CHANGE", "DEP-02", "row replaced under Director ruling K-14"),
 ("S22", "03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md", 8): ("CHANGE", "QAM-00", "clause after the dash replaced: set v0.4 approved by the Director, not yet reviewed by the QA Lead"),
 ("S24", "03_BUILD_METHODOLOGY/_templates/QAM/QAM_ENTRY.md", 72): ("CHANGE", "TPL-14a", "owner and wording: QA Lead dispatch"),
 ("S24", "03_BUILD_METHODOLOGY/_templates/QAM/QAM_ENTRY.md", 73): ("CHANGE", "TPL-14b", "QA Lead dispatch reference"),
 ("S24", "03_BUILD_METHODOLOGY/_templates/QAM/README.md", 95): ("CHANGE", "TPL-14c", "QA Lead dispatches"),
 ("S24", "03_BUILD_METHODOLOGY/_templates/QAM/QAM_APPROVAL.md", 42): ("CHANGE", "TPL-14d", "column heading"),
 ("S24", "03_BUILD_METHODOLOGY/_templates/QAM/QAM_APPROVAL.md", 46): ("CHANGE", "TPL-14e", "QA Lead dispatch"),
 ("S24", "03_BUILD_METHODOLOGY/_templates/QAM/QAM_EXECUTION_REPORT.md", 15): ("CHANGE", "TPL-14f", "Q4 part only"),
 ("S24", "03_BUILD_METHODOLOGY/_templates/QAM/QAM_EXECUTION_REPORT.md", 17): ("CHANGE", "TPL-14g", "QA Lead Q4 dispatch"),
 ("S24", "03_BUILD_METHODOLOGY/_templates/QAM/FINDINGS.md", 42): ("CHANGE", "TPL-14h", "owner: QA Lead"),
 ("S24", "03_BUILD_METHODOLOGY/_templates/QAM/QAM_STATE.md", 51): ("CHANGE", "TPL-14i", "owner: QA Lead"),
 ("S25", "03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md", 161): ("CHANGE", "QAM-15b", "closing clause replaced"),
 ("S25", "03_BUILD_METHODOLOGY/_templates/QAM/QAM_TEST_PLAN.md", 47): ("CHANGE", "TPL-13", "line replaced with the approved text"),
 ("S22", "MANIFEST.md", 47): ("CHANGE", "map §G (MANIFEST row)", "Purpose cell loses the word \"accepted\"; row also takes the new version and date"),
 ("S01", "03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md", 198): ("CONSISTENT", "", "live rule retained by Director ruling K-13; Row QAM-18 withdrawn"),
}
tsv = (run / "PROPAGATION.tsv").read_text(encoding="utf-8").rstrip("\n").split("\n")
head, body = tsv[0].split("\t")[:7], [r.split("\t")[:7] for r in tsv[1:]]
out_rows, per_q = [], {}
for q, zone, path, line, heading, mech, text in body:
    key = (q, path, int(line))
    if zone == "AWARENESS":
        disp, drives = "OUT-OF-SCOPE", ("XB-2026-12-24-01" if path.startswith("10x Lab") else "map §I (awareness)")
        note = "10x Lab stays standalone (ruling K-11)" if path.startswith("10x Lab") else "skill file; read-only in this run (D21)"
    elif mech == "HISTORY":
        disp, drives, note = "HISTORY", "", "under a Version History / Changelog heading"
    elif key in SPECIAL:
        disp, drives, note = SPECIAL[key]
    else:
        disp, drives, note = "CONSISTENT", "", NOTE[q]
        if q == "S01" and "_templates/QAM" in path and re.search(r"ignored|\.env\.qa\.local", text):
            drives = ""
    out_rows.append([q, zone, path, line, heading, mech, disp, drives, note, text])
    per_q.setdefault(q, {}).setdefault(disp, 0)
    per_q[q][disp] += 1
with open(run / "PROPAGATION.tsv", "w", encoding="utf-8", newline="\n") as fh:
    fh.write("query\tzone\tpath\tline\theading\tmechanical\tdisposition\tdrives\tnote\ttext\n")
    for r in out_rows:
        fh.write("\t".join(r) + "\n")
queries = json.loads((run / "SEARCH_QUERIES.json").read_text(encoding="utf-8"))["queries"]
undisp = [r for r in out_rows if not r[6]]
assert not undisp

# ---------------------------------------------------------------- generated sections
units = [
 ("IN-2026-12-24-001", "7 — SUPPORTING", "CAMPAIGN_JOURNAL_APBM007A_QA_LAB_2026-12-24.md", "Campaign narrative, APBM-007A", "NO CANONICAL CHANGE — preserved in INTAKE_SNAPSHOT/"),
 ("IN-2026-12-24-002", "7 — SUPPORTING", "QA_CAMPAIGN_JOURNAL_APBM007B.md", "Campaign narrative, APBM-007B", "NO CANONICAL CHANGE — preserved in INTAKE_SNAPSHOT/"),
 ("IN-2026-12-24-003", "7 — SUPPORTING", "QA_CAMPAIGN_JOURNAL_ABM007_FINAL.md", "Campaign narrative, ABM007_FINAL and the customer-feedback work order", "NO CANONICAL CHANGE — preserved in INTAKE_SNAPSHOT/"),
 ("IN-2026-12-24-004", "7 — SUPPORTING", "QA_CAMPAIGN_JOURNAL_PROTOTYPES_P7.md", "Campaign narrative, twelve prototypes", "NO CANONICAL CHANGE — preserved in INTAKE_SNAPSHOT/"),
 ("IN-2026-12-24-005", "3 — NEW CANONICAL DOCUMENT", "PROTOTYPING_PLAYBOOK.md (Candidate A)", "Prototyping method, QA Lead seat", "CHANGE — merged into the new document (rulings K-01, K-02)"),
 ("IN-2026-12-24-006", "3 — NEW CANONICAL DOCUMENT", "PROTOTYPING_PLAYBOOK (1).md (Candidate B)", "Prototyping method, Architect seat", "CHANGE — merged into the new document (rulings K-01, K-02)"),
]
A = ["| ID | Class (taxonomy #) | Source | Gist | Disposition | Rows that implement it | Note | Gate state |", "|---|---|---|---|---|---|---|---|"]
for i, cls, src, gist, disp in units:
    A.append(f"| {i} | {cls} | `{src}` | {gist} | {disp} | {'§D (new document)' if 'CHANGE' in disp else '—'} | | Gate 1 approved |")
tally = {}
for e in entries:
    disp, rows, note = D[e["local_id"]]
    tally[disp] = tally.get(disp, 0) + 1
    rr = ", ".join("§D" if r == NEW else r for r in rows) or "—"
    A.append(f"| {e['id']} | 2 — DOCTRINE JOURNAL / LESSON | `{e['file']}` L{e['line']} ({e['local_id']}) | {e['title']} | {disp} | {rr} | {note} | Gate 1 approved; row-level approval at Gate 2 |")

C = ["| # | Canonical doc (path) | ← count | Version: live → new | Rows (exact placement and wording in the named file) | Contributing IDs (count) | Archive expected | Structural? | Wording file |", "|---|---|---|---|---|---|---|---|---|"]
n = 0
archives = []
for name, path, prefix, wfile, fixed in DOCS:
    n += 1
    lv = live_version(path)
    rows = doc_rows[name]
    ids = sorted({i for r in rows for i in ids_for_row.get(r, [])})
    if lv is None:
        C.append(f"| {n} | `{path}` | 0 (new) | — → 1.0 | new document, full text in `PROPOSED_CONTENT/` | {len(ids) + 2} | NO (new) | NEW | `{wfile}` |")
    else:
        archives.append(f"`_ARCHIVE/{name}_v{lv.replace('.', '_')}.md`")
        C.append(f"| {n} | `{path}` | {back_count(name)} | {lv} → {bump(lv)} | {', '.join(rows)} | {len(ids)} | YES — `_ARCHIVE/{name}_v{lv.replace('.', '_')}.md` | NO | `{wfile}` |")

PS = ["| Search | Why | Live hits | CHANGE | CONSISTENT | HISTORY | Awareness hits (OUT-OF-SCOPE) |", "|---|---|---|---|---|---|---|"]
for qd in queries:
    c = per_q.get(qd["id"], {})
    live = c.get("CHANGE", 0) + c.get("CONSISTENT", 0) + c.get("HISTORY", 0)
    PS.append(f"| {qd['id']} | {qd['why']} | {live} | {c.get('CHANGE', 0)} | {c.get('CONSISTENT', 0)} | {c.get('HISTORY', 0)} | {c.get('OUT-OF-SCOPE', 0)} |")
change_hits = [r for r in out_rows if r[6] == "CHANGE"]
CH = ["| Search | Path:line | Hit (quoted) | Drives | Note |", "|---|---|---|---|---|"] + [f"| {r[0]} | `{r[2]}:{r[3]}` | \"{r[9][:150]}\" | {r[7]} | {r[8]} |" for r in change_hits]

existing_docs = [d for d in DOCS if live_version(d[1])]
gen = {
 "{{A_TABLE}}": "\n".join(A),
 "{{A_TALLY}}": " · ".join(f"{k}: {v}" for k, v in sorted(tally.items())) + f" · journal entries total: {len(entries)} · cargo-unit rows: {len(units)}",
 "{{C_TABLE}}": "\n".join(C), "{{PS_TABLE}}": "\n".join(PS), "{{CH_TABLE}}": "\n".join(CH),
 "{{N_DOCS_EDITED}}": str(len(existing_docs)), "{{N_NEW}}": "1", "{{N_ARCHIVES}}": str(len(archives)),
 "{{ARCHIVE_LIST}}": ", ".join(archives), "{{N_ROWS_TIER}}": str(sum(len(doc_rows[d[0]]) for d in existing_docs)),
 "{{N_TPL_ROWS}}": str(len(tpl_rows)), "{{TPL_ROWS}}": ", ".join(tpl_rows),
 "{{N_HITS}}": str(len(out_rows)), "{{N_HITS_LIVE}}": str(sum(1 for r in out_rows if r[1] == "LIVE")),
 "{{N_HITS_CHANGE}}": str(len(change_hits)), "{{N_QUERIES}}": str(len(queries)),
 "{{N_IDS_SCOPE}}": str(sum(1 for e in entries if "CHANGE" in D[e["local_id"]][0]) + 2),
 "{{ORDER}}": " → ".join(d[0] for d in DOCS),
 "{{ORPHAN_ROWS}}": ", ".join(orphan) or "none",
}
text = static.read_text(encoding="utf-8")
for k, v in gen.items():
    assert k in text, k
    text = text.replace(k, v)
left = re.findall(r"\{\{[A-Z_]+\}\}", text)
assert not left, left
(run / "UPDATE_MAP.md").write_text(text, encoding="utf-8", newline="\n")
print("map written:", len(text.split("\n")), "lines")
print("tally:", gen["{{A_TALLY}}"])
print("docs edited", gen["{{N_DOCS_EDITED}}"], "| rows in tier docs", gen["{{N_ROWS_TIER}}"], "| template rows", gen["{{N_TPL_ROWS}}"], "| IDs in scope", gen["{{N_IDS_SCOPE}}"])
print("hits", gen["{{N_HITS}}"], "live", gen["{{N_HITS_LIVE}}"], "CHANGE", gen["{{N_HITS_CHANGE}}"])
print("rows with no entry mapped:", gen["{{ORPHAN_ROWS}}"])
for name in doc_rows:
    print(f"  {name}: {doc_rows[name]}")
