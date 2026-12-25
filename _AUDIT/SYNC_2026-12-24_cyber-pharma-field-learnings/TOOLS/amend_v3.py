"""Build AMENDED-v3 in a scratch copy of the pushed tip, check it, and write the amendment record.
Usage: python -X utf8 amend_v3.py <repo> <scratch dir> [--emit]
Never writes to tier documents in <repo>. With --emit it writes the draft amendment files into the run folder."""
import difflib, hashlib, io, os, re, shutil, subprocess, sys, tarfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import amend_v3_data as D

REPO, OUT = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
RUNREL = "_AUDIT/SYNC_2026-12-24_cyber-pharma-field-learnings"
PERSONA = re.compile(r"\b(Friday|Tony|Cody|Claudy|Jarvis|Coach|Frank|Heather|JARVIS|Opy|Astra)\b")
VREF = re.compile(r"([A-Za-z0-9_\-]+_v\d+(?:[._]\d+)*)\.md")
TIERS = ["01_CONSTITUTION", "02_PIPELINE_AGENTS", "03_BUILD_METHODOLOGY", "04_REFERENCE_MANUALS", "05_DESIGN_SYSTEM"]
errors, notes = [], []
def git(*a): return subprocess.run(["git", "-c", "core.autocrlf=false", "-c", "core.quotepath=false", "-C", str(REPO), *a], capture_output=True, check=True).stdout
def rd(p): return (OUT / p).read_bytes().decode("utf-8")
def wr(p, t): (OUT / p).parent.mkdir(parents=True, exist_ok=True); (OUT / p).write_bytes(t.encode("utf-8"))
def err(m): errors.append(m)

# ---- scratch copy of the tip
if OUT.exists(): shutil.rmtree(OUT)
OUT.mkdir(parents=True)
tarfile.open(fileobj=io.BytesIO(git("archive", "--format=tar", D.TIP, "--", *TIERS, "10x Lab", "_ARCHIVE", "lints", "MANIFEST.md", "CHANGELOG.md"))).extractall(OUT, filter="data")
BASE = {}
def base(p):
    if p not in BASE: BASE[p] = git("cat-file", "blob", D.TIP + ":" + p).decode("utf-8")
    return BASE[p]

# ---- archives and moves
for src, dst in D.ARCHIVE_COPIES:
    assert not (OUT / dst).exists(), dst; shutil.copyfile(OUT / src, OUT / dst)
for src, dst, *_ in D.MOVES:
    assert not (OUT / dst).exists(), dst; shutil.move(OUT / src, OUT / dst)
for p, *_ in D.NEW_EMPTY: wr(p, "")

# ---- new documents built from the originals
def cap(t): return re.sub(r"(?m)(^|(?<=[.!?] )|(?<=\| )|(?<=\*\* ))the Director", "The Director", t)
SUBLOG = {}
for src, dst, subs, _, _ in D.BUILT:
    t = rd(src); log = []
    for sid, kind, old, new, why in subs:
        if kind == "head":
            i = t.find("\n" + old); assert i >= 0, sid; log.append((sid, kind, t[:i + 1], new, why, 1)); t = new + t[i + 1:]
        elif kind == "one":
            if t.count(old) != 1: err("%s: old text found %d times in %s" % (sid, t.count(old), src)); continue
            t = t.replace(old, new); log.append((sid, kind, old, new, why, 1))
        elif kind == "all":
            c = t.count(old)
            if c < 1: err("%s: old text not found in %s" % (sid, src)); continue
            t = t.replace(old, new); log.append((sid, kind, old, new, why, c))
        elif kind == "before":
            L = t.split("\n"); k = [i for i, x in enumerate(L) if x.startswith(old)]
            if len(k) != 1: err("%s: anchor found %d times" % (sid, len(k))); continue
            L[k[0]:k[0]] = new.rstrip("\n").split("\n") + [""]; t = "\n".join(L); log.append((sid, kind, old, new, why, 1))
        elif kind == "tail":
            t = t.rstrip("\n") + "\n" + new; log.append((sid, kind, "(end of file)", new, why, 1))
        elif kind == "versioned":
            m = sorted(set(x.group(0) for x in VREF.finditer(t))); t = VREF.sub(r"\1", t); log.append((sid, kind, ", ".join(m), "the same names without `.md`", why, len(m)))
    if dst.endswith(".md") and "PLAYBOOK" in dst: t = cap(t)
    wr(dst, t); SUBLOG[dst] = log
    bad = sorted(set(PERSONA.findall(t)))
    if bad: err("persona or model names left in %s: %s" % (dst, bad))

