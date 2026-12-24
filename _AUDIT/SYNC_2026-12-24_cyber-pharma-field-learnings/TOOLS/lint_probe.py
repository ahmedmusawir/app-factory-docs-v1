"""Append every proposed block to a throwaway copy of the baseline so the four lints can be run on the proposed text. Usage: python -I lint_probe.py <run_dir> <copy_dir>"""
import re, shutil, sys
from pathlib import Path
run, copy = Path(sys.argv[1]), Path(sys.argv[2])
W = run / "UPDATE_MAP_WORDING"
files = [p.relative_to(copy).as_posix() for p in copy.rglob("*.md")]
def resolve(name, prefer_tpl=False):
    if name in files: return name
    c = [t for t in files if t.endswith("/" + name)]
    if len(c) > 1: c = [t for t in c if ("_templates/QAM/" in t) == prefer_tpl] or c
    return c[0] if len(c) == 1 else None
n = 0; per = {}
for f in sorted(W.glob("C_*.md")) + [W / "Q_SCOPE_AMENDMENT_01.md"]:
    tpl = f.name == "C_QAM_TEMPLATES.md"
    cur = None if (tpl or f.name.startswith("Q_")) else resolve(f.name[2:])
    if f.name.startswith("Q_"): cur = resolve("QAM_PLAYBOOK.md")
    lines = f.read_text(encoding="utf-8").split("\n"); i = 0; skip = False
    while i < len(lines):
        ln = lines[i]
        m = re.match(r"^#+ Row ([A-Za-z0-9-]+)", ln)
        if m:
            skip = m.group(1) in ("QAM-18", "TPL-R3") or "SA-2" in ln
            if tpl:
                for q in re.findall(r"`([^`]+\.md)`", ln):
                    r = resolve(q, True)
                    if r: cur = r; break
        if "Placement" in ln:
            for q in re.findall(r"`([^`]+\.md)`", ln):
                r = resolve(q, "_templates" in q or tpl)
                if r: cur = r; break
        if ln.strip() == "<<<BEGIN":
            j = i + 1
            while lines[j].strip() != "END>>>": j += 1
            if cur and not skip:
                p = copy / cur
                p.write_text(p.read_text(encoding="utf-8") + "\n" + "\n".join(lines[i + 1:j]).replace("<EXECUTION-DATE>", "2026-12-24") + "\n", encoding="utf-8", newline="\n")
                n += 1; per[cur] = per.get(cur, 0) + 1
            i = j
        i += 1
pc = run / "PROPOSED_CONTENT"
for p in pc.rglob("*.md"):
    d = copy / p.relative_to(pc); d.parent.mkdir(parents=True, exist_ok=True)
    d.write_text(p.read_text(encoding="utf-8").replace("<EXECUTION-DATE>", "2026-12-24"), encoding="utf-8", newline="\n"); n += 1
print("blocks and new files applied:", n)
for k in sorted(per): print(f"  {per[k]:3d}  {k}")
