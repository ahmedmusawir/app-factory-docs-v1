"""Verify a landed tree against PROPOSED. Fail closed.
Rehearsal:  python -I -X utf8 rehearse.py <repo> <proposed dir> <python exe> --clone <empty work dir>
Live check: python -I -X utf8 rehearse.py <repo> <proposed dir> <python exe> --live <base sha>
--clone copies PROPOSED onto a disposable clone at HEAD and checks it. --live checks the repo's own HEAD against <base sha>."""
import re, shutil, subprocess, sys
from pathlib import Path

REPO, PROP, PY, MODE, ARG = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]
fails = []
# Generic patterns live here. The campaign's own private strings (repository names, pinned commits,
# the local user name) are read from a file kept OUTSIDE the repository, so that this tool can be published.
GENERIC = re.compile(r"C:[\\/]Users[\\/]|[A-Za-z0-9._%+-]+@(?!example\.invalid)[A-Za-z0-9.-]+\.[a-z]{2,}|\$\d+\.\d\d|"
                     r"(?i:api[_-]?key\s*[:=]|secret\s*[:=]|password\s*[:=]|BEGIN [A-Z ]*PRIVATE KEY)")
PRIV_FILE = Path(sys.argv[sys.argv.index("--private") + 1]) if "--private" in sys.argv else None
PRIV_WORDS = [w for w in (PRIV_FILE.read_text(encoding="utf-8").split("\n") if PRIV_FILE else []) if w.strip()]
PRIVATE = re.compile("|".join(map(re.escape, PRIV_WORDS))) if PRIV_WORDS else None
ARCHIVE = "_ARCHIVE/PROTOTYPING_PLAYBOOK_v1_0.md"
MODIFIED = ["03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md", "CHANGELOG.md", "MANIFEST.md"]
RECORDS = re.compile(r"^(_AUDIT/SYNC_2026-12-26_factory-support-assets/|RECOVERY\.md$|session_2026-12-26\.md$|agent_docs/(RESPONSES|SESSIONS)/response_2026-12-26_)")


