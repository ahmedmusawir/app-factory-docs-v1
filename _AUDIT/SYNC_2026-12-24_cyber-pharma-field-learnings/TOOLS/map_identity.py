"""Compute or check the identity of the final map set. Usage: python -I -X utf8 map_identity.py <run_dir> [--write]"""
import hashlib, sys
from pathlib import Path
run = Path(sys.argv[1])
fs = [run / n for n in ("UPDATE_MAP.md", "INTAKE_ENTRIES.json", "PROPAGATION.tsv", "SEARCH_QUERIES.json")]
for d in ("UPDATE_MAP_WORDING", "PROPOSED_CONTENT"): fs += [p for p in (run / d).rglob("*") if p.is_file()]
rows = sorted((p.relative_to(run).as_posix(), hashlib.sha256(p.read_bytes()).hexdigest()) for p in fs)
setsha = hashlib.sha256("".join(f"{h}  {n}\n" for n, h in rows).encode()).hexdigest()
mapsha = dict(rows)["UPDATE_MAP.md"]
print("files", len(rows)); print("SET", setsha); print("MAP", mapsha)
if "--write" in sys.argv:
    o = ["# Final UPDATE MAP — identity", "", "> Run `SYNC_2026-12-24_cyber-pharma-field-learnings`. Revision 3, final candidate, 2026-12-24. **Not frozen: awaiting the Director's approval of this exact revision.**", "",
         f"- **Set SHA-256:** `{setsha}`", f"- **`UPDATE_MAP.md` SHA-256:** `{mapsha}`", f"- **Files in the set:** {len(rows)}", "- **Baseline commit:** `bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a`", "",
         "The set SHA-256 is computed over the list below: one line per file, `<sha256>`, two spaces, `<path>`, sorted by path, each line ending in a line feed. Check with `TOOLS/map_identity.py <run folder>`.", "",
         "**What changes at the freeze.** On approval the Engineer edits only `UPDATE_MAP.md`: the Status line in §0 and the Gate 2 line in §O. The frozen identity is then written in the section below. Every other hash must stay as listed.", "", "| File | SHA-256 |", "|---|---|"]
    o += [f"| `{n}` | `{h}` |" for n, h in rows] + ["", "## Frozen identity", "", "NOT RECORDED — awaiting approval.", ""]
    (run / "GATE2_FINAL_MAP_IDENTITY.md").write_text("\n".join(o), encoding="utf-8", newline="\n")
