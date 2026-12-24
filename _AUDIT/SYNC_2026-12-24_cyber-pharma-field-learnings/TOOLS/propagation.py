"""Run the propagation searches (D19) over the live scope and write PROPAGATION.tsv + SEARCH_QUERIES.json.

Read-only on the repository. Each hit gets a mechanical context (file, line, enclosing heading,
whether it sits under a Version History / Changelog heading). Dispositions are assigned afterwards
by rules recorded in the queries file plus per-hit overrides; nothing here edits a canonical file.
Usage: python -I propagation.py <repo_root> <run_folder>
"""
import json
import re
import sys
from pathlib import Path

repo = Path(sys.argv[1])
run = Path(sys.argv[2])

LIVE = ["01_CONSTITUTION", "02_PIPELINE_AGENTS", "03_BUILD_METHODOLOGY", "04_REFERENCE_MANUALS", "05_DESIGN_SYSTEM"]
ROOT = ["MANIFEST.md", "CHANGELOG.md"]
AWARE = ["_SKILLS", "_OTHERS", "10x Lab"]

QUERIES = [
    # id, why (which rows / IDs), regex (case-insensitive)
    ("S01", "Credential file location — Row QAM-18 replaces the in-repository rule (D-16, K-13)",
     r"\.env\.qa\.local|ignored AND untracked|ignored QA credential|QA credential file|credential file"),
    ("S02", "Repair routing — ruling K-04 preserves the default chain; find every statement of who issues the repair instruction (QDB-04, QDC-19)",
     r"bounded repair instruction|repair instruction|Architect ruling/bounded|issue a bounded repair|rule scope; Engineer repairs"),
    ("S03", "Records-commit order — Row QAM-23 / decision K-15 (QDC-13)",
     r"durable records committed|records committed|documentation-only successor"),
    ("S04", "Review-package location after cleanup — Row QAM-21 item 5 (D-16)",
     r"remains canonical|QAM/HANDOFFS/<MODULE>|review ZIP|Never nest previous ZIPs"),
    ("S05", "Pilot statements overtaken by field runs — Rows QAM-17B, RRM-03",
     r"no product repair round|did not exercise a product repair|not a capability proved"),
    ("S06", "Prototype vocabulary — new PROTOTYPING_PLAYBOOK; every existing mention is dispositioned (PDC-01, K-02)",
     r"prototyp|proof[- ]of[- ]concept|PROTO-"),
    ("S07", "Stop rules — Rows QAM-15, QAM-16 narrow who may add stops (D-01, D-02, QDB-01, QDC-02)",
     r"STOP-[A-Z]+|stop conditions? require|plan's stop conditions|whole-run stop"),
    ("S08", "Runtime mode and build proof — Rows QAM-13, QAM-05 (D-04, QDC-05, QDC-06)",
     r"production build|dev(?:elopment)? mode|QA-controlled build|strict(?:est)? builder"),
    ("S09", "Director human checks — Row QAM-14 and supplemental DC-001 (D-11, QDB-08, QDC-18)",
     r"human check|walkthrough|walk-through|One-Walk|Director session|grouped session"),
    ("S10", "Effects limits — Row QAM-09 (D-08, D-19, QDB-05)",
     r"effects? (?:envelope|budget|ledger|capsule)|permitted effects|cumulative ceiling|one-time effect"),
    ("S11", "QA runtime ownership and target — Row QAM-07 (QDB-06, K-03)",
     r"QA runtime|scratch database|Main-dev, scratch|own ports|event listener|webhook listener"),
    ("S12", "Certificate contents and post-certification change — Rows QAM-22, QAM-23, RRM-05 (QDB-19, D-17)",
     r"post-certification|after certification|known risks?\b.*accept|product change found at cleanup|certificate covers"),
    ("S13", "Evidence layers — Row QA-02 (D-10)",
     r"evidence layer|names its layer|stand-in|boundary claimed"),
    ("S14", "Deployment preparation and record — Row DEP-01 (QDC-09, QDC-10, QDC-11)",
     r"deployment bundle|deploy(?:ment)? record|build-information|setting-gated|named recorder|deployment identity"),
    ("S15", "Route to main and branch flow — Rows QAM-06, RRM-01 (QDC-12, D-06)",
     r"route to `?main|fast-forward|qa/<module|one active writer|tree fingerprint"),
    ("S16", "Regression strategy — supplemental DC-002 (proposed DEFERRED); what the Hub says today",
     r"regression pack|core regression|persistent regression|regression suite compounds|required regression"),
    ("S17", "Section citations into sections this run extends — proves no pointer breaks (no renumbering)",
     r"QAM_PLAYBOOK\.md`? §+ ?\d+|RRM_PLAYBOOK\.md`? §+ ?\d+|DEPLOYMENT_PLAYBOOK\.md`? §+ ?\d+|QA_PLAYBOOK\.md`? §+ ?\d+"),
    ("S18", "New canonical name and names that must not appear — AC-N style check",
     r"PROTOTYPING_PLAYBOOK|APBM_PLAYBOOK|ABM_PLAYBOOK|10x Lab|PROMPT ENGINEERING MANUAL"),
    ("S19", "Instruction delivery and decision files — Rows QAM-04, QAM-20 (QDC-04, PDC-10, QDB-14, K-05)",
     r"kickoff prompt|PASTE TO|transcrib|decision file|REVIEW_START_HERE"),
    ("S20", "Seat words used in new text — confirms no rename (drafting rule 4)",
     r"\bOperator / Final Approver\b|\bCoordinator\b"),    ("S21", "Hub synchronization Git authority — Row DEP-02 replaces the October assignment (Director ruling K-14)",
     r"Director-only Git mutations|Doctrine Hub synchronization|Hub's own synchronization|RUL-15|one authorized push|DocSet Sync process"),
    ("S22", "Template-set acceptance wording — set v0.4 is Director-approved, not QA-Lead-reviewed (Director ruling K-18)",
     r"accepted[^|]{0,40}template|accepted _templates|QA LEAD ACCEPTED|Template set:"),
    ("S23", "Git mutation authority in application modules — unchanged; Director ruling K-14 part A and K-17 (rehearsal)",
     r"every Git mutation|Git mutations Director-only|Director-only Git|Git-zero|git-zero|read-only Git inspection"),    ("S24", "Who releases a retest — Q4 dispatch is the QA Lead's (Gate 2 conditional approval, open reading 1)",
     r"RELEASED FOR Q4|NOT RELEASED|release for Q4|Q4 release|Director's release|Director releases|Director release"),
    ("S25", "Plan-specific stop conditions — only the eight stop types stop a run (Gate 2 conditional approval, sensitive row 4)",
     r"stop conditions|[Mm]odule-specific triggers|trigger here says otherwise"),
]


