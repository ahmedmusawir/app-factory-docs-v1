"""Build the PROPOSED tree from the intake bytes and the BASE blobs by exact rows.
Every old block must occur exactly once, or the build stops.
usage: python -I -X utf8 build_proposed.py <repo> <run folder> <intake recipe> <proto_inner dir> <bench dir> <skill v0.1 dir>"""
import hashlib, subprocess, sys
from pathlib import Path

REPO, RUN, RECIPE, PROTO, BENCH, SKILL01 = map(Path, sys.argv[1:7])
OUT = RUN / "PROPOSED"
BASE = subprocess.run(["git", "rev-parse", "HEAD"], cwd=REPO, capture_output=True, text=True).stdout.strip()


def blob(path):
    return subprocess.run(["git", "cat-file", "blob", "%s:%s" % (BASE, path)], cwd=REPO,
                          capture_output=True, check=True).stdout.decode("utf-8")


def put(rel, text):
    assert "\r" not in text, rel
    p = OUT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(text.encode("utf-8"))


def apply(name, text, rows):
    for rid, old, new, note in rows:
        n = text.count(old)
        if n != 1:
            sys.exit("STOP %s %s: old block occurs %d times" % (name, rid, n))
        text = text.replace(old, new)
    return text


def span(text, start, end):
    i, j = text.index(start), text.index(end)
    assert text.count(start) == 1 and text.count(end) == 1 and i < j
    return text[i:j]