# ---- edits to existing documents
EDLOG = []
for rid, f, kind, old, new, why in D.EDITS:
    t = rd(f)
    if kind == "replace":
        if t.count(old) != 1: err("%s: old text found %d times in %s" % (rid, t.count(old), f)); continue
        ln = t[:t.index(old)].count("\n") + 1; t = t.replace(old, new)
    else:
        nth = re.match(r"@(\d):", old); old = old[3:] if nth else old; nth = int(nth.group(1)) if nth else 0
        L = t.split("\n"); k = [i for i, x in enumerate(L) if old in x]
        if nth: k = k[nth - 1:nth]
        if len(k) != 1: err("%s: anchor line found %d times in %s" % (rid, len(k), f)); continue
        bl = [i for i, x in enumerate(base(f).split("\n")) if x == L[k[0]]]
        ln = (bl[nth - 1] if nth else bl[0]) + 1 if bl else k[0] + 1
        if kind == "after": L[k[0] + 1:k[0] + 1] = [""] + new.split("\n")
        elif kind == "row": L[k[0] + 1:k[0] + 1] = new.split("\n")
        elif kind == "delete": old = L[k[0]]; del L[k[0]]
        t = "\n".join(L)
    wr(f, t); EDLOG.append((rid, f, kind, old, new, why, ln))

# ---- versions
VLOG = []
def vrow(f, ver, date, newrow, before=False):
    L = rd(f).split("\n"); k = [i for i, x in enumerate(L) if x.startswith("| %s | %s |" % (ver, date))]
    if len(k) != 1: err("version row | %s | %s | found %d times in %s" % (ver, date, len(k), f)); return
    L.insert(k[0] if before else k[0] + 1, newrow); wr(f, "\n".join(L))
def header(f, old, new):
    t = rd(f); head = "\n".join(t.split("\n")[:10])
    if head.count(old) != 1: err("header text %r found %d times in the first 10 lines of %s" % (old, head.count(old), f)); return
    wr(f, t.replace(old, new, 1))
for f, ov, od, nv, text in D.BUMPS:
    header(f, "**Version:** %s · **Date:** %s" % (ov, od), "**Version:** %s · **Date:** %s" % (nv, D.DATE))
    row = "| %s | %s | %s |" % (nv, D.DATE, text); vrow(f, ov, od, row); VLOG.append((f, ov, nv, row, "bump"))
for f, ver, text in D.AMENDS:
    header(f, "**Version:** %s · **Date:** 2026-12-24" % ver, "**Version:** %s · **Date:** %s" % (ver, D.DATE))
    row = "| %s | %s | %s%s |" % (ver, D.DATE, D.AMEND_PREFIX, text)
    vrow(f, ver, "2026-12-24", row, before="SOFTWARE_FACTORY" in f); VLOG.append((f, ver, ver, row, "amend"))

# ---- MANIFEST and CHANGELOG
docs = {p.stem: p.read_bytes().decode("utf-8") for t in TIERS for p in sorted((OUT / t).glob("*.md"))}
rx = {n: re.compile(r"(?<![A-Z_])" + n + r"(?![A-Z_])") for n in docs}
def declared(n):
    line = next(x for x in docs[n].split("\n")[:12] if "**Pairs with:**" in x); g = line.find("**Governed by:**")
    line = line[g if g >= 0 else line.find("**Pairs with:**"):]
    return sorted(k for k in docs if k != n and rx[k].search(line))
