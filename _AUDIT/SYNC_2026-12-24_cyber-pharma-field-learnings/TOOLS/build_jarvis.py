"""Build JARVIS_GATE2_SENSITIVE_ROWS_REVIEW.md from JARVIS_SRC.md; every quotation is pulled by script. Usage: python -I -X utf8 build_jarvis.py <repo> <run_dir> <base_sha> <tools_dir>"""
import re, subprocess, sys
from pathlib import Path
repo, run, base, tools = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], Path(sys.argv[4])
W = run / "UPDATE_MAP_WORDING"
F = "~~~~"
LIT = {
 "QAM17_OLD": "**Standing authority during a retest.** At release of a retest the QA Lead may grant, with the Director's approval: (a) QA-instrument and file-hygiene problems on QA-only test material are fixed, recorded and reported at the end; (b) any sandbox effects limit may be raised once by up to half its value, recorded with before, after and why. Hard lines that still stop the run: any real-money effect; any write outside the approved QA target and the provider sandbox; any change to product code, the candidate or the contract; a secret that is not QA-only test material leaving the machine; evidence that cannot be saved with integrity; no sign-in at all.",
 "QAM23P1_OLD": "A certificate covers its exact candidate only. A product change after certification goes one of two ways: (A) merge the certified bytes, and the change follows as a separate follow-up with a short independent check; or (B) the change merges with the module under a written Director acceptance that names the changes and commits, and states that they are not QA-certified. The closeout records which route was used. The QA Lead recommends; the Director decides.",
 "QAM23P2_OLD": "Where the certified candidate is deployed before closeout, the deployed build must be provably the certified product. There are two recorded ways. Either the durable records are committed first and the documentation-only successor is proved from the complete diff (`DEPLOYMENT_PLAYBOOK.md` §5); or exactly the certified commits are deployed and the durable records are committed once, after deployed verification, behind a path guard that refuses any path outside the records folders, with a diff proving that no product file differs from the certified commit. The certificate's conditions say which way is used.",
 "ENG01_OLD": "The kit changes no Git authority: the Engineer prepares and rehearses it, and Git mutations in the project's repositories remain with the Director (`DEPLOYMENT_PLAYBOOK.md` §3).",
 "ENG01_NEW": "The kit changes no Git authority. The Engineer may rehearse and verify the proposed Git commands in disposable, isolated clones; such rehearsals must not mutate the real application repository or its remotes. Git mutations in the real application repository remain Director-only (`DEPLOYMENT_PLAYBOOK.md` §3).",
}
cache = {}
def base_lines(path):
    if path not in cache:
        r = subprocess.run(["git", "-C", str(repo), "show", f"{base}:{path}"], capture_output=True, check=True)
        cache[path] = r.stdout.decode("utf-8").replace("\r\n", "\n").split("\n")
    return cache[path]
def fence(text): return f"{F}\n{text}\n{F}"
def blocks(fname, row):
    lines = (W / fname).read_text(encoding="utf-8").split("\n"); out = []; inrow = False; i = 0
    while i < len(lines):
        m = re.match(r"^#+ Row ([A-Za-z0-9-]+)", lines[i])
        if m: inrow = m.group(1) == row
        if inrow and lines[i].strip() == "<<<BEGIN":
            j = i + 1
            while lines[j].strip() != "END>>>": j += 1
            out.append("\n".join(lines[i + 1:j])); i = j
        i += 1
    return out
def section(text, start):
    lines = text.split("\n")
    i = next(k for k, l in enumerate(lines) if l.startswith(start))
    level = len(lines[i]) - len(lines[i].lstrip("#"))
    j = i + 1
    while j < len(lines) and not re.match(r"^#{1,%d} " % level, lines[j]): j += 1
    return "\n".join(lines[i:j]).rstrip()
def inline(path):
    out = []; inb = False
    for l in (run / path).read_text(encoding="utf-8").split("\n"):
        if l.strip() == "<<<BEGIN": inb = True; out.append(F); continue
        if l.strip() == "END>>>": inb = False; out.append(F); continue
        if not inb and l.startswith("#"): l = "##" + l      # demote headings two levels; exact text inside fences is untouched
        out.append(l)
    return "\n".join(out).rstrip()
def expand(m):
    a = m.group(1).split(" ")
    k = a[0]
    if k == "BASE":
        p, n = a[1], int(a[2]); line = base_lines(p)[n - 1]; assert line.strip(), (p, n)
        return fence(line)
    if k == "BASERANGE":
        p, n1, n2 = a[1], int(a[2]), int(a[3]); return fence("\n".join(base_lines(p)[n1 - 1:n2]))
    if k == "LIT": return fence(LIT[a[1]])
    if k == "BLOCK":
        b = blocks(a[1], a[2]); return fence(b[int(a[3]) - 1])
    if k == "PARA":
        b = blocks(a[1], a[2])[int(a[3]) - 1]; paras = [x for x in b.split("\n\n") if x.strip()]; return fence(paras[int(a[4]) - 1])
    if k == "FILE": return fence((run / a[1]).read_text(encoding="utf-8").rstrip())
    if k == "INLINE": return inline(a[1])
    if k == "PBSECTION":
        return fence(section((run / "PROPOSED_CONTENT/03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md").read_text(encoding="utf-8"), " ".join(a[1:])))
    if k == "KSECTION":
        s = section((tools / "K_SECTION.md").read_text(encoding="utf-8"), " ".join(a[1:]))
        return "\n".join(s.split("\n")[1:]).strip()
    raise SystemExit("unknown directive " + k)
src = (tools / "JARVIS_SRC.md").read_text(encoding="utf-8")
n = len(re.findall(r"\{\{([^}]+)\}\}", src))
out = re.sub(r"\{\{([^}]+)\}\}", expand, src)
assert "{{" not in out
(run / "JARVIS_GATE2_SENSITIVE_ROWS_REVIEW.md").write_text(out, encoding="utf-8", newline="\n")
print(f"review written: {out.count(chr(10))} lines, {n} scripted quotations, {out.count(F)//2} fenced blocks")