EP = "ENGINEER-PROPOSED"
# ------------------------------------------------------------------ benchmarking playbook
draft = (BENCH / "BENCHMARKING_PLAYBOOK.md").read_bytes().decode("utf-8")
open_items = span(draft, "# 17. Open Items for the Operator\n", "---\n\n# 18. Version History")
draft_row = "| 1.0-DRAFT | 2026-12-26 | Initial draft, authored by the CR-BENCH-03 referee from the campaign record: the `stark-bench` skill v0.1, the frozen rubric, the verifier brief, the rulings and cost notes, and the Stream One report. Awaiting Operator approval. |\n"
BP = [
 ("BP-01",
  "> **Version:** 1.0-DRAFT · **Date:** 2026-12-26 · **Status:** Draft — field-tested on CR-BENCH-03, awaiting Operator approval\n"
  "> **Tier:** 3 — Build Methodology (proposed placement)\n"
  "> **Pairs with:** `QA_PLAYBOOK.md`, `TESTING_PLAYBOOK.md`, `SOFTWARE_FACTORY_PLAYBOOK.md`, `APP_FACTORY_SKILLS_PLAYBOOK.md`, and the `stark-bench` skill (v0.1)\n",
  "> **Version:** 1.0 · **Date:** 2026-12-26 · **Status:** Active — field-tested on CR-BENCH-03\n"
  "> **Tier:** 3 — Build Methodology · **Pairs with:** `QA_PLAYBOOK.md`, `TESTING_PLAYBOOK.md`, `SOFTWARE_FACTORY_PLAYBOOK.md`, `APP_FACTORY_SKILLS_PLAYBOOK.md`\n"
  "> **Skill:** `stark-bench`, at `_SKILLS/stark-bench/` in this Hub. It holds the commands. **Example:** `_BENCHMARKING/examples/CR-BENCH-03/`, the first field run, kept as history.\n",
  "Decision 1 (Tier 3) and promotion to 1.0 Active. Hub header law (D15): Tier and Pairs-with on one line; the skill moves to its own line with no version number. " + EP + ": the Skill and Example line. Paths are from the Hub root (Director's folder ruling)."),
 ("BP-02",
  "Contestant IDs are **model plus setting**, uppercase with underscores: `GLM_5.4_HIGH`, `GLM_5.4_MAX`. The same model at two settings is two contestants.\n",
  "Contestant IDs are **model plus setting**, uppercase with underscores: `GLM_5.4_HIGH`, `GLM_5.4_MAX`. The same model at two settings is two contestants.\n\n"
  "A contestant's runs are numbered `R1`, `R2`, `R3`. The run number is on the run folder and on the collected report. It is never on a lettered file.\n",
  "Decision 2 (three runs) needs a run identity. " + EP + "."),
 ("BP-03",
  "Laws 1 to 9 restate the Factory evaluation doctrine (E1, v0.2). Laws 10 and 11 were earned on 9 December 2026.",
  "Laws 1 to 9 restate the nine laws of the Factory's earlier evaluation doctrine (E1, v0.2). That document is not held in this Hub; this table is their statement here. Laws 10 and 11 were earned on 9 December 2026.",
  "GAP-2026-12-26-01: E1 is cited and is not in the Hub. No dangling reference (D15). " + EP + "."),
 ("BP-04",
  "A law may be waived only by the Operator, in writing, before the first run.\n",
  "Three runs per contestant is the default. A campaign runs fewer only under a Law 4 waiver.\n\n"
  "A law may be waived only by the Operator, in writing, before the first run. The waiver names the law, the reason and the date, and is recorded in the campaign config.\n",
  "Decision 2 (three runs by default) and Decision 3 (explicit documented waivers). " + EP + " wording."),
 ("BP-05",
  "| **Operator** | Approves the roster and the task. Runs the commands. Starts each contestant session. Rules on flags the referee raises. Opens the key. | Coaches a run. |",
  "| **Operator** | Approves the roster and the task. Runs the commands. Starts each contestant session. Rules on the flags the skill raises before the freeze. Rules, with the referee, on assisted and interrupted runs after it. Opens the key. | Coaches a run. Sends the run log before the freeze. |",
  "Conflict C-13 (flags to the referee against the run-log embargo). Needs ruling R-6. " + EP + "."),
 ("BP-06",
  "| **Contestant** | One model in one tool. Does the task once. | Sees anything from another contestant. |",
  "| **Contestant** | One model in one tool. Does the task once in each run. | Sees anything from another contestant, or from its own earlier runs. |",
  "Decision 2 (three runs). " + EP + "."),
 ("BP-07",
  "3. **Where the verifier's vendor has contestants in the field, the report says so.** A verifier from a vendor with no contestant is preferred.",
  "3. **An independent vendor is preferred for the verifier and the second referee:** a vendor other than the referee's, with no contestant in the field. Where that is not so, the report says so.",
  "Decision 4 (different model family required, independent vendor preferred). Seat rule 2 already requires the different family and is unchanged. " + EP + ": the reading of 'independent'."),
 ("BP-08",
  "├── 02_RUNS/              ← one fresh folder per contestant\n"
  "│   └── <CONTESTANT>/\n"
  "│       ├── TASK_1.md, TASK_2.md\n"
  "│       ├── <specimen copies>/\n"
  "│       └── REPORTS/      ← the only place a contestant may write\n",
  "├── 02_RUNS/              ← one fresh folder per contestant run\n"
  "│   └── <CONTESTANT>/\n"
  "│       └── R1/, R2/, R3/\n"
  "│           ├── TASK_1.md, TASK_2.md\n"
  "│           ├── <specimen copies>/\n"
  "│           └── REPORTS/  ← the only place a contestant may write\n",
  "Decision 2 (three runs): the bench layout gains the run level. " + EP + "."),
 ("BP-09",
  "- the contestants, each with its setting and its tool,\n- which laws are waived, if any.\n",
  "- the contestants, each with its setting and its tool,\n- the number of runs per contestant: three, unless Law 4 is waived,\n- which laws are waived, if any.\n",
  "Decision 2. " + EP + "."),
 ("BP-10",
  "The skill walks the contestants in roster order. For each:\n\n1. Start the run. The skill builds a fresh folder and prints the kickoff lines.",
  "The skill walks the contestants in roster order, one run at a time. For each run:\n\n1. Read the usage meter. Start the run, giving the reading. The skill builds a fresh folder and prints the kickoff lines.",
  "Decision 2 and Decision 6 (usage recording in v0.2). " + EP + "."),
 ("BP-11",
  "7. Close the run. The skill checks the report and the specimen from disk.\n8. Record usage: the meter before and after, the tool version, anything odd.\n",
  "7. Read the usage meter again. Close the run, giving the reading and the tool version. The skill checks the report and the specimen from disk.\n8. Note anything odd.\n\n"
  "The skill requires both readings. Where a reading cannot be taken, the entry is NOT AVAILABLE with the reason, and it is reported as a GAP.\n",
  "Decision 6: the draft's open item 5 said the skill should require the usage note. " + EP + "."),
 ("BP-12",
  "| No report at the required path | Void and redo, unless the referee rules otherwise. |",
  "| No report at the required path | Void and redo, unless the Operator rules otherwise. |",
  "Conflict C-13. Needs ruling R-6. " + EP + "."),
 ("BP-13",
  "The Bench Marshal never fixes a flagged run by hand. Flags go to the referee exactly as printed.",
  "The Bench Marshal never fixes a flagged run by hand. Flags go to the Operator exactly as printed, and are logged. They reach the referee with the run log, after the freeze.",
  "Conflict C-13. Needs ruling R-6. " + EP + "."),
 ("BP-14",
  "A flag is not a verdict. The referee rules on it with one more test: **shared long prose lines**.",
  "A flag is not a verdict. The Operator rules on it with one more test, which the skill runs from disk: **shared long prose lines**. The ruling is recorded.",
  "Conflict C-13. Needs ruling R-6. " + EP + "."),
 ("BP-15",
  "Letter A on one specimen is not letter A on the other. The referee cannot join a model's two reports.",
  "Letter A on one specimen is not letter A on the other. The referee cannot join a model's reports, across specimens or across runs.",
  "Decision 2. " + EP + "."),
 ("BP-16",
  "A contestant's campaign score is the **mean of its specimen scores**. Both specimen scores are always shown.",
  "A run's score is the **mean of its specimen scores**. A contestant's campaign score is the **mean of its run scores**. Every specimen score and every run score is shown, with the spread between runs.",
  "Decision 2: the draft defines the score for one run only. " + EP + "."),
 ("BP-17",
  "3. **Result table** — both specimen scores, the mean, the grade, and what separated the field.",
  "3. **Result table** — specimen scores, run scores and their spread, the mean, the grade, and what separated the field.",
  "Decision 2. " + EP + "."),
 ("BP-18",
  "- **A gap inside the noise of one run is called too close to separate.**",
  "- **A gap inside the spread between runs is called too close to separate.** With one run each, the spread is unknown and the report says so.",
  "Decision 2. " + EP + "."),
 ("BP-19",
  "## What a single-run benchmark may claim\n\n**Supported:**",
  "## What a single-run benchmark may claim\n\nThis applies to a campaign run under a Law 4 waiver.\n\n**Supported:**",
  "Decision 2 and 3: the section stays, scoped to a waived campaign. " + EP + "."),
 ("BP-20",
  "- [ ] Every contestant run in its own folder and its own session",
  "- [ ] Three runs per contestant, or a Law 4 waiver recorded before the first run\n- [ ] Every run in its own folder and its own session",
  "Decision 2 and 3. " + EP + "."),
 ("BP-21",
  "- [ ] Letters drawn per specimen; key sealed; only lettered files sent to the referee",
  "- [ ] Letters drawn per specimen; key sealed; only lettered files sent to the referee; run log and manifest held back until the freeze",
  "Decision 6 (run-log embargo): Stage 6 already states the rule; the checklist now carries it. " + EP + "."),
 ("BP-22",
  open_items,
  "# 17. Operator Decisions\n\n"
  "The draft left five items open. The Director ruled on them on 26 December 2026.\n\n"
  "1. **Tier and placement.** Tier 3, Build Methodology. (Ruled.)\n"
  "2. **Law 4.** Three runs per contestant by default. An explicit, documented waiver is permitted under section 4. (Ruled.)\n"
  "3. **Verifier vendor.** Independent verification comes from a different model family. An independent vendor is preferred, and a tie is disclosed. (Ruled.)\n"
  "4. **Campaign ID format.** `<TASK>-BENCH-<NN>`. (Ruled.)\n"
  "5. **Skill version.** The `stark-bench` skill is reconciled to this playbook as v0.2. It requires a usage reading before and after every run, and it holds the run log back until the freeze. (Ruled.)\n\n"
  "Still open: the instrument and the harvest for build-type tasks (section 14).\n\n",
  "Decisions 1 to 6: the open items become the record of the rulings. The section keeps its number. " + EP + " wording."),
 ("BP-23",
  draft_row,
  draft_row +
  "| 1.0 | 2026-12-26 | New doc entering Hub. Promoted from 1.0-DRAFT under the Director's adoption decisions of 2026-12-26: Tier 3 placement; three runs per contestant by default, with documented waivers; verifier and second referee from a different model family, independent vendor preferred; `<TASK>-BENCH-<NN>` campaign naming; `stark-bench` reconciled as v0.2. Run-level wording added for three runs. Flags raised before the freeze are ruled on by the Operator and reach the referee after it. Status Active. [IN-2026-12-26-03, IN-2026-12-26-04] |\n",
  "Version History row, newest last (new doc). " + EP + "."),
]
put("03_BUILD_METHODOLOGY/BENCHMARKING_PLAYBOOK.md", apply("BENCHMARKING_PLAYBOOK", draft, BP))