man = rd("MANIFEST.md"); man = man.replace("> **Version:** 1.0 · **Date:** 2026-12-24 · **Status:** Active", "> **Version:** 1.0 · **Date:** %s · **Status:** Active" % D.DATE, 1)
ML = man.split("\n"); MLOG = []
for n, old, new in D.MANIFEST_PURPOSE_EDITS:
    k = [i for i, x in enumerate(ML) if x.startswith("| %s | " % n) and old in x]; assert len(k) == 1, n; ML[k[0]] = ML[k[0]].replace(old, new)
k = [i for i, x in enumerate(ML) if re.match(r"\| BIM_PLAYBOOK \| \d", x)]; assert len(k) == 1; MLOG.append(("removed", ML[k[0]])); del ML[k[0]]
k = [i for i, x in enumerate(ML) if re.match(r"\| APP_FACTORY_SKILLS_PLAYBOOK \| \d", x)]; assert len(k) == 1
ML[k[0]:k[0]] = ["| %s | 0 | 0 | 0 | %s | x |" % (n, p) for n, p in D.MANIFEST_NEW_ROWS.items()]
for i, x in enumerate(ML):
    m = re.match(r"\| ([A-Z][A-Z0-9_]+) \| [0-9]", x)
    if not m or m.group(1) not in docs or x.count("|") != 7: continue
    n = m.group(1); c = [y.strip() for y in x.strip().strip("|").split("|")]
    h = re.search(r"\*\*Version:\*\* (.+?) · \*\*Date:\*\* (\S+) · \*\*Status:\*\* (.+)", docs[n]).groups()
    new = "| %s | %s | %s | %s | %s | %s |" % (n, h[0], h[1], h[2].strip(), c[4], ", ".join(declared(n)))
    if new != x: MLOG.append(("added" if n in D.MANIFEST_NEW_ROWS else "changed", new)); ML[i] = new
wr("MANIFEST.md", "\n".join(ML))
ms = subprocess.run([sys.executable, "-I", "-X", "utf8", str(Path(__file__).parent / "manifest_scan.py"), str(OUT), "--write", D.DATE], capture_output=True, text=True, encoding="utf-8")
wr("MANIFEST.md", (OUT / "MANIFEST.md").read_bytes().decode("utf-8").replace("\r\n", "\n"))
msc = subprocess.run([sys.executable, "-I", "-X", "utf8", str(Path(__file__).parent / "manifest_scan.py"), str(OUT)], capture_output=True, text=True, encoding="utf-8").stdout
if "all derived fields equal the scan" not in msc: err("MANIFEST scan: " + msc[-800:])
cl = rd("CHANGELOG.md").replace("> **Version:** 1.0 · **Date:** 2026-12-24 · **Status:** Active", "> **Version:** 1.0 · **Date:** %s · **Status:** Active" % D.DATE, 1)
CL = cl.split("\n"); k = [i for i, x in enumerate(CL) if x.startswith(D.CHANGELOG_ANCHOR)]; assert len(k) == 1
CROWS = ["| %s | %s | %s | %s |" % (D.DATE, a, b, D.IDS) for a, b in D.CHANGELOG_ROWS]; CL[k[0] + 1:k[0] + 1] = CROWS; wr("CHANGELOG.md", "\n".join(CL))

