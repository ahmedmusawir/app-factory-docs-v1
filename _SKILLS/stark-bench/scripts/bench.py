#!/usr/bin/env python3
"""stark-bench v0.2 - isolation, harvest, blinding and freeze records for model benchmarks.

Standard library only. Works on Windows, macOS and Linux. Needs git on PATH.
The law is BENCHMARKING_PLAYBOOK.md. This script holds the commands.

First use (from the skill folder, with your own filled-in copy of the config):
    python scripts/bench.py init <path to your bench.json>

After that, from the bench root:
    python bench.py status
    python bench.py start  <CONTESTANT> --usage-before "meter reading"
    python bench.py done   <CONTESTANT> --usage-after "meter reading" --tool-version "x.y"
    python bench.py note   <CONTESTANT> "free text"
    python bench.py check
    python bench.py rule   <TAG> <REPORT_A> <REPORT_B> "the Operator's ruling"
    python bench.py blind
    python bench.py freeze --stream 1 --scorecard 06_RESULTS/<file> --scorer-model "model"
    python bench.py reveal --confirm
"""
import argparse
import datetime
import difflib
import fnmatch
import hashlib
import itertools
import json
import platform
import re
import secrets
import shutil
import subprocess
import sys
from pathlib import Path

VERSION = "0.2"
CONTROL, SPEC, RUNS, RAW, BLIND, SEALED, RESULTS = (
    "00_CONTROL", "01_SPECIMENS", "02_RUNS", "03_RAW_REPORTS",
    "04_BLIND", "05_SEALED", "06_RESULTS")
KICKOFF_FIRST = "Read {task} in this folder and carry it out exactly."
KICKOFF_NEXT = ("Now read {task} in this folder and carry it out exactly. "
                "Treat it as a separate, independent review.")
SCRIPTED_REPLY = ("Proceed using the task file. Make a reasonable decision "
                  "and note it in the report.")
NOT_IDENTITY = {"HIGH", "MAX", "MEDIUM", "LOW", "PRO", "FLASH", "MINI", "FAST"}
DEFAULT_RUNS = 3                       # Law 4: three runs minimum
CAMPAIGN_RE = re.compile(r"^[A-Z][A-Z0-9]*-BENCH-[0-9]{2}$")
CONTESTANT_RE = re.compile(r"^[A-Z0-9][A-Z0-9._]*$")
PLACEHOLDER_RE = re.compile(r"<[^<>]+>")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
NOT_AVAILABLE = "NOT AVAILABLE"
# A "long prose line" for the independence test: a sentence, not a code quote,
# a path, a heading or a table row.
PROSE_MIN_CHARS, PROSE_MIN_WORDS = 80, 8
EMBARGO = ("Do NOT send anything from %s to the referee before the freeze, and do not "
           "paste 'status', 'done' or 'check' output to the referee. Sizes and hashes "
           "beside names break blindness." % CONTROL)


def die(msg):
    print("STOP: " + msg)
    sys.exit(2)


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def stamp():
    return datetime.datetime.now().strftime("%Y%m%d_%H%M%S")


def here():
    return Path(__file__).resolve().parent


def git(*args, cwd=None, check=True):
    p = subprocess.run(["git", "-c", "core.longpaths=true", *args], cwd=cwd,
                       capture_output=True, text=True, encoding="utf-8",
                       errors="replace")
    if check and p.returncode != 0:
        die("git %s failed in %s\n%s" % (" ".join(args), cwd, p.stderr.strip()))
    return p.stdout.strip()


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read_lines(path):
    return Path(path).read_text(encoding="utf-8", errors="ignore").splitlines()


def similarity(a, b):
    return difflib.SequenceMatcher(None, read_lines(a), read_lines(b),
                                   autojunk=False).ratio()


def prose_lines(path):
    out, fenced = set(), False
    for raw in read_lines(path):
        line = " ".join(raw.split())
        if line.startswith("```") or line.startswith("~~~"):
            fenced = not fenced
            continue
        if fenced or raw.startswith(("    ", "\t")) or line.startswith(("|", ">", "#")):
            continue
        words = re.sub(r"`[^`]*`", " ", line)       # code quotes do not count
        if len(" ".join(words.split())) >= PROSE_MIN_CHARS and len(words.split()) >= PROSE_MIN_WORDS:
            out.add(line)
    return out


def shared_prose(a, b):
    return len(prose_lines(a) & prose_lines(b))


def label(i):
    """0 -> A, 25 -> Z, 26 -> AA. Three runs can mean more than 26 reports."""
    s, i = "", i + 1
    while i:
        i, r = divmod(i - 1, 26)
        s = chr(65 + r) + s
    return s