# ------------------------------------------------------------------ prototyping playbook 1.0 -> 1.1
proto = blob("03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md")
vh_last = proto.rstrip("\n").split("\n")[-1] + "\n"
assert vh_last.startswith("| 1.0 | 2026-12-24 |")
PP = [
 ("PP-01",
  "> **Version:** 1.0 · **Date:** 2026-12-24 · **Status:** Active\n",
  "> **Version:** 1.1 · **Date:** 2026-12-26 · **Status:** Active\n",
  "Header bump for the two pointer sentences."),
 ("PP-02",
  "Maintain one decision register across the campaign. Combine repeated stakeholder questions and show the consequences of each answer.\n",
  "Use `_PROTOTYPING/templates/CONTRACT.md`, at the Hub root. Maintain one decision register across the campaign. Combine repeated stakeholder questions and show the consequences of each answer.\n",
  "Intake wording of the second candidate playbook ('Use templates/CONTRACT.md.'), in the same place, with the path translated to its Hub location (D15; Director's folder ruling). " + EP + ": 'at the Hub root'."),
 ("PP-03",
  "Promote reusable process lessons through Factory sync. Keep client-specific rules in their project.\n",
  "Promote reusable process lessons through Factory sync. Keep client-specific rules in their project.\n\n"
  "See `_PROTOTYPING/examples/WORKED_EXAMPLE.md` for a trace from a report prototype to a product test. Use `_PROTOTYPING/templates/CLOSURE.md` and `_PROTOTYPING/templates/REGISTER.csv` for the return. These paths are from the Hub root.\n",
  "Intake wording of the second candidate playbook's closing line, with the paths translated (D15; Director's folder ruling). Closes GAP-2026-12-24-05. " + EP + ": the last sentence."),
 ("PP-04",
  vh_last,
  vh_last + "| 1.1 | 2026-12-26 | Two pointer sentences, in sections 5 and 16, to the contract, closure and register templates and the worked example, now installed at the Hub root under `_PROTOTYPING/templates/` and `_PROTOTYPING/examples/`. The four files were missing on 2026-12-24 (GAP-2026-12-24-05). No rule changed. [IN-2026-12-26-02] |\n",
  "Version History row, newest last. " + EP + "."),
]
put("03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md", apply("PROTOTYPING_PLAYBOOK", proto, PP))