# ---- checks on the proposed tree
env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
lint = subprocess.run([sys.executable, "lints/run_all.py"], cwd=OUT, capture_output=True, text=True, encoding="utf-8", env=env)
LINT = [x for x in lint.stdout.splitlines() if "PASS" in x or "FAIL" in x or "RESULT" in x or re.match(r"\S+:\d+: \[", x)]
if lint.returncode or "=== RESULT: PASS ===" not in lint.stdout: err("lints: " + "\n".join(LINT[-25:]))
tenx = sorted(p.name for p in (OUT / "10x Lab").iterdir())
if tenx != [".gitkeep"]: err("10x Lab holds %s" % tenx)
live = [p for t in TIERS for p in sorted((OUT / t).rglob("*")) if p.is_file() and p.suffix in (".md", ".svg", ".json")] + [OUT / "MANIFEST.md"]
BIMLEFT = []
for p in live:
    for i, x in enumerate(p.read_bytes().decode("utf-8").split("\n"), 1):
        if re.search(r"(?<![A-Za-z_])BIM(?![A-Za-z])", x): BIMLEFT.append((p.relative_to(OUT).as_posix(), i, x.strip()))
changed = {}
for p in sorted(OUT.rglob("*")):
    if not p.is_file(): continue
    r = p.relative_to(OUT).as_posix(); new = p.read_bytes()
    try: old = git("cat-file", "blob", D.TIP + ":" + r)
    except subprocess.CalledProcessError: old = None
    if old != new: changed[r] = (old, new)
removed = [src for src, *_ in D.MOVES]
names = {p.name for t in TIERS for p in (OUT / t).rglob("*.md")} | {"MANIFEST.md", "CHANGELOG.md", "ACCEPTANCE_SPEC.md", "RETROSPECTIVE.md", "CLAUDE.md", "AGENTS.md", "SKILL.md"}
for r, (old, new) in changed.items():
    if not r.endswith((".md", ".svg")) or r.startswith("_ARCHIVE/"): continue
    ol = set((old or b"").decode("utf-8").split("\n"))
    for x in new.decode("utf-8").split("\n"):
        if x in ol: continue
        if r not in [b for _, b, *_ in D.BUILT] and PERSONA.search(x): err("persona name in added text of %s: %s" % (r, x[:90]))
        for m in re.findall(r"`([A-Z][A-Z0-9_]+\.md)`", x):
            if m not in names and not re.match(r"(ABM|QAM)_|REGRESSION_|README|FILE_INDEX|RECOVERY|MODULE_BRIEF|DATA_CONTRACT", m): notes.append("name not found in the tier folders (check): %s in %s" % (m, r))
a, b = rd(D.TQ + "CLAUDE.md"), rd(D.TQ + "AGENTS.md"); cut = lambda t: t[t.index("<!-- ROUTING TEXT"):].split("\n", 1)[1]
if cut(a) != cut(b): err("QAM/CLAUDE.md and QAM/AGENTS.md routing text differ")
for f, head in ((D.BM + "ABM_PLAYBOOK.md", "## Mandatory rule — one-shot engineering execution"), (D.BM + "QAM_PLAYBOOK.md", "### Mandatory rule — two shots, each executed in one shot"), (D.BM + "APBM_PLAYBOOK.md", "## Mandatory rule — one-shot execution, one approved phase at a time"), (D.BM + "ABM_PLAYBOOK.md", "## Appendix A — Shared module mechanics carried from the retired BIM playbook")):
    if rd(f).count("\n" + head + "\n") != 1: err("heading missing or repeated in %s: %s" % (f, head))
def heads(t): return [x for x in t.split("\n") if re.match(r"#{1,6} ", x)]
for r, (old, new) in changed.items():
    if old is None or not r.endswith(".md") or r.startswith(("_ARCHIVE/", "MANIFEST", "CHANGELOG")): continue
    lost = [h for h in heads(old.decode("utf-8")) if h not in heads(new.decode("utf-8"))]
    if lost: notes.append("heading text changed in %s: %s" % (r, lost))

