"""Isolated synthetic smoke test for stark-bench v0.2. No real model, no real repo.
usage: python -I smoke.py <proposed skill dir> <empty work dir>"""
import json, os, shutil, subprocess, sys
from pathlib import Path

SKILL, WORK = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
PY = sys.executable
results = []


def run(cwd, *args):
    p = subprocess.run([PY, "-I", *map(str, args)], cwd=cwd, capture_output=True,
                       text=True, encoding="utf-8", errors="replace",
                       env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
    return p.returncode, (p.stdout + p.stderr)


def check(name, ok, out=""):
    results.append((name, ok))
    print("%s  %s" % ("PASS" if ok else "FAIL", name))
    if not ok:
        print("      " + out.strip().replace("\n", "\n      ")[:900])


def git(cwd, *a):
    subprocess.run(["git", *a], cwd=cwd, check=True, capture_output=True)


# --- synthetic specimen and a private copy of the skill
assert not any((p / ".git").exists() for p in [WORK, *WORK.parents]), "work dir is inside a repo"
spec = WORK / "src" / "spec-alpha"
spec.mkdir(parents=True)
(spec / "app.py").write_text("def add(a, b):\n    return a + b\n", encoding="utf-8")
git(spec, "init", "-q"); git(spec, "add", ".");
git(spec, "-c", "user.name=smoke", "-c", "user.email=smoke@example.invalid", "commit", "-q", "-m", "synthetic")
commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=spec, capture_output=True, text=True).stdout.strip()
skill = WORK / "skill"
shutil.copytree(SKILL, skill)
cfgdir = WORK / "cfg"; cfgdir.mkdir()
bench_py = skill / "scripts" / "bench.py"


def cfg(**over):
    c = {"campaign": "SMK-BENCH-01", "title": "synthetic smoke", "task_type": "report",
         "root": str(WORK / "benches" / "SMK-BENCH-01"), "task_template": "TASK_REVIEW.md",
         "runs_per_contestant": 3, "baseline": "ALPHA_HIGH", "waivers": [],
         "specimens": [{"name": "spec-alpha", "tag": "SA", "source": str(spec), "commit": commit}],
         "contestants": [{"id": "ALPHA_HIGH", "tool": "tool-a", "effort": "high"},
                         {"id": "BETA_1.0_MAX", "tool": "tool-b", "effort": "NOT SHOWN BY TOOL"}],
         "forbidden_tracked": ["CODE_REVIEW.md"], "identity_words": ["Vendorium"],
         "similarity_flag": 0.30}
    c.update(over)
    for k in [k for k, v in c.items() if v is None]:
        del c[k]
    return c


def init_with(name, c):
    f = cfgdir / (name + ".json")
    f.write_text(json.dumps(c, indent=2), encoding="utf-8")
    return run(skill, bench_py, "init", f)


# --- 1. the shipped template must refuse to run (placeholders)
rc, out = run(skill, bench_py, "init", skill / "templates" / "bench.json")
check("template config with placeholders is refused", rc == 2 and "placeholders" in out, out)

# --- 2. config law checks
for name, over, needle in [
    ("campaign id not <TASK>-BENCH-<NN> is refused", {"campaign": "SmokeBench3", "root": str(WORK / "benches" / "SmokeBench3")}, "<TASK>-BENCH-<NN>"),
    ("root that does not carry the campaign id is refused", {"root": str(WORK / "benches" / "other")}, "carry the campaign id"),
    ("root inside a repository is refused", {"root": str(spec / "SMK-BENCH-01")}, "outside every working repository"),
    ("one run without a Law 4 waiver is refused", {"runs_per_contestant": 1}, "Law 4"),
    ("no baseline and no Law 3 waiver is refused", {"baseline": None}, "Law 3"),
    ("contestant without effort is refused", {"contestants": [{"id": "ALPHA_HIGH", "tool": "t", "effort": ""}]}, "effort"),
    ("lowercase contestant id is refused", {"contestants": [{"id": "alpha_high", "tool": "t", "effort": "high"}], "baseline": None, "waivers": [{"law": 3, "by": "Operator", "date": "2026-01-01", "reason": "x"}]}, "uppercase"),
    ("waiver without a reason is refused", {"waivers": [{"law": 4, "by": "Operator", "date": "2026-01-01", "reason": ""}]}, "needs 'by'"),
    ("build-type task is refused", {"task_type": "build"}, "report-type"),
    ("missing similarity threshold is refused", {"similarity_flag": None}, "similarity_flag"),
]:
    rc, out = init_with("neg", cfg(**over))
    check(name, rc == 2 and needle in out and not (WORK / "benches").exists(), out)