# ------------------------------------------------------------------ prototyping support assets
T = "_PROTOTYPING/examples/"
for f in ("CONTRACT.md", "CLOSURE.md", "REGISTER.csv"):
    put("_PROTOTYPING/templates/" + f, (PROTO / "templates" / f).read_bytes().decode("utf-8"))
WE = [("WE-01",
       "Frank owns the wording and treatment of unpriced amounts in paid totals.",
       "The business owner owns the wording and treatment of unpriced amounts in paid totals.",
       "The canonical playbook replaces persona names by seats. One name, one substitution. " + EP + ".")]
put(T + "WORKED_EXAMPLE.md", apply("WORKED_EXAMPLE", (PROTO / "WORKED_EXAMPLE.md").read_bytes().decode("utf-8"), WE))

# ------------------------------------------------------------------ recipe and historical rubric, as received
put("_RECIPES/JARVIS_RECIPE_FACTORY_DOC_SYNC.md", RECIPE.read_bytes().decode("utf-8"))
put("_BENCHMARKING/examples/CR-BENCH-03/REFEREE_RUBRIC.md",
    (SKILL01 / "references" / "REFEREE_RUBRIC.md").read_bytes().decode("utf-8"))

# ------------------------------------------------------------------ MANIFEST
man = blob("MANIFEST.md")
MF = [
 ("MF-01", "# MANIFEST — App Factory Doctrine Index\n\n> **Version:** 1.0 · **Date:** 2026-12-25 · **Status:** Active\n",
  "# MANIFEST — App Factory Doctrine Index\n\n> **Version:** 1.0 · **Date:** 2026-12-26 · **Status:** Active\n", "Header date (infrastructure document: date only, no archive)."),
 ("MF-02", "Master index of 36 live tier documents. QAM templates and the four workflow references/eight workflow files are governed by their owning playbooks and are not separate tier rows.",
  "Master index of 37 live tier documents. QAM templates, the prototyping templates and worked example (`_PROTOTYPING/`), the benchmarking example (`_BENCHMARKING/`), and the four workflow references/eight workflow files are governed by their owning playbooks and are not separate tier rows. Skills (`_SKILLS/`) and operator recipes (`_RECIPES/`) are not tier documents.",
  "Count from disk (one canonical doc added). " + EP + ": the words naming the new folders, and the last sentence."),
 ("MF-03", "## The 36 Live Docs", "## The 37 Live Docs", "Count from disk."),
 ("MF-04", "| BUG_FIX_PLAYBOOK | 1.2 | 2026-12-25 |",
  "| BENCHMARKING_PLAYBOOK | 1.0 | 2026-12-26 | Active — field-tested on CR-BENCH-03 | Model benchmarks: eleven laws, isolated runs, blind scoring, source-verified claims, two referees, cost doctrine and the reporting standard; the commands are in the stark-bench skill | APP_FACTORY_SKILLS_PLAYBOOK, QA_PLAYBOOK, SOFTWARE_FACTORY_PLAYBOOK, TESTING_PLAYBOOK |\n"
  "| BUG_FIX_PLAYBOOK | 1.2 | 2026-12-25 |",
  "New row, from the header. " + EP + ": the Purpose text."),
 ("MF-05", "| PROTOTYPING_PLAYBOOK | 1.0 | 2026-12-24 |", "| PROTOTYPING_PLAYBOOK | 1.1 | 2026-12-26 |", "Row from the header."),
 ("MF-06", "| APP_FACTORY_SKILLS_PLAYBOOK | ABM_PLAYBOOK, DEPLOYMENT_PLAYBOOK, FFM_PLAYBOOK | 3 |",
  "| APP_FACTORY_SKILLS_PLAYBOOK | ABM_PLAYBOOK, BENCHMARKING_PLAYBOOK, DEPLOYMENT_PLAYBOOK, FFM_PLAYBOOK | 4 |", "Dependency map, from the new header."),
 ("MF-07", "| BUG_FIX_PLAYBOOK | ABM_PLAYBOOK, APBM_PLAYBOOK, FEAT_PLAYBOOK, QAM_PLAYBOOK, QA_PLAYBOOK, RRM_PLAYBOOK | 6 |",
  "| BENCHMARKING_PLAYBOOK | none declared | 0 |\n| BUG_FIX_PLAYBOOK | ABM_PLAYBOOK, APBM_PLAYBOOK, FEAT_PLAYBOOK, QAM_PLAYBOOK, QA_PLAYBOOK, RRM_PLAYBOOK | 6 |", "Dependency map, new row."),
 ("MF-08", "| QA_PLAYBOOK | ABM_PLAYBOOK, APBM_PLAYBOOK, BUG_FIX_PLAYBOOK, DEPLOYMENT_PLAYBOOK, FEAT_PLAYBOOK, PROTOTYPING_PLAYBOOK, QAM_PLAYBOOK, RRM_PLAYBOOK | 8 |",
  "| QA_PLAYBOOK | ABM_PLAYBOOK, APBM_PLAYBOOK, BENCHMARKING_PLAYBOOK, BUG_FIX_PLAYBOOK, DEPLOYMENT_PLAYBOOK, FEAT_PLAYBOOK, PROTOTYPING_PLAYBOOK, QAM_PLAYBOOK, RRM_PLAYBOOK | 9 |", "Dependency map."),
 ("MF-09", "| SOFTWARE_FACTORY_PLAYBOOK | ABM_PLAYBOOK, APBM_PLAYBOOK, APP_FACTORY_BLUEPRINT, BUG_FIX_PLAYBOOK,",
  "| SOFTWARE_FACTORY_PLAYBOOK | ABM_PLAYBOOK, APBM_PLAYBOOK, APP_FACTORY_BLUEPRINT, BENCHMARKING_PLAYBOOK, BUG_FIX_PLAYBOOK,", "Dependency map."),
 ("MF-10", "PROTOTYPING_PLAYBOOK, QAM_PLAYBOOK, QA_PLAYBOOK, RRM_PLAYBOOK, TESTING_PLAYBOOK | 13 |",
  "PROTOTYPING_PLAYBOOK, QAM_PLAYBOOK, QA_PLAYBOOK, RRM_PLAYBOOK, TESTING_PLAYBOOK | 14 |", "Dependency map count for SOFTWARE_FACTORY_PLAYBOOK."),
 ("MF-11", "| TESTING_PLAYBOOK | ABM_PLAYBOOK, API_AND_SERVICES_MANUAL, BUG_FIX_PLAYBOOK,",
  "| TESTING_PLAYBOOK | ABM_PLAYBOOK, API_AND_SERVICES_MANUAL, BENCHMARKING_PLAYBOOK, BUG_FIX_PLAYBOOK,", "Dependency map."),
 ("MF-12", "SOFTWARE_FACTORY_PLAYBOOK, STRIPE_SUBSCRIPTIONS_PLAYBOOK | 14 |", "SOFTWARE_FACTORY_PLAYBOOK, STRIPE_SUBSCRIPTIONS_PLAYBOOK | 15 |", "Dependency map count for TESTING_PLAYBOOK."),
 ("MF-13", "Scanned 36 tier-document bodies on 2026-12-25.", "Scanned 37 tier-document bodies on 2026-12-26.", "Appendix scope note. No appendix row changes."),
]
put("MANIFEST.md", apply("MANIFEST", man, MF))