def sh(*a, cwd=None, ok=True):
    p = subprocess.run(list(map(str, a)), cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if ok and p.returncode != 0:
        sys.exit("STOP: %s\n%s" % (" ".join(map(str, a)), p.stdout + p.stderr))
    return p


def check(name, cond, detail=""):
    print("%s  %s%s" % ("PASS" if cond else "FAIL", name, (" | " + str(detail)[:700]) if detail and not cond else ""))
    if not cond:
        fails.append(name)


prop_files = sorted(str(p.relative_to(PROP)).replace("\\", "/") for p in PROP.rglob("*") if p.is_file())
if MODE == "--clone":
    base = sh("git", "rev-parse", "HEAD", cwd=REPO).stdout.strip()
    tree = Path(ARG) / "hub"
    sh("git", "-c", "core.longpaths=true", "clone", "--quiet", "--no-hardlinks", "--config", "core.longpaths=true", REPO, tree)
    sh("git", "switch", "--quiet", "-c", "rehearsal", base, cwd=tree)
    (tree / ARCHIVE).write_bytes(subprocess.run(["git", "cat-file", "blob", base + ":" + MODIFIED[0]], cwd=tree, capture_output=True, check=True).stdout)
    for f in prop_files:
        (tree / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(PROP / f, tree / f)
    sh("git", "add", "-A", cwd=tree)
    sh("git", "-c", "user.name=rehearsal", "-c", "user.email=rehearsal@example.invalid", "commit", "--quiet", "-m", "rehearsal", cwd=tree)
else:
    base, tree = ARG, REPO
head = sh("git", "rev-parse", "HEAD", cwd=tree).stdout.strip()
print("BASE %s  HEAD %s" % (base, head))
check("working tree is clean", sh("git", "status", "--porcelain", cwd=tree).stdout.strip() == "")

changed = sorted(l.split("\t") for l in sh("git", "-c", "core.quotepath=false", "diff", "--name-status", base, head, cwd=tree).stdout.strip().split("\n"))
content = [(s, p) for s, p in changed if not RECORDS.match(p)]
records = [p for s, p in changed if RECORDS.match(p)]
check("content changes: exactly three existing files modified", sorted(p for s, p in content if s == "M") == MODIFIED, [x for x in content if x[0] == "M"])
check("content changes: added files are exactly PROPOSED plus the one archive",
      sorted(p for s, p in content if s == "A") == sorted(set(prop_files) - set(MODIFIED) | {ARCHIVE}), [p for s, p in content if s == "A"])
check("no deletion and no rename anywhere", all(s in ("A", "M") for s, p in changed), changed)
check("no archive, package, PDF, patch or diff is published", not any(p.lower().endswith((".zip", ".skill", ".pdf", ".patch", ".diff", ".pyc")) for s, p in changed))
for s, p in content:
    print("   %s %s" % (s, p))
print("   + %d run-record path(s)" % len(records))

bad = [f for f in prop_files if sh("git", "rev-parse", "%s:%s" % (head, f), cwd=tree).stdout.strip() != sh("git", "hash-object", "--no-filters", PROP / f, cwd=tree).stdout.strip()]
check("every landed blob equals its PROPOSED file, byte for byte", not bad, bad)
check("archive fidelity: archive blob equals the BASE blob of the playbook",
      sh("git", "rev-parse", head + ":" + ARCHIVE, cwd=tree).stdout.strip() == sh("git", "rev-parse", base + ":" + MODIFIED[0], cwd=tree).stdout.strip())

lint = sh(PY, "lints/run_all.py", cwd=tree, ok=False)
print(lint.stdout.strip())
check("four lints pass", lint.returncode == 0 and "RESULT: PASS" in lint.stdout)
check("lints see 39 files and 37 canonical names", "39 live docs" in lint.stdout and "37 canonical names" in lint.stdout)
scan = sh(PY, "-I", "-X", "utf8", REPO / "_AUDIT" / "SYNC_2026-12-24_cyber-pharma-field-learnings" / "TOOLS" / "manifest_scan.py", tree, "--check", ok=False)
print("   manifest scan:", [l for l in scan.stdout.split("\n") if l.startswith(("live tier", "stated", "RESULT"))])
check("MANIFEST derived fields equal the scan from disk", scan.returncode == 0 and "RESULT: all derived fields equal the scan" in scan.stdout)

# links and cross-references: every Hub path a published file names must exist
tier = tree / "03_BUILD_METHODOLOGY"
missing = []
for f in [p for s, p in content if p.endswith((".md", ".json", ".py"))]:
    if f == ARCHIVE or f.startswith("_RECIPES/"):
        continue
    text = (tree / f).read_text(encoding="utf-8")
    for ref in set(re.findall(r"`((?:_PROTOTYPING|_BENCHMARKING|_SKILLS|_RECIPES|_ARCHIVE|0[1-5]_[A-Z_]+)/[A-Za-z0-9_./-]*)`", text)):
        if not (tree / ref).exists():
            missing.append("%s -> %s" % (f, ref))
check("every Hub-root path named in a published file exists", not missing, missing)
pp = (tier / "PROTOTYPING_PLAYBOOK.md").read_text(encoding="utf-8")
check("PROTOTYPING_PLAYBOOK names all four support assets",
      all(x in pp for x in ("_PROTOTYPING/templates/CONTRACT.md", "_PROTOTYPING/templates/CLOSURE.md", "_PROTOTYPING/templates/REGISTER.csv", "_PROTOTYPING/examples/WORKED_EXAMPLE.md")))
bp = (tier / "BENCHMARKING_PLAYBOOK.md").read_text(encoding="utf-8")
check("BENCHMARKING_PLAYBOOK names the skill and the example, and every paired doc exists",
      "_SKILLS/stark-bench/" in bp and "_BENCHMARKING/examples/CR-BENCH-03/" in bp and all(p.is_file() for p in [
          tier / "QA_PLAYBOOK.md", tier / "TESTING_PLAYBOOK.md", tree / "01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md", tier / "APP_FACTORY_SKILLS_PLAYBOOK.md"]))
check("BENCHMARKING_PLAYBOOK: no draft marker left outside its history",
      "1.0-DRAFT" not in bp.split("# 18. Version History")[0] and "proposed placement" not in bp and "Open Items" not in bp)
md_links = []
for f in [p for s, p in content if p.endswith(".md") and p != ARCHIVE and not p.startswith("_RECIPES/")]:
    for target in re.findall(r"\]\((?!https?://|#)([^)\s]+)\)", (tree / f).read_text(encoding="utf-8")):
        if not ((tree / f).parent / target.split("#")[0]).exists():
            md_links.append("%s -> %s" % (f, target))
check("no broken relative markdown link in the published files", not md_links, md_links)

# one copy of each reusable asset
dupes = {}
for s, p in content:          # run records are out of scope: the report log is kept in two folders by standing practice
    if s == "A" and p != ARCHIVE:
        dupes.setdefault(sh("git", "rev-parse", "%s:%s" % (head, p), cwd=tree).stdout.strip(), []).append(p)
dupes = [v for v in dupes.values() if len(v) > 1]
check("no added file is a second copy of another added file", not dupes, dupes)
check("single homes: no examples folder inside the skill, no templates under Build Methodology, nothing packed",
      not (tree / "_SKILLS/stark-bench/examples").exists() and not (tier / "_templates/PROTOTYPING").exists())
names = {}
for s, p in content:
    names.setdefault(p.rsplit("/", 1)[-1], []).append(p)
same_name = {k: v for k, v in names.items() if len(v) > 1 and k not in ("README.md", "bench.json", "CLAUDE.md")}
check("no canonical or reusable file name appears twice outside the archive",
      set(same_name) <= {"PROTOTYPING_PLAYBOOK_v1_0.md"}, same_name)

# skill consistency
sk = tree / "_SKILLS" / "stark-bench"
named = set()
for f in ("CLAUDE.md", "SKILL.md", "README.md", "references/BENCH_LAWS.md"):
    named |= set(re.findall(r"`((?:references|templates|scripts|examples)/[A-Za-z0-9_./-]+)`", (sk / f).read_text(encoding="utf-8")))
check("skill: every file the skill names exists in the skill", not [n for n in named if not (sk / n).exists()], sorted(named))
check("skill holds exactly its eight files",
      sorted(str(p.relative_to(sk)).replace("\\", "/") for p in sk.rglob("*") if p.is_file()) ==
      ["CLAUDE.md", "README.md", "SKILL.md", "references/BENCH_LAWS.md", "references/VERIFIER_BRIEF.md", "scripts/bench.py", "templates/TASK_REVIEW.md", "templates/bench.json"])
alltext = "\n".join(p.read_text(encoding="utf-8") for p in sk.rglob("*") if p.is_file())
old = re.findall(r"ASTRA_6|FABLE_5|KIMI_|MINIMAX|ERGO_1|[Aa]uditor(?! seat is replaced)|Opus 5\.5|Opy |v1\.1|E1_CONSTITUTION", alltext)
check("skill: no historical roster, persona, v0.1 seat or versioned playbook reference", not old, old)
check("skill version is 0.2 in CLAUDE.md, SKILL.md, README.md and bench.py",
      all(x in (sk / f).read_text(encoding="utf-8") for f, x in (("CLAUDE.md", "**Version:** 0.2"), ("SKILL.md", "| 0.2 | 2026-12-26"), ("README.md", "Version 0.2"), ("scripts/bench.py", 'VERSION = "0.2"'))))
check("SKILL.md is under 500 lines and has the v2 frontmatter", len((sk / "SKILL.md").read_text(encoding="utf-8").split("\n")) < 500
      and (sk / "SKILL.md").read_text(encoding="utf-8").startswith("---\nname: stark-bench\n"))
check("bench.py compiles", sh(PY, "-I", "-c", "import ast,sys; ast.parse(open(sys.argv[1], encoding='utf-8').read())", sk / "scripts" / "bench.py", ok=False).returncode == 0)
check("the reusable config template is valid JSON made only of placeholders for campaign values",
      sh(PY, "-I", "-c", "import json,sys; c=json.load(open(sys.argv[1], encoding='utf-8')); assert '<' in c['campaign'] and '<' in c['root'] and all('<' in s['source'] for s in c['specimens']) and all('<' in x['id'] for x in c['contestants'])", sk / "templates" / "bench.json", ok=False).returncode == 0)

# private or restricted information, in every file this branch publishes (content and records)
hits = []
for s, p in changed:
    try:
        text = (tree / p).read_text(encoding="utf-8")
    except UnicodeDecodeError:
        hits.append("%s: not UTF-8 text" % p)
        continue
    for n, line in enumerate(text.split("\n"), 1):
        found = [m.group(0) for m in PRIVATE.finditer(line)] if PRIVATE else []
        if "/TOOLS/" not in p:          # the tools hold the generic patterns themselves
            found += [m.group(0) for m in GENERIC.finditer(line)]
        hits += ["%s:%d: %s" % (p, n, x) for x in found]
check("private-information scan over all %d published files (%d campaign-private strings plus local paths, e-mail, prices, secrets): no hit"
      % (len(changed), len(PRIV_WORDS)), bool(PRIV_WORDS) and not hits, hits[:12])
enc = [p for s, p in changed if not p.startswith(("0", "MANIFEST", "CHANGELOG")) and re.search("[\u0080-\u009f\ufffd]|\u00c3|\u00e2\u20ac", (tree / p).read_text(encoding="utf-8"))]
check("encoding: no mojibake or C1 control in published files outside the lint scope", not enc, enc)
check("no CR byte in any published blob", not [p for s, p in changed if b"\r" in subprocess.run(["git", "cat-file", "blob", "%s:%s" % (head, p)], cwd=tree, capture_output=True).stdout])
print("TREE:", sh("git", "rev-parse", head + "^{tree}", cwd=tree).stdout.strip())
print("\nVERIFY RESULT (%s): %s" % (MODE.strip("-"), "PASS" if not fails else "FAIL: " + "; ".join(fails)))
sys.exit(1 if fails else 0)