def reading(text, flag):
    """A usage reading is required. If none can be taken it is a recorded GAP."""
    text = (text or "").strip()
    if not text:
        die("%s is required. Give the meter reading, or \"%s: <why>\"." % (flag, NOT_AVAILABLE))
    if text.upper().startswith(NOT_AVAILABLE) and not text[len(NOT_AVAILABLE):].strip(" :.-"):
        die("%s says %s without a reason. Write \"%s: <why>\"." % (flag, NOT_AVAILABLE, NOT_AVAILABLE))
    return text


def is_gap(text):
    return str(text).upper().startswith("NOT ")


# ---------------------------------------------------------------- bench state
class Bench:
    def __init__(self, root):
        self.root = Path(root)
        self.control = self.root / CONTROL
        cfg_file = self.control / "bench.json"
        if not cfg_file.exists():
            die("no bench found here. Run this from the bench root, "
                "or run 'init' first.")
        self.cfg = json.loads(cfg_file.read_text(encoding="utf-8"))
        self.specimens = self.cfg["specimens"]
        self.contestants = {c["id"]: c for c in self.cfg["contestants"]}
        self.runs = int(self.cfg.get("runs_per_contestant", DEFAULT_RUNS))

    def log(self, event, **data):
        rec = {"time": now(), "event": event, **data}
        with open(self.control / "EVENTS.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps(rec) + "\n")
        self.render_log()

    def events(self):
        f = self.control / "EVENTS.jsonl"
        if not f.exists():
            return []
        return [json.loads(x) for x in f.read_text(encoding="utf-8").splitlines() if x.strip()]

    def render_log(self):
        rows = ["# RUN LOG - %s" % self.cfg["campaign"], "",
                "Written by bench.py. Do not edit by hand. Use `bench.py note`.", "",
                "This file lists sizes and hashes beside real names. It goes to the "
                "referee only after the freeze.", "",
                "| Time | Event | Contestant | Run | Detail |", "|---|---|---|---|---|"]
        for e in self.events():
            detail = e.get("detail", "")
            if isinstance(detail, (dict, list)):
                detail = json.dumps(detail)
            run = e.get("run", "")
            rows.append("| %s | %s | %s | %s | %s |" % (
                e["time"], e["event"], e.get("contestant", ""),
                ("R%s" % run) if run else "",
                str(detail).replace("|", "/")[:400]))
        (self.control / "RUN_LOG.md").write_text("\n".join(rows) + "\n", encoding="utf-8")

    def need(self, cid):
        if cid not in self.contestants:
            die("unknown contestant '%s'. Known: %s" % (cid, ", ".join(self.contestants)))
        return self.contestants[cid]

    def report_name(self, spec):
        return "%s_REVIEW.md" % spec["name"]

    def run_dir(self, cid, n):
        return self.root / RUNS / cid / ("R%d" % n)

    def raw_path(self, spec, cid, n):
        return self.root / RAW / spec["tag"] / ("%s__R%d.md" % (cid, n))

    def run_numbers(self, cid):
        d = self.root / RUNS / cid
        if not d.exists():
            return []
        return sorted(int(p.name[1:]) for p in d.iterdir()
                      if p.is_dir() and re.fullmatch(r"R\d+", p.name))

    def run_state(self, cid, n):
        state = None
        for e in self.events():
            if e.get("contestant") == cid and e.get("run") == n and e["event"] in ("start", "done", "void"):
                state = e["event"]
        return state

    def collected(self, cid, n):
        return all(self.raw_path(s, cid, n).exists() for s in self.specimens)

    def blinded(self):
        return (self.root / SEALED / "KEY.json").exists()

    def freezes(self):
        f = self.control / "FREEZE.json"
        return json.loads(f.read_text(encoding="utf-8")) if f.exists() else []


def clone_at(source, dest, commit):
    git("clone", "--quiet", "--no-hardlinks", str(source), str(dest))
    git("checkout", "--quiet", "--detach", commit, cwd=dest)
    git("remote", "remove", "origin", cwd=dest)


# --------------------------------------------------------------------- config
def placeholders(obj, path=""):
    found = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            found += placeholders(v, "%s/%s" % (path, k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            found += placeholders(v, "%s[%d]" % (path, i))
    elif isinstance(obj, str) and PLACEHOLDER_RE.search(obj):
        found.append(path)
    return found


def waiver_for(cfg, law):
    for w in cfg.get("waivers", []):
        if w.get("law") == law:
            return w
    return None


def inside_repo(path):
    for p in [path, *path.parents]:
        if (p / ".git").exists():
            return p
    return None


def validate(cfg, cfg_path):
    """Every rule here is a playbook rule. Nothing is created until all pass."""
    left = placeholders(cfg)
    if left:
        die("the config still has placeholders in:\n  %s\nFill in your own copy. "
            "Real paths stay in your local config, never in the skill folder."
            % "\n  ".join(left[:20]))
    for k in ("campaign", "root", "task_template", "specimens", "contestants", "similarity_flag"):
        if k not in cfg:
            die("config is missing '%s'." % k)
    if not CAMPAIGN_RE.match(cfg["campaign"]):
        die("campaign id '%s' is not <TASK>-BENCH-<NN>, for example CR-BENCH-04." % cfg["campaign"])
    if cfg.get("task_type", "report") != "report":
        die("this version runs report-type tasks only. A build-type campaign waits "
            "for its own playbook section and instrument.")
    root = Path(cfg["root"])
    if not root.is_absolute():
        die("root must be an absolute path: %s" % root)
    if root.name != cfg["campaign"]:
        die("the bench folder must carry the campaign id. Root ends in '%s', "
            "campaign is '%s'." % (root.name, cfg["campaign"]))
    repo = inside_repo(root)
    if repo:
        die("the bench must live outside every working repository. %s is inside the "
            "repository at %s." % (root, repo))
    if (root / CONTROL / "bench.json").exists():
        die("a bench already exists at %s. Pick a new campaign id and root." % root)
    # the task template sits beside your config, or in the skill's templates folder
    template = cfg_path.parent / cfg["task_template"]
    if not template.exists():
        template = here().parent / "templates" / cfg["task_template"]
    if not template.exists():
        die("task template '%s' not found beside the config or in the skill's "
            "templates folder." % cfg["task_template"])
    try:
        flag = float(cfg["similarity_flag"])
    except (TypeError, ValueError):
        flag = 0
    if not 0 < flag <= 1:
        die("similarity_flag must be a number above 0 and at most 1. It is set "
            "before any report exists.")

    ids = [c.get("id", "") for c in cfg["contestants"]]
    if not ids:
        die("no contestants in config.")
    if len(ids) != len(set(ids)):
        die("duplicate contestant id in config.")
    for c in cfg["contestants"]:
        if not CONTESTANT_RE.match(c.get("id", "")):
            die("contestant id '%s' must be model plus setting, uppercase with "
                "underscores, for example GLM_5.4_HIGH." % c.get("id", ""))
        for k in ("tool", "effort"):
            if not str(c.get(k, "")).strip():
                die("contestant %s has no '%s'. Record the effort setting for every "
                    "contestant. If the tool does not show it, write "
                    "\"NOT SHOWN BY TOOL\" and it is reported as a gap." % (c["id"], k))

    for w in cfg.get("waivers", []):
        if not (isinstance(w.get("law"), int) and 1 <= w["law"] <= 11):
            die("a waiver must name one law by number, 1 to 11: %s" % json.dumps(w))
        if not DATE_RE.match(str(w.get("date", ""))) or not str(w.get("by", "")).strip() \
                or not str(w.get("reason", "")).strip():
            die("waiver of Law %d needs 'by', 'date' (YYYY-MM-DD) and 'reason'. A waiver "
                "is written by the Operator before the first run." % w["law"])
    runs = cfg.get("runs_per_contestant", DEFAULT_RUNS)
    if not isinstance(runs, int) or runs < 1:
        die("runs_per_contestant must be a whole number, 1 or more.")
    if runs < DEFAULT_RUNS and not waiver_for(cfg, 4):
        die("Law 4: three runs per contestant is the default. %d run(s) needs a "
            "written Law 4 waiver in 'waivers'." % runs)
    base = cfg.get("baseline")
    if base and base not in ids:
        die("baseline '%s' is not one of the contestants." % base)
    if not base and not waiver_for(cfg, 3):
        die("Law 3: name a 'baseline' contestant that runs first, or record a "
            "written Law 3 waiver in 'waivers'.")

    tags = [s.get("tag", "") for s in cfg["specimens"]]
    names = [s.get("name", "") for s in cfg["specimens"]]
    if not tags or len(tags) != len(set(tags)) or len(names) != len(set(names)):
        die("each specimen needs its own name and its own tag.")
    return root, template, ids, runs


# ----------------------------------------------------------------------- init
def cmd_init(args):
    cfg_path = Path(args.config).resolve()
    if not cfg_path.exists():
        die("config not found: %s" % cfg_path)
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    root, template, ids, runs = validate(cfg, cfg_path)

    # validate every specimen BEFORE creating anything
    manifest_specs = []
    for s in cfg["specimens"]:
        src = Path(s["source"])
        if not (src / ".git").exists():
            die("specimen source is not a git repo: %s" % src)
        full = git("rev-parse", "--verify", s["commit"] + "^{commit}", cwd=src)
        tracked = git("ls-tree", "-r", "--name-only", full, cwd=src).splitlines()
        hits = sorted({t for t in tracked for pat in cfg.get("forbidden_tracked", [])
                       if fnmatch.fnmatch(t, pat)})
        if hits:
            die("specimen %s has earlier review output committed at the pinned "
                "commit:\n  %s\nA contestant would see it. Tell the Operator before "
                "going further." % (s["name"], "\n  ".join(hits[:20])))
        dirty = [x for x in git("status", "--porcelain", cwd=src).splitlines() if x.strip()]
        manifest_specs.append({"name": s["name"], "tag": s["tag"], "commit": full,
                               "tracked_files": len(tracked),
                               "source_uncommitted_items": len(dirty)})

    for d in (CONTROL, SPEC, RUNS, RAW, BLIND, SEALED, RESULTS):
        (root / d).mkdir(parents=True, exist_ok=True)
    shutil.copyfile(cfg_path, root / CONTROL / "bench.json")
    shutil.copyfile(template, root / CONTROL / "TASK_TEMPLATE.md")
    shutil.copyfile(Path(__file__).resolve(), root / "bench.py")
    for s, m in zip(cfg["specimens"], manifest_specs):
        clone_at(s["source"], root / SPEC / s["name"], m["commit"])

    manifest = {"campaign": cfg["campaign"], "created": now(),
                "bench_py_version": VERSION,
                "task_template_sha256": sha256(root / CONTROL / "TASK_TEMPLATE.md"),
                "git": git("--version"), "python": platform.python_version(),
                "platform": platform.platform(), "specimens": manifest_specs,
                "runs_per_contestant": runs, "baseline": cfg.get("baseline", ""),
                "waivers": cfg.get("waivers", []),
                "similarity_flag": cfg["similarity_flag"],
                "contestants": [{"id": c["id"], "tool": c["tool"], "effort": c["effort"]}
                                for c in cfg["contestants"]]}
    (root / CONTROL / "MANIFEST.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    b = Bench(root)
    b.log("init", detail={"specimens": {m["tag"]: m["commit"][:12] for m in manifest_specs},
                          "runs_per_contestant": runs,
                          "waived_laws": [w["law"] for w in cfg.get("waivers", [])]})

    print("Bench created: %s" % root)
    print("")
    print(root.name + "/")
    print("|-- bench.py            <- run every later command from here")
    print("|-- %s/        <- config, frozen task, manifest, run log" % CONTROL)
    print("|-- %s/      <- pristine copies, no model ever works here" % SPEC)
    for m in manifest_specs:
        print("|   |-- %s/   (commit %s, %d files)" % (m["name"], m["commit"][:12], m["tracked_files"]))
    print("|-- %s/           <- one folder per contestant run, made by 'start'" % RUNS)
    print("|-- %s/    <- collected reports, real names" % RAW)
    print("|-- %s/          <- lettered copies, these go to the referee" % BLIND)
    print("|-- %s/         <- the key, never upload" % SEALED)
    print("`-- %s/        <- claims, verdicts, scorecards" % RESULTS)
    print("")
    for m in manifest_specs:
        if m["source_uncommitted_items"]:
            print("NOTE: %s has %d uncommitted or untracked items in your working "
                  "repo. They are NOT in the specimen. Only the pinned commit is."
                  % (m["name"], m["source_uncommitted_items"]))
    print("Contestants: " + ", ".join(ids))
    print("Runs per contestant: %d" % runs)
    if cfg.get("baseline"):
        print("Baseline (runs first, Law 3): %s" % cfg["baseline"])
    for w in cfg.get("waivers", []):
        print("LIMITATION: Law %d waived by %s on %s. Reason: %s. This goes on the "
              "integrity page of the report." % (w["law"], w["by"], w["date"], w["reason"]))
    for c in cfg["contestants"]:
        if is_gap(c["effort"]):
            print("GAP: effort for %s is '%s'. The report must say so." % (c["id"], c["effort"]))
    print("Next: cd into the bench root and run:  python bench.py status")


# ---------------------------------------------------------------------- start
def void_run(b, cid, n):
    tag = "%s_R%d_%s" % (cid, n, stamp())
    void = b.root / RUNS / "_VOID" / tag
    void.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(b.run_dir(cid, n)), str(void))
    for s in b.specimens:
        raw = b.raw_path(s, cid, n)
        if raw.exists():
            vr = b.root / RAW / "_VOID" / ("%s_%s.md" % (s["tag"], tag))
            vr.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(raw), str(vr))
    b.log("void", contestant=cid, run=n, detail="previous run moved to %s" % void.name)
    print("Previous run voided and kept at %s" % void)


def cmd_start(args):
    b = Bench(here())
    c = b.need(args.contestant)
    cid = c["id"]
    if b.blinded():
        die("reports are already blinded. New runs after blinding are not allowed.")
    usage = reading(args.usage_before, "--usage-before")
    base = b.cfg.get("baseline")
    if base and cid != base and not b.collected(base, 1):
        die("Law 3, baseline first: %s must finish its first run before %s starts." % (base, cid))
    nums = b.run_numbers(cid)
    if args.redo:
        n = args.run or (nums[-1] if nums else 0)
        if n not in nums:
            die("%s has no run R%d to redo." % (cid, n))
        void_run(b, cid, n)
    else:
        if args.run:
            die("--run is only used together with --redo.")
        still_open = [n for n in nums if b.run_state(cid, n) == "start"]
        if still_open:
            die("%s run R%d is still open. Close it with 'done'. If that run is void, "
                "run:  python bench.py start %s --redo --usage-before \"...\""
                % (cid, still_open[0], cid))
        n = (nums[-1] + 1) if nums else 1
        if n > b.runs:
            die("%s already has its %d run(s). A run folder is never reused. If a run "
                "is void, run:  python bench.py start %s --redo --run <N> --usage-before \"...\""
                % (cid, b.runs, cid))

    run_dir = b.run_dir(cid, n)
    (run_dir / "REPORTS").mkdir(parents=True)
    template = (b.control / "TASK_TEMPLATE.md").read_text(encoding="utf-8")
    tasks = []
    for i, s in enumerate(b.specimens, 1):
        clone_at(b.root / SPEC / s["name"], run_dir / s["name"], s["commit"])
        text = (template.replace("{specimen}", s["name"])
                .replace("{report}", "REPORTS/" + b.report_name(s)))
        name = "TASK_%d.md" % i
        (run_dir / name).write_text(text, encoding="utf-8")
        tasks.append(name)
    b.log("start", contestant=cid, run=n,
          detail={"tool": c["tool"], "effort": c["effort"], "usage_before": usage})

    print("READY: %s, run R%d of %d" % (cid, n, b.runs))
    print("Tool: %s | Effort: %s" % (c["tool"], c["effort"]))
    if is_gap(usage):
        print("GAP recorded: usage before the run is '%s'." % usage)
    print("")
    print("1. Open a NEW terminal and go to this folder:")
    print("     cd \"%s\"" % run_dir)
    print("2. Start a brand new session of the tool. Confirm the model and")
    print("   effort level on screen match: %s" % cid)
    print("3. Paste this line and wait until it finishes:")
    print("     " + KICKOFF_FIRST.format(task=tasks[0]))
    for t in tasks[1:]:
        print("4. Then paste this line and wait until it finishes:")
        print("     " + KICKOFF_NEXT.format(task=t))
    print("5. If the model asks you a question, the ONLY allowed reply is:")
    print("     " + SCRIPTED_REPLY)
    print("6. Quit the tool completely. Read the usage meter again. Then come back")
    print("   here and run:")
    print("     python bench.py done %s --usage-after \"<reading>\" --tool-version \"<version>\"" % cid)


# ----------------------------------------------------------------------- done
def pair_flag(b, x, y):
    """None, or (blocking, text, ratio, shared) for two collected reports."""
    ratio, same = similarity(x, y), sha256(x) == sha256(y)
    if not same and ratio < float(b.cfg["similarity_flag"]):
        return None
    shared = shared_prose(x, y)
    if same:
        return True, "%s and %s are byte-identical. Void and redo both." % (x.stem, y.stem), ratio, shared
    if shared:
        return True, ("%s and %s are %.0f%% the same and share %d long prose line(s). "
                      "Find the leak, then void and redo both."
                      % (x.stem, y.stem, ratio * 100, shared)), ratio, shared
    return False, ("%s and %s are %.0f%% the same, with no shared long prose line. "
                   "The Operator rules on it." % (x.stem, y.stem, ratio * 100)), ratio, shared


def cmd_done(args):
    b = Bench(here())
    cid = b.need(args.contestant)["id"]
    nums = b.run_numbers(cid)
    still_open = [n for n in nums if b.run_state(cid, n) == "start"]
    n = args.run or (still_open[0] if still_open else 0)
    if n not in nums or b.run_state(cid, n) != "start":
        die("%s has no open run%s. Run 'start' first." % (cid, (" R%d" % n) if n else ""))
    usage = reading(args.usage_after, "--usage-after")
    version = reading(args.tool_version, "--tool-version")
    run_dir = b.run_dir(cid, n)
    problems, detail = [], {"usage_after": usage, "tool_version": version}
    for s in b.specimens:
        tag, copy = s["tag"], run_dir / s["name"]
        head = git("rev-parse", "HEAD", cwd=copy)
        touched = [x for x in git("status", "--porcelain", "--untracked-files=all",
                                  cwd=copy).splitlines() if x.strip()]
        clean = (head == git("rev-parse", s["commit"] + "^{commit}", cwd=copy)) and not touched
        report = run_dir / "REPORTS" / b.report_name(s)
        info = {"specimen_untouched": clean}
        if not clean:
            problems.append("%s: the model changed the specimen (%d items). "
                            "Read-only rule broken." % (tag, len(touched)))
            info["touched"] = touched[:20]
        if report.exists():
            size = report.stat().st_size
            info.update(bytes=size, sha256=sha256(report),
                        written=datetime.datetime.fromtimestamp(
                            report.stat().st_mtime).astimezone().isoformat(timespec="seconds"))
            dest = b.raw_path(s, cid, n)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(report, dest)
            if size < 2000:
                problems.append("%s: report is only %d bytes. Looks unfinished." % (tag, size))
            for other in sorted(dest.parent.glob("*.md")):
                if other.name != dest.name:
                    f = pair_flag(b, dest, other)
                    if f:
                        problems.append("%s: %s" % (tag, f[1]))
            print("%s: report collected, %d bytes | specimen untouched: %s"
                  % (tag, size, "YES" if clean else "NO"))
        else:
            expected = {b.report_name(x) for x in b.specimens}
            strays = [p.name for p in (run_dir / "REPORTS").glob("*")
                      if p.name not in expected] + \
                     [x[3:] for x in touched if x.lower().endswith(".md")]
            problems.append("%s: no report at REPORTS/%s%s" % (
                tag, b.report_name(s),
                (". Found instead: " + ", ".join(strays)) if strays else ""))
            info["report"] = "MISSING"
            print("%s: NO REPORT | specimen untouched: %s" % (tag, "YES" if clean else "NO"))
        detail[tag] = info
    b.log("done", contestant=cid, run=n, detail=detail)
    for what, text in (("usage after the run", usage), ("tool version", version)):
        if is_gap(text):
            print("GAP recorded: %s is '%s'." % (what, text))
    print("")
    if problems:
        b.log("flag", contestant=cid, run=n, detail=problems)
        print("RESULT: NEEDS ATTENTION (%s R%d)" % (cid, n))
        for p in problems:
            print("  - " + p)
        print("Do not fix anything by hand. Read this to the Operator exactly as printed.")
        print(EMBARGO)
    else:
        print("RESULT: CLEAN (%s R%d). Next run or next contestant, or "
              "'python bench.py check' if all are done." % (cid, n))


# ----------------------------------------------------------------------- note
def cmd_note(args):
    b = Bench(here())
    cid = b.need(args.contestant)["id"]
    b.log("note", contestant=cid, detail=args.text)
    print("Noted for %s." % cid)


# --------------------------------------------------------------------- status
def matrix(b):
    rows, missing = [], 0
    for cid in b.contestants:
        nums, cells, got = b.run_numbers(cid), [], 0
        for n in range(1, b.runs + 1):
            if b.collected(cid, n):
                cells.append("R%d:done" % n)
                got += 1
            elif n in nums:
                cells.append("R%d:open" % n)
            else:
                cells.append("R%d:-" % n)
            missing += sum(0 if b.raw_path(s, cid, n).exists() else 1 for s in b.specimens)
        state = "not started" if not nums else ("done" if got == b.runs else "in progress")
        rows.append((cid, state, "  ".join(cells)))
    return rows, missing


def cmd_status(args):
    b = Bench(here())
    rows, missing = matrix(b)
    print("%s - %s" % (b.cfg["campaign"], b.root))
    width = max(len(r[0]) for r in rows)
    for cid, state, cells in rows:
        print("  %s  %-12s  %s" % (cid.ljust(width), state, cells))
    print("Reports missing: %d" % missing)
    print("Blinded: %s" % ("YES" if b.blinded() else "no"))
    print("Scoreboards frozen: %s" % (", ".join("stream %d" % s for s in sorted(
        {r["stream"] for r in b.freezes()})) or "none"))


# ---------------------------------------------------------------------- check
def ruling_for(b, tag, x, y):
    want = {"tag": tag, "pair": sorted([x.stem, y.stem]), "sha256": sorted([sha256(x), sha256(y)])}
    for e in b.events():
        d = e.get("detail")
        if e["event"] == "ruling" and isinstance(d, dict) and \
                all(d.get(k) == v for k, v in want.items()):
            return d.get("ruling", "")
    return None


def run_check(b):
    rows, missing = matrix(b)
    open_flags, ruled = [], []
    for s in b.specimens:
        d = b.root / RAW / s["tag"]
        files = sorted(d.glob("*.md")) if d.exists() else []
        for x, y in itertools.combinations(files, 2):
            f = pair_flag(b, x, y)
            if not f:
                continue
            text = "%s: %s" % (s["tag"], f[1])
            ruling = None if f[0] else ruling_for(b, s["tag"], x, y)
            if ruling is None:
                open_flags.append(text)
            else:
                ruled.append("%s Ruled: %s" % (text, ruling))
    return missing, open_flags, ruled


def cmd_check(args):
    b = Bench(here())
    missing, flags, ruled = run_check(b)
    print("Reports missing: %d" % missing)
    print("Similarity threshold (set before any run): %.0f%%" % (float(b.cfg["similarity_flag"]) * 100))
    print("Similarity flags open: %d" % len(flags))
    for f in flags:
        print("  - " + f)
    print("Similarity flags ruled: %d" % len(ruled))
    for f in ruled:
        print("  - " + f)
    b.log("check", detail={"missing": missing, "open_flags": flags, "ruled_flags": len(ruled)})
    if missing or flags:
        print("RESULT: NOT READY TO BLIND. Read this to the Operator.")
        print("A flag with no shared prose is cleared by the Operator's ruling:")
        print("  python bench.py rule <TAG> <REPORT_A> <REPORT_B> \"ruling\"")
        print(EMBARGO)
    else:
        print("RESULT: READY TO BLIND. Run:  python bench.py blind")


def cmd_rule(args):
    b = Bench(here())
    d = b.root / RAW / args.tag
    x, y = d / (args.report_a + ".md"), d / (args.report_b + ".md")
    for p in (x, y):
        if not p.exists():
            die("no collected report %s under %s." % (p.stem, d))
    f = pair_flag(b, x, y)
    if not f:
        die("that pair is not flagged. Nothing to rule on.")
    if f[0]:
        die("that pair cannot be ruled clear: " + f[1])
    if not args.text.strip():
        die("the ruling needs the Operator's words.")
    b.log("ruling", detail={"tag": args.tag, "pair": sorted([x.stem, y.stem]),
                            "sha256": sorted([sha256(x), sha256(y)]),
                            "ratio": round(f[2], 4), "shared_prose_lines": f[3],
                            "ruling": args.text.strip()})
    print("Ruling recorded for %s: %s and %s." % (args.tag, x.stem, y.stem))


# ---------------------------------------------------------------------- blind
def identity_words(b):
    words = set(w.upper() for w in b.cfg.get("identity_words", []))
    for cid in b.contestants:
        for part in re.split(r"[^A-Za-z]+", cid):
            if len(part) >= 3 and part.upper() not in NOT_IDENTITY:
                words.add(part.upper())
    return sorted(words)


def cmd_blind(args):
    b = Bench(here())
    key_file = b.root / SEALED / "KEY.json"
    if key_file.exists():
        die("already blinded. The key exists and letters are never reshuffled.")
    missing, flags, ruled = run_check(b)
    if missing or flags:
        if not (args.force or "").strip():
            die("check did not pass (%d missing, %d open flags). Run 'check'. To blind "
                "anyway the Operator must say why:  python bench.py blind --force \"reason\""
                % (missing, len(flags)))
        b.log("override", detail={"command": "blind", "missing": missing,
                                  "open_flags": flags, "reason": args.force.strip()})
    words = identity_words(b)
    pattern = re.compile(r"\b(%s)\b" % "|".join(map(re.escape, words)), re.I) if words else None
    rng, key, warnings = secrets.SystemRandom(), {}, []
    for s in b.specimens:
        tag = s["tag"]
        files = sorted((b.root / RAW / tag).glob("*.md"))
        rng.shuffle(files)
        out = b.root / BLIND / tag
        out.mkdir(parents=True, exist_ok=True)
        key[tag] = {}
        for i, f in enumerate(files):
            letter = label(i)
            dest = out / ("%s-%s.md" % (tag, letter))
            shutil.copyfile(f, dest)
            cid, _, run = f.stem.rpartition("__R")
            key[tag][letter] = {"contestant": cid, "run": int(run), "sha256": sha256(f)}
            hits = [(n, m.group(0)) for n, line in enumerate(read_lines(f), 1)
                    for m in [pattern.search(line) if pattern else None] if m]
            if hits:
                warnings.append("%s mentions %s on line(s) %s" % (
                    dest.name, ", ".join(sorted({h[1].lower() for h in hits})),
                    ", ".join(str(h[0]) for h in hits[:8])))
    key_file.write_text(json.dumps({"campaign": b.cfg["campaign"], "blinded": now(),
                                    "key": key}, indent=2), encoding="utf-8")
    b.log("blind", detail={t: len(v) for t, v in key.items()})
    for tag, m in key.items():
        print("%s: %d reports blinded into %s" % (tag, len(m), b.root / BLIND / tag))
    if warnings:
        print("")
        print("NAME WARNINGS: a report may give away who wrote it.")
        for w in warnings:
            print("  - " + w)
        print("The Operator opens the lettered file at those lines. If the model signed")
        print("its work, replace only the name with [REDACTED]. If it is just the app's")
        print("own code or config talking about a provider, leave it alone. Record the")
        print("decision with 'note'.")
    print("")
    print("Send ONLY the files inside %s to the referee." % (b.root / BLIND))
    print("Never send anything from %s." % (b.root / SEALED))
    print(EMBARGO)


# --------------------------------------------------------------------- freeze
def cmd_freeze(args):
    b = Bench(here())
    if not b.blinded():
        die("nothing is blinded yet. A scoreboard is frozen after blind scoring.")
    card = Path(args.scorecard).resolve()
    results = (b.root / RESULTS).resolve()
    if not card.is_file() or results not in card.parents:
        die("save the scorecard inside %s first, then give its path." % results)
    if not args.scorer_model.strip():
        die("--scorer-model is required. One scorer model for the whole field.")
    recs = b.freezes()
    prior = [r for r in recs if r["stream"] == args.stream]
    reason = (args.correction or "").strip()
    if prior and not reason:
        die("stream %d is already frozen (version %d). Nothing in a frozen scorecard is "
            "edited. A correction is a new version:  --correction \"reason\""
            % (args.stream, len(prior)))
    if not prior and reason:
        die("stream %d has no frozen scorecard to correct." % args.stream)
    if not prior and any(e["event"] == "reveal" for e in b.events()):
        die("the key is already open. A first freeze after reveal is not a blind score.")
    rec = {"stream": args.stream, "version": len(prior) + 1,
           "scorecard": card.relative_to(b.root.resolve()).as_posix(),
           "sha256": sha256(card), "scorer_model": args.scorer_model.strip(),
           "frozen": now(), "reason": reason}
    recs.append(rec)
    (b.control / "FREEZE.json").write_text(json.dumps(recs, indent=2), encoding="utf-8")
    b.log("freeze", detail=rec)
    print("FROZEN: stream %d, version %d" % (rec["stream"], rec["version"]))
    print("  scorecard: %s" % rec["scorecard"])
    print("  sha256:    %s" % rec["sha256"])
    print("  scorer:    %s" % rec["scorer_model"])
    left = {1, 2} - {r["stream"] for r in recs}
    if left:
        print("Still to freeze before reveal: stream %s." % ", ".join(map(str, sorted(left))))
    else:
        print("Both scoreboards are frozen. Reveal is now allowed:  python bench.py reveal --confirm")


# --------------------------------------------------------------------- reveal
def cmd_reveal(args):
    b = Bench(here())
    key_file = b.root / SEALED / "KEY.json"
    if not key_file.exists():
        die("nothing is blinded yet.")
    if not args.confirm:
        die("reveal only AFTER both scoreboards are frozen.\n"
            "Then run:  python bench.py reveal --confirm")
    left = {1, 2} - {r["stream"] for r in b.freezes()}
    if left:
        if not (args.override or "").strip():
            die("the key opens only when both scoreboards are frozen. Not frozen yet: "
                "stream %s. Record each with 'freeze'." % ", ".join(map(str, sorted(left))))
        b.log("override", detail={"command": "reveal", "not_frozen": sorted(left),
                                  "reason": args.override.strip()})
        print("OVERRIDE recorded. It goes on the integrity page of the report.")
    key = json.loads(key_file.read_text(encoding="utf-8"))["key"]
    b.log("reveal")
    for tag, m in key.items():
        for letter in sorted(m, key=lambda k: (len(k), k)):
            print("%s-%s = %s R%d" % (tag, letter, m[letter]["contestant"], m[letter]["run"]))
    print("")
    print("Now, and only now, the run log, the manifest and the cost notes go to the")
    print("referee: %s and %s." % (b.control / "RUN_LOG.md", b.control / "MANIFEST.json"))


def main():
    ap = argparse.ArgumentParser(description="stark-bench v" + VERSION)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("init"); p.add_argument("config"); p.set_defaults(fn=cmd_init)
    p = sub.add_parser("status"); p.set_defaults(fn=cmd_status)
    p = sub.add_parser("start"); p.add_argument("contestant")
    p.add_argument("--usage-before", required=True)
    p.add_argument("--redo", action="store_true"); p.add_argument("--run", type=int)
    p.set_defaults(fn=cmd_start)
    p = sub.add_parser("done"); p.add_argument("contestant")
    p.add_argument("--usage-after", required=True)
    p.add_argument("--tool-version", required=True)
    p.add_argument("--run", type=int); p.set_defaults(fn=cmd_done)
    p = sub.add_parser("note"); p.add_argument("contestant"); p.add_argument("text")
    p.set_defaults(fn=cmd_note)
    p = sub.add_parser("check"); p.set_defaults(fn=cmd_check)
    p = sub.add_parser("rule"); p.add_argument("tag"); p.add_argument("report_a")
    p.add_argument("report_b"); p.add_argument("text"); p.set_defaults(fn=cmd_rule)
    p = sub.add_parser("blind"); p.add_argument("--force", metavar="REASON")
    p.set_defaults(fn=cmd_blind)
    p = sub.add_parser("freeze"); p.add_argument("--stream", type=int, choices=(1, 2), required=True)
    p.add_argument("--scorecard", required=True)
    p.add_argument("--scorer-model", required=True)
    p.add_argument("--correction", metavar="REASON"); p.set_defaults(fn=cmd_freeze)
    p = sub.add_parser("reveal"); p.add_argument("--confirm", action="store_true")
    p.add_argument("--override", metavar="REASON"); p.set_defaults(fn=cmd_reveal)
    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