print("errors:", len(errors)); [print("  ERROR", e) for e in errors]
print("notes:", len(notes)); [print("  note", n) for n in sorted(set(notes))]
print("\n".join(LINT[-6:])); print(msc.strip().split("\n")[0]); print(msc.strip().split("\n")[-1] if "RESULT" in msc else "")
print("changed or new paths:", len(changed), "| removed paths:", len(removed), "| edit rows:", len(EDLOG), "| BIM mentions left in live files:", len(BIMLEFT))
if errors or "--emit" not in sys.argv: raise SystemExit(1 if errors else 0)

# ---- emit the draft amendment
RUN = REPO / RUNREL; PROP = RUN / "AMENDED-v3_PROPOSED"
if PROP.exists(): shutil.rmtree(PROP)
for _, dst, *_ in D.BUILT:
    (PROP / dst).parent.mkdir(parents=True, exist_ok=True); (PROP / dst).write_bytes((OUT / dst).read_bytes())
patch = []
for r in sorted(changed):
    old, new = changed[r]
    if r.startswith("_ARCHIVE/") or r == "10x Lab/.gitkeep": continue
    o = (old or b"").decode("utf-8").split("\n"); n = new.decode("utf-8").split("\n")
    patch += list(difflib.unified_diff(o, n, "a/" + r if old is not None else "/dev/null", "b/" + r, lineterm="", n=2))
(RUN / "AMENDED-v3_FULL_CHANGES.patch").write_bytes(("\n".join(patch) + "\n").encode("utf-8"))
sha = lambda b: hashlib.sha256(b).hexdigest()
def blk(old, new, anchor=False):
    s = ("Line it goes below (unchanged):" if anchor else "Old text:") + "\n\n~~~~\n" + old + "\n~~~~\n\n" if old is not None else ""
    return s + "New text:\n\n<<<BEGIN\n" + new + "\nEND>>>\n"
o = []; A = o.append
A("# AMENDED-v3 — DRAFT for the Director's approval\n")
A("> Run `SYNC_2026-12-24_cyber-pharma-field-learnings`. Drafted by Claudy, Sync Engineer seat, %s Asia/Dhaka. Amends `UPDATE_MAP.md` revision 3 (frozen 2026-12-24 17:39) as already amended by AMENDED-v1 and AMENDED-v2." % D.DATE)
A("> **Status: DRAFT — NOT APPROVED.** Nothing in it has been applied. No canonical file changed, no commit, no push.")
A("> **Authority to draft:** the Director's instruction of 2026-12-25, \"FINAL DOCTRINE AMENDMENT BEFORE MERGE\", rulings 1 to 8, relayed by the Architect. The rulings are quoted in `GATE_Q_DIRECTOR_RULINGS_2026-12-25.md` in this folder.")
A("> Old text and line numbers are those of the pushed tip, `%s`. All new wording is ENGINEER-PROPOSED unless a row says it is the Director's ruling text." % D.TIP)
A("> **Generated by** `TOOLS/amend_v3.py` from `TOOLS/amend_v3_data.py`. The same data was applied to a scratch copy of the pushed tip; section 9 gives the results. Complete proposed text of the four built files: `AMENDED-v3_PROPOSED/`. Every changed line of every existing file: `AMENDED-v3_FULL_CHANGES.patch`.\n")
A("## 1. What this amendment does\n")
A("| Ruling | Short name | Where it lands |\n|---|---|---|")
for r, n, w in (("R1", "Mainstream adoption of ABM, APBM and QAM", "Two new canonical playbooks in `03_BUILD_METHODOLOGY/`; `SOFTWARE_FACTORY_PLAYBOOK.md` §2.5; QAM §1 and §16; MANIFEST"),
                ("R2", "Retire BIM", "`BIM_PLAYBOOK.md` moved to `_ARCHIVE/`; every active reference reconciled, row by row; shared mechanics carried into `ABM_PLAYBOOK.md` Appendix A"),
                ("R3", "Reset the 10x Lab", "Both files moved out; `.gitkeep` added"),
                ("R4", "Mandatory one-shot engineering", "Owning rule at the top of `ABM_PLAYBOOK.md`; `APBM_PLAYBOOK.md`; pointers"),
                ("R5", "Mandatory two-shot QAM", "Owning rule in `QAM_PLAYBOOK.md` §1; templates"),
                ("R6", "Repair and retest are conditional", "Same QAM rule"),
                ("R7", "One continuing QA branch; Git authority", "Same QAM rule; `APBM_PLAYBOOK.md` Git wording; `DEPLOYMENT_PLAYBOOK.md` §3"),
                ("R8", "One-shot impossible to overlook", "Pointers at every authoring and execution entry point, listed in section 4")):
    A("| %s | %s | %s |" % (r, n, w))
