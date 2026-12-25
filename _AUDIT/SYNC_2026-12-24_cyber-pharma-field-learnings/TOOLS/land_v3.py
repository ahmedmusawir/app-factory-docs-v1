"""Land AMENDED-v3 on the run branch: the moves, then one commit per document, then the MANIFEST's derived fields.
Usage: python -X utf8 land_v3.py <repo> <built tree from amend_v3.py> <dry dir> [--real]
Without --real it rehearses every step in <dry dir> (a copy of the pushed tip) and runs the lints there; it makes no commit.
With --real it writes to the repository's working tree and commits. It never pushes."""
import io, os, re, shutil, subprocess, sys, tarfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import amend_v3_data as D

REPO, NEW, DRY = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve()
REAL = "--real" in sys.argv
SUFFIX = " [Director rulings of 2026-12-25; AMENDED-v3]"
BM, PA, CO, TQ = D.BM, D.PA, D.CO, D.TQ
TIERS = ["01_CONSTITUTION", "02_PIPELINE_AGENTS", "03_BUILD_METHODOLOGY", "04_REFERENCE_MANUALS", "05_DESIGN_SYSTEM"]
SCOPE = TIERS + ["10x Lab", "_ARCHIVE", "MANIFEST.md", "CHANGELOG.md"]

def git(*a, check=True):
    return subprocess.run(["git", "-c", "core.autocrlf=false", "-c", "core.quotepath=false", "-C", str(REPO), *a], capture_output=True, check=check).stdout
def tip(p): return git("cat-file", "blob", D.TIP + ":" + p)
def new(p): return (NEW / p).read_bytes()

if REAL:
    WORK = REPO
    assert git("rev-parse", "--abbrev-ref", "HEAD").decode().strip() == "docs/sync-cyber-pharma-field-learnings-2026-12-24"
    assert git("diff", "--cached", "--name-only").strip() == b"", "index is not clean"
    assert git("diff", "--name-only", D.TIP, "HEAD", "--", *SCOPE).strip() == b"", "content already differs from the pushed tip"
else:
    WORK = DRY
    if DRY.exists(): shutil.rmtree(DRY)
    DRY.mkdir(parents=True)
    tarfile.open(fileobj=io.BytesIO(git("archive", "--format=tar", D.TIP, "--", *SCOPE, "lints"))).extractall(DRY, filter="data")

def write(p, b):
    (WORK / p).parent.mkdir(parents=True, exist_ok=True); (WORK / p).write_bytes(b)

# ---- MANIFEST and CHANGELOG, built up commit by commit
MAN = tip("MANIFEST.md").decode("utf-8").split("\n"); MANF = new("MANIFEST.md").decode("utf-8").split("\n")
def mrow(L, n):
    k = [i for i, x in enumerate(L) if re.match(r"\| %s \| \d" % re.escape(n), x) and x.count("|") == 7]
    assert len(k) <= 1, n; return k[0] if k else None
def manifest(name, op):
    if op == "delete": i = mrow(MAN, name); assert i is not None and mrow(MANF, name) is None; del MAN[i]; return
    f = mrow(MANF, name); assert f is not None, name
    if op == "add": assert mrow(MAN, name) is None; MAN.insert(mrow(MAN, "APP_FACTORY_SKILLS_PLAYBOOK"), MANF[f])
    else: i = mrow(MAN, name); assert i is not None and MAN[i] != MANF[f], name; MAN[i] = MANF[f]
OLDH = "> **Version:** 1.0 · **Date:** 2026-12-24 · **Status:** Active"
CL0 = tip("CHANGELOG.md").decode("utf-8"); assert CL0.count(OLDH) == 1
CL0 = CL0.replace(OLDH, OLDH.replace("2026-12-24", D.DATE)).split("\n")
CROWS = ["| %s | %s | %s | %s |" % (D.DATE, a, b, D.IDS) for a, b in D.CHANGELOG_ROWS]; CHOSEN = set()
def changelog(i):
    CHOSEN.add(i); L = list(CL0); k = [j for j, x in enumerate(L) if x.startswith(D.CHANGELOG_ANCHOR)]; assert len(k) == 1
    L[k[0] + 1:k[0] + 1] = [r for j, r in enumerate(CROWS) if j in CHOSEN]; return "\n".join(L).encode("utf-8")