# --- 3. waived single-run bench is accepted and prints the limitation
c1 = cfg(campaign="SMK-BENCH-02", root=str(WORK / "benches" / "SMK-BENCH-02"), runs_per_contestant=1,
         baseline=None, waivers=[{"law": 3, "by": "Operator", "date": "2026-01-01", "reason": "review task"},
                                 {"law": 4, "by": "Operator", "date": "2026-01-01", "reason": "budget"}])
rc, out = init_with("waived", c1)
check("waived one-run bench is created and prints both limitations",
      rc == 0 and out.count("LIMITATION: Law") == 2 and "Runs per contestant: 1" in out, out)

# --- 4. default three-run bench
rc, out = init_with("main", cfg())
root = WORK / "benches" / "SMK-BENCH-01"
check("three-run bench is created; effort gap is printed",
      rc == 0 and "Runs per contestant: 3" in out and "GAP: effort for BETA_1.0_MAX" in out, out)
man = json.loads((root / "00_CONTROL" / "MANIFEST.json").read_text(encoding="utf-8"))
check("manifest records runs, baseline, waivers, effort and task hash",
      man["runs_per_contestant"] == 3 and man["baseline"] == "ALPHA_HIGH" and man["waivers"] == []
      and man["contestants"][1]["effort"] == "NOT SHOWN BY TOOL" and len(man["task_template_sha256"]) == 64)
B = root / "bench.py"

rc, out = run(root, B, "start", "ALPHA_HIGH")
check("start without a usage reading is refused", rc != 0 and "usage-before" in out, out)
rc, out = run(root, B, "start", "ALPHA_HIGH", "--usage-before", "NOT AVAILABLE")
check("NOT AVAILABLE without a reason is refused", rc == 2 and "without a reason" in out, out)
rc, out = run(root, B, "start", "BETA_1.0_MAX", "--usage-before", "meter 50%")
check("challenger before the baseline is refused (Law 3)", rc == 2 and "baseline first" in out, out)

SENT = "This sentence is a long line of ordinary prose that only report number %d would ever write down."


def write_report(cid, n, body):
    d = root / "02_RUNS" / cid / ("R%d" % n) / "REPORTS"
    (d / "spec-alpha_REVIEW.md").write_text(body, encoding="utf-8")


def body(seed, extra=""):
    lines = ["# Review %d" % seed, ""] + [SENT % (seed * 100 + i) + " token%d" % (seed * 7 + i) for i in range(40)]
    return "\n".join(lines) + "\n" + extra


def one_run(cid, n, text, usage="meter 90% to 88%", ver="tool 1.2.3"):
    rc, out = run(root, B, "start", cid, "--usage-before", "meter 90%")
    if rc != 0:
        return rc, out
    write_report(cid, n, text)
    return run(root, B, "done", cid, "--usage-after", usage, "--tool-version", ver)


rc, out = one_run("ALPHA_HIGH", 1, body(1))
check("baseline run R1 collected clean", rc == 0 and "RESULT: CLEAN (ALPHA_HIGH R1)" in out, out)
check("run folder is per contestant and per run", (root / "02_RUNS" / "ALPHA_HIGH" / "R1" / "TASK_1.md").exists()
      and (root / "03_RAW_REPORTS" / "SA" / "ALPHA_HIGH__R1.md").exists())