A("\nQA-F01, QA-F02 and QA-F03 were repaired under AMENDED-v2 and pushed at `a42fe06` before these rulings arrived. Their text is not changed here. This amendment builds on that tip.\n")
A("## 2. File operations\n")
A("| Operation | From | To | Ruling | Note |\n|---|---|---|---|---|")
for s, d, r, n in D.MOVES: A("| MOVE, byte-identical | `%s` | `%s` | %s | %s |" % (s, d, r, n))
for s, d, _, r, n in D.BUILT: A("| BUILD from the original | `%s` | `%s` | %s | %s |" % (s, d, r, n))
for s, d in D.ARCHIVE_COPIES: A("| ARCHIVE COPY, byte-identical | `%s` | `%s` | R1 to R8 | Outgoing version of a document first bumped by this amendment |" % (s, d))
for p, r, n in D.NEW_EMPTY: A("| NEW, empty | — | `%s` | %s | %s |" % (p, r, n))
A("\nAfter these operations the `10x Lab` folder holds only `.gitkeep`, and no playbook exists twice in the live tree.\n")
A("## 3. The four built files\n")
A("Each is the original with the substitutions below, in this order. The complete result is in `AMENDED-v3_PROPOSED/`.\n")
for src, dst, subs, _, _ in D.BUILT:
    A("### `%s`\n" % dst); A("- **Built from:** `%s` (the original, after its move)\n- **Proposed file SHA-256:** `%s`\n" % (src, sha((OUT / dst).read_bytes())))
    for sid, kind, old, new, why, c in SUBLOG[dst]:
        A("#### Row %s — %s\n" % (sid, why))
        if kind == "head": A("- **Operation:** REPLACE everything above the line `## 1. The operating promise` (the original title and header lines) with the new text\n"); A(blk(None, new.rstrip("\n")))
        elif kind == "before": A("- **Operation:** INSERT the new text directly above the line that starts with the anchor\n"); A(blk(old, new.rstrip("\n"), True))
        elif kind == "tail": A("- **Operation:** APPEND at the end of the file\n"); A(blk(None, new.strip("\n")))
        elif kind == "versioned": A("- **Operation:** in %d versioned source file names, remove the `.md` suffix. The versioned-references lint forbids such names in live documents. Names: %s\n" % (c, old))
        else: A("- **Operation:** REPLACE %s\n" % ("this span, once" if kind == "one" else "every occurrence (%d)" % c)); A(blk(old, new))
A("## 4. Edits to existing documents\n")
A("Row format as in AMENDED-v1 and AMENDED-v2. `REPLACE` changes the one occurrence of the old text. `INSERT-AFTER` adds a new paragraph below the named line. `INSERT-ROW` adds one line directly below the named line. `DELETE` removes the named line.\n")
for rid, f, kind, old, new, why, ln in EDLOG:
    A("### Row %s\n" % rid); A("- **File:** `%s`\n- **Line at the pushed tip:** %d\n- **Operation:** %s\n- **Ruling:** %s\n" % (f, ln, {"replace": "REPLACE this span", "after": "INSERT-AFTER", "row": "INSERT-ROW", "delete": "DELETE this line"}[kind], why))
    if kind == "delete": A("Old text:\n\n~~~~\n" + old + "\n~~~~\n")
    elif kind == "replace": A(blk(old, new))
    else: A(blk(base(f).split("\n")[ln - 1], new, True))
