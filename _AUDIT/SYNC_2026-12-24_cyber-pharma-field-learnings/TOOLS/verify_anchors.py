"""Verify every quoted anchor and heading in the wording files against BASE. Usage: python -I verify_anchors.py <repo> <run_dir> <base_sha>"""
import re, subprocess, sys
from pathlib import Path
repo, run, base = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
W = run / "UPDATE_MAP_WORDING"
cache = {}
def base_lines(path):
    if path not in cache:
        r = subprocess.run(["git", "-C", str(repo), "show", f"{base}:{path}"], capture_output=True)
        cache[path] = r.stdout.decode("utf-8").replace("\r\n", "\n").split("\n") if r.returncode == 0 else None
    return cache[path]
tracked = subprocess.run(["git", "-C", str(repo), "ls-tree", "-r", "--name-only", base], capture_output=True, text=True).stdout.split("\n")
def resolve(name, prefer_tpl=False):
    if name in tracked: return name
    c = [t for t in tracked if t.endswith("/" + name) and not t.startswith(("_ARCHIVE", "_AUDIT", "_SKILLS", "10x"))]
    if len(c) > 1:
        c = [t for t in c if ("_templates/QAM/" in t) == prefer_tpl] or c
    return c[0] if len(c) == 1 else None
ok = bad = 0; out = []
for f in sorted(W.glob("*.md")):
    if f.name.startswith(("ALT_", "D_PROTOTYPING_PLAYBOOK_SOURCES")): continue
    tpl = f.name == "C_QAM_TEMPLATES.md"
    cur = None if tpl else resolve(f.name[2:]); row = "-"
    for ln in f.read_text(encoding="utf-8").split("\n"):
        m = re.match(r"^#+ Row ([A-Za-z0-9-]+)", ln)
        if m:
            row = m.group(1)
            if tpl:
                for q in re.findall(r"`([^`]+\.md)`", ln):
                    r = resolve(q, True)
                    if r: cur = r; break
        if "Placement" in ln:
            for p in re.findall(r"`([^`]+\.md)`", ln):
                r = resolve(p)
                if r: cur = r; break
        # heading checks: `## heading` (heading L59)  or  heading "..." (heading at line 189)
        for h, n in re.findall(r"`(#+ [^`]+)` \(heading L(\d+)\)", ln) + re.findall(r'"(#+ [^"]+)" \((?:heading at )?line (\d+)\)', ln):
            L = base_lines(cur) if cur else None
            good = bool(L) and int(n) <= len(L) and L[int(n) - 1].strip() == h.strip()
            ok += good; bad += (not good)
            if not good: out.append(f"HEADING MISMATCH {f.name} {row} {cur}:{n} want={h[:70]!r} got={(L[int(n)-1][:70] if L and int(n)<=len(L) else None)!r}")
        m = re.search(r"Anchor \(exact[^)]*?L(\d+)\):\*\* \"(.*)\"\s*$", ln) or re.search(r"Anchor \(exact[^)]*?line (\d+)\): \"(.*)\"\s*$", ln)
        if m and cur:
            n, text = int(m.group(1)), m.group(2)
            L = base_lines(cur)
            parts = [p.strip() for p in re.split(r"\s\.\.\.\s|\s…\s", text) if p.strip()]
            good = bool(L) and n <= len(L) and all(p in L[n - 1] for p in parts)
            ok += good; bad += (not good)
            if not good: out.append(f"ANCHOR MISMATCH {f.name} {row} {cur}:{n} want={text[:90]!r}")
# explicit old-line checks for whole-line replacements
checks = [("03_BUILD_METHODOLOGY/DEPLOYMENT_PLAYBOOK.md", 38, "| Doctrine Hub synchronization (`app-factory-docs-v1`) | Run branch, commits and the one authorized push inside the Hub only | Director-only Git mutations for this sync (RUL-15); read-only Git inspection is allowed. Historical Hub exceptions do not override this assignment | RULED (Operator ruling 2026-08-05, reconfirmed 2026-09-14; cited, not restated) |"),
          ("MANIFEST.md", 47, "Mandatory module QAM and accepted _templates/QAM set"),
          ("03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md", 8, "Template set:"),
          ("03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md", 198, ".env.qa.local"),
          ("03_BUILD_METHODOLOGY/RRM_PLAYBOOK.md", 113, "durable records committed (Director)"),
          ("03_BUILD_METHODOLOGY/DEPLOYMENT_PLAYBOOK.md", 63, "documentation-only successors"),
          ("03_BUILD_METHODOLOGY/_templates/QAM/QAM_ENTRY.md", 73, "RELEASED FOR Q4")]
for p, n, t in checks:
    L = base_lines(p); good = bool(L) and t in L[n - 1]
    ok += good; bad += (not good)
    if not good: out.append(f"LINE CHECK MISMATCH {p}:{n} want={t[:80]!r} got={L[n-1][:120]!r}")
print(f"anchor and heading checks: {ok} matched, {bad} mismatched")
print("\n".join(out))