# ------------------------------------------------------------------ CHANGELOG
chg = blob("CHANGELOG.md")
last = [l for l in chg.split("\n") if l.startswith("| 2026-12-25 | 10x Lab reset |")]
assert len(last) == 1
ID = "Director decisions of 2026-12-26"
new_rows = "\n".join([
 "| 2026-12-26 | PROTOTYPING_PLAYBOOK v1.1 | Two pointer sentences to the contract, closure and register templates and the worked example. No rule changed (previous version archived) | IN-2026-12-26-02; GAP-2026-12-24-05 closed |",
 "| 2026-12-26 | Prototyping templates and worked example | New folder `_PROTOTYPING/`: `templates/CONTRACT.md`, `templates/CLOSURE.md`, `templates/REGISTER.csv` and `examples/WORKED_EXAMPLE.md`. As received, except one persona name replaced by its seat in the worked example | IN-2026-12-26-02; " + ID + " |",
 "| 2026-12-26 | BENCHMARKING_PLAYBOOK v1.0 | New doc entering Hub: model benchmarks — eleven laws, isolated runs, blind scoring, source-verified claims, two referees, cost doctrine, reporting standard. Promoted from 1.0-DRAFT: Tier 3; three runs per contestant by default with documented waivers; verifier from a different model family, independent vendor preferred; `<TASK>-BENCH-<NN>` naming; flags before the freeze ruled on by the Operator | IN-2026-12-26-03; " + ID + " |",
 "| 2026-12-26 | stark-bench skill v0.2 | New skill folder `_SKILLS/stark-bench/`, one unpacked master, reconciled to BENCHMARKING_PLAYBOOK: separate Verifier seat, three runs, required usage readings, run-log embargo, freeze before reveal. Installed without independent QA under the Director's one-time exception | IN-2026-12-26-04; " + ID + " |",
 "| 2026-12-26 | Benchmarking example CR-BENCH-03 | New folder `_BENCHMARKING/examples/CR-BENCH-03/`: sanitized campaign summary, the v0.1 config with private values redacted, and the rubric frozen on 2026-12-09. The campaign report is held privately and is not in the Hub | IN-2026-12-26-05; " + ID + " |",
 "| 2026-12-26 | Doc-sync operator recipe | `_RECIPES/JARVIS_RECIPE_FACTORY_DOC_SYNC.md` added as received (recipe version 1.0). An operator recipe, not canonical doctrine | IN-2026-12-26-01; " + ID + " |",
]) + "\n"
CH = [
 ("CH-01", "# CHANGELOG — App Factory Doctrine\n\n> **Version:** 1.0 · **Date:** 2026-12-25 · **Status:** Active\n",
  "# CHANGELOG — App Factory Doctrine\n\n> **Version:** 1.0 · **Date:** 2026-12-26 · **Status:** Active\n", "Header date."),
 ("CH-02", last[0] + "\n", last[0] + "\n" + new_rows, "Six ledger rows, appended in commit order. " + EP + ": the Change text."),
]
put("CHANGELOG.md", apply("CHANGELOG", chg, CH))

