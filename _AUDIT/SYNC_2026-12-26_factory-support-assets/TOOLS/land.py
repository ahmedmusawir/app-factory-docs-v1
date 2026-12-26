"""Land the approved content on the run branch, one commit per document, lints before every commit. Fail closed.
usage: python -I -X utf8 land.py <repo> <proposed dir> <python exe> <base sha> <branch>
The run-state checkpoint must already be committed. Nothing is pushed here."""
import shutil, subprocess, sys
from pathlib import Path

REPO, PROP, PY, BASE, BRANCH = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]
RUN = "SYNC_2026-12-26_factory-support-assets"


def sh(*a, ok=True):
    p = subprocess.run(list(map(str, a)), cwd=REPO, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if ok and p.returncode != 0:
        sys.exit("STOP: %s\n%s" % (" ".join(map(str, a)), p.stdout + p.stderr))
    return p.stdout.strip()


def blob(path):
    return subprocess.run(["git", "cat-file", "blob", "%s:%s" % (BASE, path)], cwd=REPO, capture_output=True, check=True).stdout.decode("utf-8")


def write(rel, text):
    p = REPO / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(text.encode("utf-8"))


def copy(prefix):
    done = []
    for f in sorted(p for p in PROP.rglob("*") if p.is_file()):
        rel = str(f.relative_to(PROP)).replace("\\", "/")
        if rel.startswith(prefix):
            (REPO / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(f, REPO / rel)
            done.append(rel)
    if not done:
        sys.exit("STOP: nothing under " + prefix)
    return done


def one(lines, start):
    hit = [l for l in lines if l.startswith(start)]
    if len(hit) != 1:
        sys.exit("STOP: %d lines start with %r" % (len(hit), start))
    return hit[0]


# preconditions
if sh("git", "rev-parse", "--abbrev-ref", "HEAD") != BRANCH:
    sys.exit("STOP: not on " + BRANCH)
if sh("git", "status", "--porcelain"):
    sys.exit("STOP: tree is not clean before the per-document sequence:\n" + sh("git", "status", "--porcelain"))
if sh("git", "rev-parse", "HEAD~1") != BASE or not sh("git", "log", "-1", "--format=%s").startswith("chore(sync): run-state checkpoint"):
    sys.exit("STOP: HEAD is not the run-state checkpoint directly on BASE")

man_base, man_final = blob("MANIFEST.md").split("\n"), (PROP / "MANIFEST.md").read_text(encoding="utf-8").split("\n")
chg_final = (PROP / "CHANGELOG.md").read_text(encoding="utf-8").split("\n")
new_rows = [l for l in chg_final if l.startswith("| 2026-12-26 |")]
assert len(new_rows) == 6, len(new_rows)


def changelog(k):
    return "\n".join(l for l in chg_final if l not in new_rows[k:])


def manifest(stage):
    L = list(man_base)
    L[L.index(one(L, "> **Version:** 1.0 · **Date:**"))] = one(man_final, "> **Version:** 1.0 · **Date:**")
    L[L.index(one(L, "| PROTOTYPING_PLAYBOOK | 1.0 |"))] = one(man_final, "| PROTOTYPING_PLAYBOOK | 1.1 |")
    if stage >= 2:
        L.insert(L.index(one(L, "| BUG_FIX_PLAYBOOK | 1.2 |")), one(man_final, "| BENCHMARKING_PLAYBOOK | 1.0 |"))
    return "\n".join(L)


def commit(subject, paths):
    lint = subprocess.run([PY, "lints/run_all.py"], cwd=REPO, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if lint.returncode != 0 or "RESULT: PASS" not in lint.stdout:
        sys.exit("STOP before commit '%s': lints failed\n%s" % (subject, lint.stdout[-2000:]))
    sh("git", "add", "--", *paths)
    extra = [l for l in sh("git", "status", "--porcelain").split("\n") if l and l[1] != " "]
    if extra:
        sys.exit("STOP before commit '%s': paths outside the plan are dirty: %s" % (subject, extra))
    sh("git", "commit", "--quiet", "-m", subject)
    print("%s  %s  (lints PASS, %d paths)" % (sh("git", "rev-parse", "--short", "HEAD"), subject, len(paths)))


# 1. PROTOTYPING_PLAYBOOK v1.1 with its support assets and the archive of v1.0
arch = "_ARCHIVE/PROTOTYPING_PLAYBOOK_v1_0.md"
write(arch, blob("03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md"))
paths = copy("03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md") + copy("_PROTOTYPING/") + [arch, "MANIFEST.md", "CHANGELOG.md"]
write("MANIFEST.md", manifest(1)); write("CHANGELOG.md", changelog(2))
sh("git", "add", "--", arch)
if sh("git", "rev-parse", ":" + arch) != sh("git", "rev-parse", BASE + ":03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md"):
    sys.exit("STOP: staged archive blob differs from the BASE blob")
commit("docs(PROTOTYPING_PLAYBOOK): v1.1 - pointers to the prototyping templates and worked example, installed under _PROTOTYPING [IN-2026-12-26-02]", paths)

# 2. BENCHMARKING_PLAYBOOK v1.0
paths = copy("03_BUILD_METHODOLOGY/BENCHMARKING_PLAYBOOK.md") + ["MANIFEST.md", "CHANGELOG.md"]
write("MANIFEST.md", manifest(2)); write("CHANGELOG.md", changelog(3))
commit("docs(BENCHMARKING_PLAYBOOK): v1.0 - new doc entering Hub, promoted from draft under the Director's adoption decisions [IN-2026-12-26-03]", paths)

# 3. stark-bench v0.2
paths = copy("_SKILLS/stark-bench/") + ["CHANGELOG.md"]
write("CHANGELOG.md", changelog(4))
commit("docs(stark-bench): v0.2 - skill reconciled to BENCHMARKING_PLAYBOOK, one unpacked master [IN-2026-12-26-04]", paths)

# 4. benchmarking example
paths = copy("_BENCHMARKING/") + ["CHANGELOG.md"]
write("CHANGELOG.md", changelog(5))
commit("docs(BENCHMARKING): CR-BENCH-03 sanitized example under _BENCHMARKING [IN-2026-12-26-05]", paths)

# 5. recipe
paths = copy("_RECIPES/") + ["CHANGELOG.md"]
write("CHANGELOG.md", changelog(6))
commit("docs(RECIPES): doc-sync operator recipe, as received [IN-2026-12-26-01]", paths)

# 6. MANIFEST derived fields
write("MANIFEST.md", "\n".join(man_final))
commit("docs(MANIFEST): recompute derived fields [%s]" % RUN, ["MANIFEST.md"])

for f in ("MANIFEST.md", "CHANGELOG.md"):
    if sh("git", "rev-parse", "HEAD:" + f) != sh("git", "hash-object", "--no-filters", PROP / f):
        sys.exit("STOP: final %s differs from PROPOSED" % f)
print("CONTENT_SHA", sh("git", "rev-parse", "HEAD"))