def files(scope):
    out = []
    for d in scope:
        p = repo / d
        if p.is_dir():
            out += sorted(x for x in p.rglob("*") if x.is_file() and x.suffix.lower() in (".md", ".json", ".txt", ".svg"))
        elif p.is_file():
            out.append(p)
    return out


def scan(paths, zone):
    rows = []
    for f in paths:
        try:
            text = f.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        heading = ""
        in_hist = False
        for n, line in enumerate(text.replace("\r\n", "\n").split("\n"), start=1):
            m = re.match(r"^(#{1,6})\s+(.*)$", line)
            if m:
                heading = m.group(2).strip()
                in_hist = bool(re.search(r"version\s+history|changelog|versioning", heading, re.I))
            for qid, _why, rx in QUERIES:
                if re.search(rx, line, re.I):
                    rel = f.relative_to(repo).as_posix()
                    hist = in_hist or rel == "CHANGELOG.md"
                    rows.append((qid, zone, rel, n, heading[:70], "HISTORY" if hist else "", line.strip()[:240].replace("\t", " ")))
    return rows


rows = scan(files(LIVE) + [repo / r for r in ROOT], "LIVE") + scan(files(AWARE), "AWARENESS")
rows.sort(key=lambda r: (r[0], r[1] != "LIVE", r[2], r[3]))
with open(run / "PROPAGATION.tsv", "w", encoding="utf-8", newline="\n") as fh:
    fh.write("query\tzone\tpath\tline\theading\tmechanical\ttext\n")
    for r in rows:
        fh.write("\t".join(str(x) for x in r) + "\n")
(run / "SEARCH_QUERIES.json").write_text(json.dumps({
    "_about": "Propagation searches (D19) for SYNC_2026-12-24_cyber-pharma-field-learnings. Case-insensitive regular expressions, "
              "one line at a time, over every .md/.json/.txt/.svg file in scope. Re-run with propagation.py logic at the candidate.",
    "base_sha": "bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a",
    "live_scope": LIVE + ROOT, "awareness_scope": AWARE,
    "queries": [{"id": q, "why": w, "regex": r} for q, w, r in QUERIES]}, indent=1) + "\n", encoding="utf-8", newline="\n")

print(f"{'query':5} {'live':>5} {'hist':>5} {'aware':>6}  files(live)")
for qid, why, _ in QUERIES:
    live = [r for r in rows if r[0] == qid and r[1] == "LIVE"]
    hist = [r for r in live if r[5] == "HISTORY"]
    aw = [r for r in rows if r[0] == qid and r[1] == "AWARENESS"]
    print(f"{qid:5} {len(live):5} {len(hist):5} {len(aw):6}  {len(set(r[2] for r in live))}  {why[:70]}")
print("total rows", len(rows))