# ------------------------------------------------------------------ the rows, written from the same data
def fence(s):
    return "````text\n" + s.rstrip("\n") + "\n````\n"

L = ["# ADOPTION ROWS — exact old and new text", "",
     "Generated by the build from the same data that produced `PROPOSED/`. BASE is `%s`." % BASE,
     "Each old block occurs exactly once in its source. ENGINEER-PROPOSED marks wording the Engineer added (D15): approve it or strike it.", ""]
for title, src, rows in (
    ("BENCHMARKING_PLAYBOOK.md — draft 1.0-DRAFT to 1.0 Active", "source: the supplied draft, SHA-256 " + hashlib.sha256((BENCH / "BENCHMARKING_PLAYBOOK.md").read_bytes()).hexdigest(), BP),
    ("PROTOTYPING_PLAYBOOK.md — 1.0 to 1.1", "source: BASE blob", PP),
    ("_PROTOTYPING/examples/WORKED_EXAMPLE.md", "source: the supplied file; the three templates are byte-identical to the supplied files", WE),
    ("MANIFEST.md", "source: BASE blob", MF), ("CHANGELOG.md", "source: BASE blob", CH)):
    L += ["## " + title, "", src, ""]
    for rid, old, new, note in rows:
        L += ["### " + rid, "", note, "", "Old:", "", fence(old), "New:", "", fence(new)]
(RUN / "ADOPTION_ROWS.md").write_bytes("\n".join(L).encode("utf-8"))
print("built at BASE", BASE, "| rows:", len(BP), len(PP), len(WE), len(MF), len(CH))