rc, out = run(root, B, "start", "ALPHA_HIGH", "--usage-before", "meter 88%")
rc2, out2 = run(root, B, "start", "ALPHA_HIGH", "--usage-before", "meter 88%")
check("a second start while a run is open is refused", rc == 0 and rc2 == 2 and "still open" in out2, out2)
rc, out = run(root, B, "done", "ALPHA_HIGH", "--usage-after", "meter 86%")
check("done without a tool version is refused", rc != 0 and "tool-version" in out, out)
# R2: the model edits the specimen and writes a tiny report
(root / "02_RUNS" / "ALPHA_HIGH" / "R2" / "spec-alpha" / "app.py").write_text("tampered\n", encoding="utf-8")
write_report("ALPHA_HIGH", 2, "short")
rc, out = run(root, B, "done", "ALPHA_HIGH", "--usage-after", "NOT AVAILABLE: plan has no meter", "--tool-version", "tool 1.2.3")
check("changed specimen and tiny report are flagged; usage gap recorded; embargo printed",
      "NEEDS ATTENTION" in out and "changed the specimen" in out and "only 5 bytes" in out
      and "GAP recorded" in out and "Do NOT send anything from 00_CONTROL" in out, out)
rc, out = run(root, B, "start", "ALPHA_HIGH", "--redo", "--run", "2", "--usage-before", "meter 86%")
check("redo voids the run and keeps the evidence", rc == 0 and "voided and kept" in out
      and any((root / "02_RUNS" / "_VOID").iterdir()) and any((root / "03_RAW_REPORTS" / "_VOID").iterdir()), out)
write_report("ALPHA_HIGH", 2, body(2))
rc, out = run(root, B, "done", "ALPHA_HIGH", "--usage-after", "meter 84%", "--tool-version", "tool 1.2.3")
check("redone R2 collected clean", "RESULT: CLEAN (ALPHA_HIGH R2)" in out, out)
# R3 overlaps R1 heavily but shares no prose sentence: same headings / code quotes only
overlap = "\n".join(["# Review 1", ""] + ["`src/app.py:%d` `return a + b`" % i for i in range(60)]) + "\n"
write_overlap_a = body(3) + overlap
rc, out = one_run("ALPHA_HIGH", 3, write_overlap_a)
check("ALPHA R3 collected", "ALPHA_HIGH R3" in out, out)
rc, out = run(root, B, "start", "ALPHA_HIGH", "--usage-before", "x")
check("a fourth run is refused", rc == 2 and "already has its 3 run(s)" in out, out)

rc, out = one_run("BETA_1.0_MAX", 1, body(4) + overlap)
check("overlap without shared prose is flagged for the Operator, not as a copy",
      "NEEDS ATTENTION" in out and "no shared long prose line" in out and "Operator rules" in out, out)
# R2 copies a prose sentence from ALPHA R1 -> leak
rc, out = one_run("BETA_1.0_MAX", 2, body(1))
check("byte-identical report is flagged as void-and-redo", "byte-identical" in out, out)
rc, out = run(root, B, "start", "BETA_1.0_MAX", "--redo", "--usage-before", "meter 40%")
write_report("BETA_1.0_MAX", 2, body(5))
rc, out = run(root, B, "done", "BETA_1.0_MAX", "--usage-after", "meter 39%", "--tool-version", "tool-b 9")
check("BETA R2 redone clean", "RESULT: CLEAN (BETA_1.0_MAX R2)" in out, out)