LOG = []
def say(*a):
    s = " ".join(str(x) for x in a); LOG.append(s); print(s)
def lints():
    r = subprocess.run([sys.executable, "lints/run_all.py"], cwd=WORK, capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    lines = [x for x in r.stdout.splitlines() if "] PASS" in x or "] FAIL" in x or "RESULT" in x]
    if r.returncode or "=== RESULT: PASS ===" not in r.stdout:
        say("LINTS FAILED"); say(r.stdout[-3000:]); raise SystemExit(2)
    return lines

def commit(subject, files=(), moves=(), copies=(), man=None, cl=None):
    assert "AMENDED-v3" in subject and "—" not in subject and "–" not in subject
    staged = set()
    for src, dst in moves:
        assert not (WORK / dst).exists(), dst
        if REAL: git("mv", "--", src, dst)
        else: (WORK / dst).parent.mkdir(parents=True, exist_ok=True); shutil.move(WORK / src, WORK / dst)
        staged |= {src, dst}
    content = {}
    for src, dst in copies: assert not (WORK / dst).exists(), dst; content[dst] = tip(src)
    for p in files: content[p] = new(p)
    if man: manifest(*man)
    if man or subject.startswith("docs(MANIFEST)"):
        content["MANIFEST.md"] = ("\n".join(MAN)).encode("utf-8")
    if cl is not None: content["CHANGELOG.md"] = changelog(cl)
    for p, b in content.items(): write(p, b); staged.add(p)
    res = lints()
    if REAL:
        git("add", "--", *sorted(content))
        got = set(git("diff", "--cached", "--name-only", "--no-renames").decode("utf-8").split("\n")) - {""}
        assert got == staged, (sorted(got ^ staged))
        for p, b in content.items(): assert git("cat-file", "blob", ":" + p) == b, p
        for src, dst in moves: assert git("rev-parse", ":" + dst) == git("rev-parse", D.TIP + ":" + src), dst
        git("commit", "-q", "-m", subject)
        sha = git("rev-parse", "HEAD").decode().strip()
        assert b"Co-Authored-By" not in git("log", "-1", "--format=%B")
    else: sha = "(rehearsal)"
    say("%s | %s | %s | files: %s" % (sha, subject, res[-1].strip() + " " + res[0].split("across")[-1].strip(), ", ".join(sorted(staged))))
    return sha

def doc(path, name, verb, text, cl, man="set", copy=None):
    return commit("docs(%s): %s - %s%s" % (name, verb, text, SUFFIX), files=[path], copies=[copy] if copy else [], man=(name, man), cl=cl)
AC = dict(D.ARCHIVE_COPIES)

# 1. the moves of section 2, with the archive copies
commit("chore(archive): file moves and archive copies, 10x Lab reset to .gitkeep" + SUFFIX,
       files=[p for p, *_ in D.NEW_EMPTY], moves=[(s, d) for s, d, *_ in D.MOVES], copies=D.ARCHIVE_COPIES, cl=18)
# 2. one commit per document
doc(BM + "ABM_PLAYBOOK.md", "ABM_PLAYBOOK", "v1.1", "new doc entering Hub, mandatory one-shot engineering execution, Appendix A shared module mechanics", 0, "add")
doc(BM + "APBM_PLAYBOOK.md", "APBM_PLAYBOOK", "v1.1", "new doc entering Hub, one-shot execution of each approved phase", 1, "add")
commit("docs(BIM_PLAYBOOK): retired from active doctrine - final v1.1 kept in _ARCHIVE" + SUFFIX, man=("BIM_PLAYBOOK", "delete"), cl=2)
doc(BM + "QAM_PLAYBOOK.md", "QAM_PLAYBOOK", "v1.1 amended", "two shots, each executed in one shot, conditional repair, one continuing QA branch", 3)
doc(CO + "SOFTWARE_FACTORY_PLAYBOOK.md", "SOFTWARE_FACTORY_PLAYBOOK", "v1.5 amended", "module types and mandatory one-shot execution in section 2.5", 4)
doc(CO + "APP_FACTORY_BLUEPRINT.md", "APP_FACTORY_BLUEPRINT", "v2.3", "one-shot pointer and renamed workflow reference, v2.2 archived", 5)
doc(PA + "ARCHITECT_PLAYBOOK.md", "ARCHITECT_PLAYBOOK", "v2.4 amended", "one-shot authoring pointer", 6)
doc(PA + "ENGINEER_PLAYBOOK.md", "ENGINEER_PLAYBOOK", "v1.4 amended", "one-shot execution pointer, no Git mutation in application repositories", 7)
doc(PA + "RECON_QUESTIONNAIRE.md", "RECON_QUESTIONNAIRE", "v0.7", "recon feeds one-shot execution, v0.6 archived", 8)
doc(BM + "RRM_PLAYBOOK.md", "RRM_PLAYBOOK", "v1.1 amended", "module mechanics reference is ABM_PLAYBOOK, one-shot pointer", 9)
doc(BM + "DEPLOYMENT_PLAYBOOK.md", "DEPLOYMENT_PLAYBOOK", "v1.1 amended", "authority table names ABM and APBM, rule unchanged", 10)
doc(BM + "QA_PLAYBOOK.md", "QA_PLAYBOOK", "v1.3 amended", "ABM and APBM in place of the retired BIM, two-shot pointer", 11)
doc(BM + "TESTING_PLAYBOOK.md", "TESTING_PLAYBOOK", "v2.3 amended", "one pointer on approved tests inside one-shot execution", 12)
doc(BM + "FEAT_PLAYBOOK.md", "FEAT_PLAYBOOK", "v1.2", "module mechanics reference is ABM_PLAYBOOK, v1.1 archived", 13)
doc(BM + "BUG_FIX_PLAYBOOK.md", "BUG_FIX_PLAYBOOK", "v1.2", "ABM and APBM named in scope and identity wording, v1.1 archived", 14)
doc(BM + "FFM_PLAYBOOK.md", "FFM_PLAYBOOK", "v1.4", "one workflow link renamed, v1.3 archived", 15)
TPL = sorted(p.relative_to(NEW).as_posix() for p in (NEW / TQ).rglob("*") if p.is_file() and p.read_bytes() != tip(p.relative_to(NEW).as_posix()))
commit("docs(QAM-TEMPLATES): set v0.4 amended - one-shot rule at the QA entry points, ABM and APBM in the module-type lists" + SUFFIX, files=TPL, cl=16)
commit("docs(ABM_APBM_WORKFLOW): v1.1 - workflow reference and diagram renamed for ABM and APBM, one-shot steps marked" + SUFFIX,
       files=[D.WF + "ABM_APBM_WORKFLOW.md", BM + "_assets/workflows/ABM_APBM_WORKFLOW.svg"], cl=17)
# 3. MANIFEST derived fields: the new content identity
assert "\n".join(MAN).encode("utf-8") != new("MANIFEST.md"); MAN[:] = MANF
last = commit("docs(MANIFEST): recompute derived fields [AMENDED-v3]")

# ---- the finished tree must equal the built tree, path for path and byte for byte
assert CHOSEN == set(range(len(CROWS)))
want = {p.relative_to(NEW).as_posix(): p.read_bytes() for s in SCOPE for p in ([NEW / s] if (NEW / s).is_file() else sorted((NEW / s).rglob("*"))) if p.is_file()}
if REAL:
    have = set(git("ls-tree", "-r", "--name-only", "HEAD", "--", *SCOPE).decode("utf-8").split("\n")) - {""}
    assert have == set(want), sorted(have ^ set(want))
    bad = [p for p, b in want.items() if git("cat-file", "blob", "HEAD:" + p) != b]
else:
    have = {p.relative_to(WORK).as_posix() for s in SCOPE for p in ([WORK / s] if (WORK / s).is_file() else (WORK / s).rglob("*")) if p.is_file()}
    assert have == set(want), sorted(have ^ set(want))
    bad = [p for p, b in want.items() if (WORK / p).read_bytes() != b]
assert not bad, bad
say("FINAL TREE EQUALS THE BUILT TREE: %d paths. Last content commit: %s" % (len(want), last))
if REAL: (Path(__file__).parent.parent / "AMENDED-v3_LANDING_LOG.txt").write_bytes(("\n".join(LOG) + "\n").encode("utf-8"))
