"""Build the Gate 2 review package. Usage: python -I -X utf8 build_package.py <run_dir> <out_zip>"""
import hashlib, sys, zipfile
from pathlib import Path
run, out = Path(sys.argv[1]), Path(sys.argv[2])
ROOT = "FACTORY_DOC_SYNC_GATE2_JARVIS_REVIEW_20261224"
EXCLUDE_DIRS = {"INTAKE_SNAPSHOT"}; EXCLUDE_FILES = {"INTAKE_ENTRIES.json", "GATE2_PACKAGE_INVENTORY.md"}
ORDER = ["JARVIS_GATE2_SENSITIVE_ROWS_REVIEW.md", "UPDATE_MAP.md", "GATE2_REVISION_CHANGE_SUMMARY.md", "GATE2_POLICY_RULINGS_2026-12-24.md",
         "GATE2_SUPPORTING_DOCTRINE_EXCERPTS.md", "GATE2_VALIDATION_AND_BASELINE_RESULTS.md", "REFERENCE_INDEX.md", "OPERATOR_RECIPE_NOTES.md"]
WHAT = {
 "JARVIS_GATE2_SENSITIVE_ROWS_REVIEW.md": "START HERE. The Architect's review document: eight sensitive rows, seven additional rows, the regression doctrine, the three regression templates, a reply form.",
 "UPDATE_MAP.md": "The revised UPDATE MAP (revision 2).",
 "GATE2_REVISION_CHANGE_SUMMARY.md": "Summary of changes from the previous map.",
 "GATE2_POLICY_RULINGS_2026-12-24.md": "The Director's Gate 2 policy rulings, word for word, and the updated decision register.",
 "GATE2_SUPPORTING_DOCTRINE_EXCERPTS.md": "Live wording at the baseline that the proposed rows attach to.",
 "GATE2_VALIDATION_AND_BASELINE_RESULTS.md": "Validation and baseline results.",
 "REFERENCE_INDEX.md": "Updated permanent index of the external reference packages (the packages themselves are not included).",
 "OPERATOR_RECIPE_NOTES.md": "Updated operator recipe notes.",
 "GATE1_APPROVAL_AND_RULINGS_2026-12-24.md": "Gate 1 approval and rulings K-01 to K-12.",
 "PHASE1_LEDGER.md": "Gate 1 intake ledger.", "PHASE_1_SCOPE_AND_DECISIONS.md": "Gate 1 scope record.",
 "MAP_ALLOCATION_AND_DRAFTING_RULES.md": "Where each entry was sent, and the drafting rules.",
 "PROPAGATION.tsv": "Every propagation search hit with its disposition.", "SEARCH_QUERIES.json": "The 23 searches.",
}
def group(rel):
    top = rel.split("/")[0]
    return {"UPDATE_MAP_WORDING": "Exact wording for every row (includes the QAM template revisions and the regression rows)",
            "PROPOSED_CONTENT": "Complete new files: the Prototyping Playbook and the three regression templates",
            "TOOLS": "Scripts that generated and checked the map (for audit; nothing needs to be run)"}.get(top)
files = []
for p in sorted(run.rglob("*")):
    if not p.is_file(): continue
    rel = p.relative_to(run).as_posix()
    if rel.split("/")[0] in EXCLUDE_DIRS or rel in EXCLUDE_FILES or "__pycache__" in rel: continue
    files.append(rel)
files.sort(key=lambda r: (ORDER.index(r) if r in ORDER else len(ORDER), r))
rows = []
for rel in files:
    b = (run / rel).read_bytes()
    rows.append((rel, len(b), hashlib.sha256(b).hexdigest()))
inv = ["# Package inventory — FACTORY_DOC_SYNC_GATE2_JARVIS_REVIEW_20261224", "",
       "> Factory Doctrine Synchronization, run `SYNC_2026-12-24_cyber-pharma-field-learnings`. Built by Claudy, Sync Engineer seat, on 2026-12-24.",
       "> **Purpose:** the Chief Architect's review of the sensitive rows, and the Director's final Gate 2 decision on the revised UPDATE MAP.",
       "> **Standing:** review material. Nothing in this package is adopted. No canonical document has been changed, committed or published.", "",
       "## How to use it", "",
       "1. Open `JARVIS_GATE2_SENSITIVE_ROWS_REVIEW.md`. It is self-contained.",
       "2. For the whole picture, open `UPDATE_MAP.md`, then `GATE2_REVISION_CHANGE_SUMMARY.md`.",
       "3. Exact wording for any row is in `UPDATE_MAP_WORDING/`. Complete new files are in `PROPOSED_CONTENT/`.", "",
       "## What is deliberately not in this package", "",
       "- The external reference ZIP packages and anything extracted from them (they stay outside Git and outside this package).",
       "- The raw intake snapshot (`INTAKE_SNAPSHOT/`, ten files) and its parsed copy (`INTAKE_ENTRIES.json`). They are project journals; the wording files quote the parts that matter.",
       "- Credentials of any kind. The package was scanned for e-mail addresses and for secret-like strings; none was found.",
       "- Anything unrelated to this run.", "",
       f"## Files ({len(rows) + 1} including this inventory)", ""]
last = object()
for rel, size, sha in rows:
    g = group(rel)
    if g != last:
        if g: inv += ["", f"### `{rel.split('/')[0]}/` — {g}", ""]
        elif last is object or last is not None and g is None: inv += ["", "### Run records", ""] if last is not object else []
        inv += ["| File | What it is | Bytes | SHA-256 |", "|---|---|---|---|"]
        last = g
    inv.append(f"| `{rel}` | {WHAT.get(rel, '')} | {size} | `{sha}` |")
inv += ["", "## How to check a file", "", "On Windows, in PowerShell, from the extracted folder:", "",
        "```bash", "Get-FileHash -Algorithm SHA256 .\\JARVIS_GATE2_SENSITIVE_ROWS_REVIEW.md", "```", "",
        "The value must equal the one in the table above. The SHA-256 of the ZIP itself is given in the Engineer's report, because a file cannot contain its own checksum.", ""]
inv_text = "\n".join(inv)
(run / "GATE2_PACKAGE_INVENTORY.md").write_text(inv_text, encoding="utf-8", newline="\n")
if out.exists(): raise SystemExit(f"refusing to overwrite {out}")
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    z.writestr(f"{ROOT}/PACKAGE_INVENTORY.md", inv_text.encode("utf-8"))
    for rel, _, _ in rows: z.write(run / rel, f"{ROOT}/{rel}")
with zipfile.ZipFile(out) as z:
    bad = z.testzip(); names = z.namelist()
print("zip:", out, "| entries:", len(names), "| integrity:", "PASS" if bad is None else bad, "| bytes:", out.stat().st_size)
print("sha256:", hashlib.sha256(out.read_bytes()).hexdigest())
print("top-level:", sorted({n.split('/')[1] for n in names}))