rc, out = run(root, B, "status")
check("status shows runs, missing reports and no freeze", "R3:-" in out and "Reports missing: 1" in out and "Scoreboards frozen: none" in out, out)
rc, out = run(root, B, "blind")
check("blind is refused while reports are missing or flags are open", rc == 2 and "check did not pass" in out, out)
signed = body(6) + "\nReviewed by Vendorium model, signing off with one more long sentence of ordinary prose words.\n"
rc, out = one_run("BETA_1.0_MAX", 3, signed)
rc, out = run(root, B, "check")
check("check: nothing missing, one open overlap flag, not ready", "Reports missing: 0" in out and "Similarity flags open: 1" in out and "NOT READY" in out, out)
rc, out = run(root, B, "rule", "SA", "ALPHA_HIGH__R1", "ALPHA_HIGH__R2", "accepted")
check("ruling on an unflagged pair is refused", rc == 2 and "not flagged" in out, out)
rc, out = run(root, B, "rule", "SA", "ALPHA_HIGH__R3", "BETA_1.0_MAX__R1", "Accepted as shared code quotes. Operator, synthetic.")
rc2, out2 = run(root, B, "check")
check("Operator ruling clears the overlap flag; ready to blind", rc == 0 and "Similarity flags ruled: 1" in out2 and "READY TO BLIND" in out2, out + out2)

rc, out = run(root, B, "reveal", "--confirm")
check("reveal before blinding is refused", rc == 2 and "nothing is blinded" in out, out)
rc, out = run(root, B, "freeze", "--stream", "1", "--scorecard", "06_RESULTS/x.json", "--scorer-model", "m")
check("freeze before blinding is refused", rc == 2, out)
rc, out = run(root, B, "blind")
blind = sorted(p.name for p in (root / "04_BLIND" / "SA").glob("*.md"))
key = json.loads((root / "05_SEALED" / "KEY.json").read_text(encoding="utf-8"))["key"]["SA"]
check("blind: six lettered files, key holds contestant and run, name warning, embargo",
      rc == 0 and blind == ["SA-%s.md" % c for c in "ABCDEF"] and all("run" in v for v in key.values())
      and "NAME WARNINGS" in out and "vendorium" in out and "Do NOT send anything from 00_CONTROL" in out, out)
check("no lettered file name carries a contestant id or run number", not any("ALPHA" in n or "BETA" in n or "R1" in n for n in blind))
rc, out = run(root, B, "start", "ALPHA_HIGH", "--redo", "--run", "1", "--usage-before", "x")
check("no run may start after blinding, and nothing is voided", rc == 2 and (root / "02_RUNS" / "ALPHA_HIGH" / "R1").exists(), out)
rc, out = run(root, B, "reveal", "--confirm")
check("reveal with no frozen scoreboard is refused", rc == 2 and "both scoreboards are frozen" in out, out)
(root / "06_RESULTS" / "SCORECARD_S1.json").write_text('{"SA-A": 80}', encoding="utf-8")
(root / "06_RESULTS" / "SCORECARD_S2.json").write_text('{"SA-A": 82}', encoding="utf-8")
rc, out = run(root, B, "freeze", "--stream", "1", "--scorecard", str(cfgdir / "main.json"), "--scorer-model", "m")
check("a scorecard outside 06_RESULTS is refused", rc == 2, out)
rc, out = run(root, B, "freeze", "--stream", "1", "--scorecard", "06_RESULTS/SCORECARD_S1.json", "--scorer-model", "scorer-x")
check("stream 1 frozen with a hash", rc == 0 and "sha256:" in out and "Still to freeze before reveal: stream 2" in out, out)
rc, out = run(root, B, "freeze", "--stream", "1", "--scorecard", "06_RESULTS/SCORECARD_S1.json", "--scorer-model", "scorer-x")
check("a frozen stream cannot be frozen again without a stated correction", rc == 2 and "correction" in out, out)
rc, out = run(root, B, "reveal", "--confirm")
check("reveal with one frozen scoreboard is refused", rc == 2 and "stream 2" in out, out)
rc, out = run(root, B, "freeze", "--stream", "2", "--scorecard", "06_RESULTS/SCORECARD_S2.json", "--scorer-model", "scorer-y")
check("stream 2 frozen; reveal allowed", rc == 0 and "Both scoreboards are frozen" in out, out)
rc, out = run(root, B, "reveal")
check("reveal still needs --confirm", rc == 2, out)
rc, out = run(root, B, "reveal", "--confirm")
check("reveal prints letters with contestant and run, then releases the run log",
      rc == 0 and out.count(" = ") == 6 and " R" in out and "Now, and only now" in out, out)