A("## 5. Versions, MANIFEST and CHANGELOG\n")
A("**Documents first bumped by this amendment** get a new version, the date %s, the Version History row below, and an archive copy of the outgoing version (section 2).\n" % D.DATE)
for f, ov, nv, row, k in VLOG:
    if k == "bump": A("`%s`, %s → %s:\n\n<<<BEGIN\n%s\nEND>>>\n" % (f, ov, nv, row))
A("**Documents already bumped in this run** keep their version, because the skill allows one bump per document per run and these versions have not been merged. Their header date becomes %s, and each gains one Version History row directly below its row of 2026-12-24 (above it in `SOFTWARE_FACTORY_PLAYBOOK.md`, whose table runs newest first).\n" % D.DATE)
for f, ov, nv, row, k in VLOG:
    if k == "amend": A("`%s`, %s:\n\n<<<BEGIN\n%s\nEND>>>\n" % (f, ov, row))
A("**MANIFEST.md.** Header date %s. Count of live tier documents 35 → %d. Rows:\n" % (D.DATE, len(docs)))
for k, r in MLOG: A("- %s: `%s`" % (k, r if len(r) < 420 else r[:417] + "…"))
A("\nThe dependency map and the appendix are regenerated by `TOOLS/manifest_scan.py`; the result is in the patch file.\n")
A("**CHANGELOG.md.** Header date %s. %d new rows directly below the last row of 2026-12-24. No older row changes.\n" % (D.DATE, len(CROWS)))
A("<<<BEGIN\n" + "\n".join(CROWS) + "\nEND>>>\n")
STATIC = open(Path(__file__).parent / "amend_v3_static.md", encoding="utf-8").read().split("<!--SPLIT-->\n"); A(STATIC[0])
A("## 8. BIM mentions that stay, as history\n")
A("After the amendment, the word BIM remains in %d lines of the live tree. Each is history, provenance or a statement of the retirement, and none routes future work into BIM:\n" % len(BIMLEFT))
A("| File | Line | Text |\n|---|---|---|")
for f, i, x in BIMLEFT: A("| `%s` | %d | %s |" % (f, i, (x if len(x) < 170 else x[:167] + "…").replace("|", "¦")))
A("\n## 9. Checks run on the proposed text\n")
A("Run by the Engineer on a scratch copy of the pushed tip with every operation above applied. These are the Engineer's own checks, not QA.\n")
for x in LINT[-6:]: A("- Lint: `%s`" % x.strip())
A("- MANIFEST: %s; %s" % (msc.strip().split("\n")[0], msc.strip().split("\n")[-1]))
A("- `10x Lab` contents: `.gitkeep` only.")
A("- Old text of every row found exactly once at the pushed tip: %d rows in existing documents, %d substitutions in the built files." % (len(EDLOG), sum(len(v) for v in SUBLOG.values())))
A("- `QAM/CLAUDE.md` and `QAM/AGENTS.md`: routing text still identical.")
A("- No persona or model name in any added line or in the four built files.")
A("- Paths changed or added: %d. Paths removed from their old place: %d." % (len(changed), len(removed)))
for n in sorted(set(notes)): A("- Note: %s" % n)
A("\n" + STATIC[1]); A("## 12. Approval\n\n- **Director:** PENDING.\n")
doc = "\n".join(o); (RUN / "UPDATE_MAP_AMENDED-v3.md").write_bytes(doc.encode("utf-8"))
print("EMITTED. amendment sha256", sha(doc.encode("utf-8")), "| new-text blocks", doc.count("<<<BEGIN\n"), "| lines", doc.count("\n"))