rc, out = run(root, B, "freeze", "--stream", "1", "--scorecard", "06_RESULTS/SCORECARD_S1.json", "--scorer-model", "scorer-x", "--correction", "arithmetic slip")
fz = json.loads((root / "00_CONTROL" / "FREEZE.json").read_text(encoding="utf-8"))
check("a correction is a new version with a reason", rc == 0 and [r["version"] for r in fz if r["stream"] == 1] == [1, 2] and fz[-1]["reason"] == "arithmetic slip", out)
log = (root / "00_CONTROL" / "RUN_LOG.md").read_text(encoding="utf-8")
check("run log carries usage before and after, tool version, rulings, freezes and the embargo line",
      all(x in log for x in ("usage_before", "usage_after", "tool_version", "| ruling |", "| freeze |", "only after the freeze")))
src_clean = subprocess.run(["git", "status", "--porcelain"], cwd=spec, capture_output=True, text=True).stdout.strip() == ""
check("the source repository was never modified", src_clean)

# --- 5. override path on the waived bench
root2 = WORK / "benches" / "SMK-BENCH-02"
B2 = root2 / "bench.py"
for cid, seed in (("ALPHA_HIGH", 11), ("BETA_1.0_MAX", 12)):
    run(root2, B2, "start", cid, "--usage-before", "m")
    (root2 / "02_RUNS" / cid / "R1" / "REPORTS" / "spec-alpha_REVIEW.md").write_text(body(seed), encoding="utf-8")
    run(root2, B2, "done", cid, "--usage-after", "m", "--tool-version", "v")
# a leak that is not a byte copy: BETA redoes its run with three of ALPHA's sentences inside
leak = body(12) + "\n".join(body(11).split("\n")[2:5]) + "\n" + "\n".join("`a.py:%d` `x`" % i for i in range(40)) + "\n"
run(root2, B2, "start", "BETA_1.0_MAX", "--redo", "--usage-before", "m")
(root2 / "02_RUNS" / "BETA_1.0_MAX" / "R1" / "REPORTS" / "spec-alpha_REVIEW.md").write_text(
    "\n".join(body(11).split("\n")[:30]) + "\n" + body(12), encoding="utf-8")
rc, out = run(root2, B2, "done", "BETA_1.0_MAX", "--usage-after", "m", "--tool-version", "v")
check("shared prose sentences in a non-identical report are flagged as a leak",
      "long prose line(s)" in out and "void and redo both" in out, out)
rc, out = run(root2, B2, "rule", "SA", "ALPHA_HIGH__R1", "BETA_1.0_MAX__R1", "accept")
check("a leak cannot be ruled clear", rc == 2 and "cannot be ruled clear" in out, out)
run(root2, B2, "start", "BETA_1.0_MAX", "--redo", "--usage-before", "m")
(root2 / "02_RUNS" / "BETA_1.0_MAX" / "R1" / "REPORTS" / "spec-alpha_REVIEW.md").write_text(body(12), encoding="utf-8")
run(root2, B2, "done", "BETA_1.0_MAX", "--usage-after", "m", "--tool-version", "v")
rc, out = run(root2, B2, "blind")
rc2, out2 = run(root2, B2, "reveal", "--confirm", "--override", "single referee, synthetic")
ev = (root2 / "00_CONTROL" / "EVENTS.jsonl").read_text(encoding="utf-8")
check("waived bench: no baseline order, blind works, reveal override is logged",
      rc == 0 and rc2 == 0 and "OVERRIDE recorded" in out2 and '"override"' in ev, out + out2)

bad = [n for n, ok in results if not ok]
print("\nSMOKE RESULT: %d passed, %d failed" % (len(results) - len(bad), len(bad)))
sys.exit(1 if bad else 0)
