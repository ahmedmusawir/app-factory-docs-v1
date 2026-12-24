"""One-off: apply the amendments of the Director's Gate 2 conditional approval (Architect review reply) to the wording files. Usage: python -I -X utf8 apply_gate2_amendments.py <repo> <run_dir> <base_sha>"""
import subprocess, sys
from pathlib import Path
repo, run, base = sys.argv[1], Path(sys.argv[2]), sys.argv[3]
W = run / "UPDATE_MAP_WORDING"
def sub(name, pairs):
    p = W / name; t = p.read_text(encoding="utf-8")
    for old, new in pairs:
        assert t.count(old) == 1, (name, t.count(old), old[:80]); t = t.replace(old, new)
    p.write_text(t, encoding="utf-8", newline="\n")
def append(name, text):
    p = W / name; p.write_text(p.read_text(encoding="utf-8").rstrip("\n") + "\n" + text, encoding="utf-8", newline="\n")
def base_line(path, n):
    return subprocess.run(["git", "-C", repo, "show", f"{base}:{path}"], capture_output=True, check=True).stdout.decode("utf-8").replace("\r\n", "\n").split("\n")[n - 1]
AUTH = "Director's Gate 2 conditional approval with the Architect's review reply, 2026-12-24 (`GATE2_CONDITIONAL_APPROVAL_2026-12-24.md`)"

# ---- QAM playbook rows
sub("C_QAM_PLAYBOOK.md", [
 # row 3
 ("5. Move review ZIPs to a private archive outside the repository, keeping receipts in the repository.",
  "5. Move review ZIPs to a private archive outside the repository, keeping receipts in the repository; from then on the receipt is the record."),
 ("The Executor prepares the records commit kit for the Director (`ENGINEER_PLAYBOOK.md` §17). The cleanup report lists residue",
  "Verify successful archival before removing the repository copy. The private archive is Director-controlled storage outside the repository; its location is project-specific. Each receipt carries identifiers, checksums, the archive date and a retrieval reference. The Executor prepares the records commit kit for the Director (`ENGINEER_PLAYBOOK.md` §17). The cleanup report lists residue"),
 # row 4
 ("Example: an authority boundary — a fixture script that would touch real identities — blocks that item, not the run.\n",
  "Example: an authority boundary — a fixture script that would touch real identities — blocks that item, not the run.\n\nExplicit Director stop instructions and existing authority, safety, privacy, evidence and effects limits remain binding. If an unclassified situation creates uncertainty about authorized execution, stop the affected activity and escalate rather than assuming permission.\n"),
 # row 1 + readings 1, 4
 ("run approved Playwright tests;", "run approved browser tests, including Playwright where applicable;"),
 ("Repeated Director authorization is unnecessary for these previously approved activities within their original scope and operating limits. Standing authority does not permit:",
  "Repeated Director authorization is unnecessary for these previously approved activities within their original scope and operating limits. No repeated Director release is required for previously authorized retest activities; `RELEASED FOR Q4` is a QA Lead dispatch and readiness state. Changed scope, new effects, new authority or explicit stop conditions require appropriate renewed authorization. Standing authority does not permit:"),
 # row 2 + reading 2
 ("and the subsequent candidate and the permitted difference are recorded accurately. Functional changes require",
  "and the subsequent candidate and the permitted difference are recorded accurately. The Engineer supplies the exact diff, the impact assessment and initial verification. The QA Lead reviews the classification and determines proportionate independent verification. The QA Executor performs targeted checks where applicable. The Director provides final written acceptance. Functional changes require"),
 # additional B
 ("with a diff proving that no product file differs from the certified commit. The certificate's conditions say which procedure is used.",
  "with a diff proving that no product file differs from the certified commit. The cosmetic exception above does not independently authorize deployment of an uncertified product under this procedure. The certificate's conditions say which procedure is used."),
])
l161 = base_line("03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md", 161)
assert l161.endswith("unless the plan's stop conditions require otherwise.")
append("C_QAM_PLAYBOOK.md", f"""
---

## Amendments under the {AUTH}

`A` below marks wording given in that approval (the Architect's reply as approved by the Director). `E` marks the Engineer's connecting or reconciling words, made under its instruction "Reconcile all corresponding wording."

| Row | Amendment | Marking |
|---|---|---|
| QAM-17, second paragraph | "run approved Playwright tests" → "run approved browser tests, including Playwright where applicable" (open reading 4). Two sentences added after "…operating limits." (open reading 1): "No repeated Director release is required for previously authorized retest activities; `RELEASED FOR Q4` is a QA Lead dispatch and readiness state. Changed scope, new effects, new authority or explicit stop conditions require appropriate renewed authorization." | `A`; the clause about `RELEASED FOR Q4` is `A` recast ("Preserve RELEASED FOR Q4 as a QA Lead dispatch and readiness state rather than a repeated Director approval requirement") |
| QAM-23, first paragraph | Four sentences added after the seven requirements (open reading 2): "The Engineer supplies the exact diff, the impact assessment and initial verification. The QA Lead reviews the classification and determines proportionate independent verification. The QA Executor performs targeted checks where applicable. The Director provides final written acceptance." | `A` verbatim apart from "the" before "impact assessment" |
| QAM-23, second paragraph | One sentence added: "The cosmetic exception above does not independently authorize deployment of an uncertified product under this procedure." | `A` recast ("The cosmetic merge exception does not independently authorize deployment of an uncertified product under the certified-commit deployment procedure") |
| QAM-21, item 5 | Replaced with the approved text: "Move review ZIPs to a private archive outside the repository, keeping receipts in the repository; from then on the receipt is the record." Three sentences added at the start of the paragraph after the list: "Verify successful archival before removing the repository copy. The private archive is Director-controlled storage outside the repository; its location is project-specific. Each receipt carries identifiers, checksums, the archive date and a retrieval reference." No workstation path is named. | `A`; sentences 2–3 `A` recast (open reading 3) |
| QAM-15 | CONFIRMED, option (a). One paragraph added after the first: "Explicit Director stop instructions and existing authority, safety, privacy, evidence and effects limits remain binding. If an unclassified situation creates uncertainty about authorized execution, stop the affected activity and escalate rather than assuming permission." | `A` verbatim |
| QAM-15b (new, below) | Reconciles the one live clause that Row QAM-15 narrowed. | `E` |
| All other QAM rows, QAM-R1 … R6, QAM-S1, QAM-02, QAM-00 | CONFIRMED without change. | — |

## Row QAM-15b — §10: the closing clause of line 161 (reconciliation with Row QAM-15)

- **Contributing IDs:** IN-2026-12-24-008 (D-02), IN-2026-12-24-007 (D-01)
- **Placement:** `03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md` L161, under `## 10. Shot 2 — Q2 continuous QA` (heading L155)
- **Anchor (exact, end of L161):** "An isolated product FAIL is recorded and unaffected checks continue unless the plan's stop conditions require otherwise."
- **Operation:** REPLACE the closing clause only — "unless the plan's stop conditions require otherwise." becomes the text below. Every other word of L161 is unchanged.

<<<BEGIN
unless a stop type in §11 applies.
END>>>

- **Result:** the sentence reads "An isolated product FAIL is recorded and unaffected checks continue unless a stop type in §11 applies."
- **Span marking:** `E`. Authority: the approval's "CONFIRM OPTION A with the template amendment … Reconcile all corresponding wording." Without this, L161 would still invite plan-specific stop conditions that Row QAM-15 and the amended template line no longer allow.
""")

# ---- SFP-01
p = W / "C_SOFTWARE_FACTORY_PLAYBOOK.md"; t = p.read_text(encoding="utf-8")
old = "**One lab per module.** A lab is one working conversation or workspace dedicated to one module. A lab works its own module to closeout. Preparing the next module happens in the next module's lab unless the Director says otherwise. Early QA requirements for the next module may be written down and handed over, but no kickoff prompts are sent from the current lab."
new = "One lab per module is the default operating practice. A lab is a working conversation or workspace dedicated to one module. The lab normally follows its module through closeout. Preparation and execution of subsequent modules belong in their respective labs unless the Director authorizes another arrangement. Early requirements and handoff information may be recorded without prematurely initiating the next module."
assert t.count(old) == 1; t = t.replace(old, new)
p.write_text(t, encoding="utf-8", newline="\n")
append("C_SOFTWARE_FACTORY_PLAYBOOK.md", f"""
## Amendments under the {AUTH}

- **SFP-01 — AMENDED.** The block now holds the approved replacement text, word for word. It replaces the journal's wording (D-20) and the Engineer's definition sentence. Marking: the whole paragraph is the approval's wording. The span notes inside Row SFP-01 above describe the superseded text. The approval adds: "This is an organizational default with Director discretion, not an absolute restriction on parallel engineering." Placement and operation are unchanged (INSERT-AFTER line 212).
- **SFP-02, SFP-03 — CONFIRMED** without change.
""")

# ---- Deployment: permanent ruling identifiers (open reading 5)
sub("C_DEPLOYMENT_PLAYBOOK.md", [
 ("RULED (Operator ruling 2026-08-05, reconfirmed 2026-09-14; Director ruling K-14, 2026-12-24, which ends the Director-only assignment made for the October 2026 synchronization under RUL-15) |\nEND>>>",
  "RULED (Operator ruling 2026-08-05, reconfirmed 2026-09-14; RUL-16, Director ruling of 2026-12-24, campaign reference K-14, which ends the Director-only assignment made for the October 2026 synchronization under RUL-15) |\nEND>>>"),
 ("Ruled by the Director for DocSet Sync `SYNC_2026-12-24_cyber-pharma-field-learnings` (ruling K-20, 2026-12-24). This section adds preparation and record duties.",
  "Ruled by the Director on 2026-12-24 (RUL-17; campaign reference K-20, DocSet Sync `SYNC_2026-12-24_cyber-pharma-field-learnings`). This section adds preparation and record duties."),
])
append("C_DEPLOYMENT_PLAYBOOK.md", f"""
## Amendments under the {AUTH}

- **DEP-01, DEP-02 — CONFIRMED.** Open reading 5: "Assign permanent, unique RUL identifiers following the existing canonical numbering convention. Retain the campaign K-14 and K-20 identifiers as provenance references. Do not overwrite or reuse existing ruling IDs." The highest identifier in the Hub at the baseline is RUL-15 (searched: no RUL-16 or higher anywhere). Assigned: **RUL-16** = Hub synchronization Git authority (campaign reference K-14), in the status cell of Row DEP-02; **RUL-17** = Deployment section 5.5 (campaign reference K-20), in the opening line of Row DEP-01. Both keep the campaign reference beside the number.
- **Version History row, final** (replaces the earlier ones in this file):

```
| 1.1 | <EXECUTION-DATE> | New §5.5 — release preparation, settings and the deployment record, Director-ruled (RUL-17; campaign reference K-20), from the first deployed release run under this doctrine (December 2026): preparation-only deployment bundle and deployed-verification plan; settings a release newly reads and setting-gated features; a named recorder for every deployment; pointers for the two permitted record-completion procedures, secrets in addresses and tools that read real settings files. §3 Hub synchronization row restated under RUL-16 (campaign reference K-14): the designated Sync Engineer performs the Hub's Git operations; the Director alone opens the pull request and merges; never generalized to application engineering or QA execution. No OPEN item closed. Landed by DocSet Sync `SYNC_2026-12-24_cyber-pharma-field-learnings`. [IN-2026-12-24-071, -072, -073, -075, -082, -083] |
```
""")

# ---- templates
T = "03_BUILD_METHODOLOGY/_templates/QAM/"
sub("C_QAM_TEMPLATES.md", [
 ("| Review ZIPs: moved to a private archive outside the repository; receipts stay in the repository | NOT RECORDED | | | |",
  "| Review ZIPs: archival verified, then moved to the Director-controlled private archive outside the repository; receipts (identifiers, checksums, archive date, retrieval reference) stay in the repository | NOT RECORDED | | | |"),
])
rows = [
 ("TPL-14a", "QAM_ENTRY.md", 72, "| Director | Report that the QA Lead's Q4 scope approval exists (`QAM_APPROVAL.md` §4) and the Director's release is missing. Do not start Q4. |",
  "| QA Lead | Report that the QA Lead's Q4 scope approval exists (`QAM_APPROVAL.md` §4) and the QA Lead's dispatch for Q4 is not yet recorded. Do not start Q4. |"),
 ("TPL-14b", "QAM_ENTRY.md", 73, "; the Director's release reference.",
  "; the QA Lead's dispatch reference. No repeated Director release is required for a previously authorized retest; changed scope, new effects, new authority or an explicit stop condition require renewed authorization."),
 ("TPL-14c", "README.md", 95, "approves the retest scope → Director releases (RELEASED FOR Q4)", "approves the retest scope and dispatches it (RELEASED FOR Q4)"),
 ("TPL-14d", "QAM_APPROVAL.md", 42, "| Director release for Q4 (reference, date) |", "| QA Lead dispatch for Q4 (reference, date) |"),
 ("TPL-14e", "QAM_APPROVAL.md", 46, "the QA Lead's retest-scope approval and the Director's release (`QAM_ENTRY.md` §5).",
  "the QA Lead's retest-scope approval and the QA Lead's dispatch (`QAM_ENTRY.md` §5). Renewed Director authorization is needed only for changed scope, new effects, new authority or an explicit stop condition."),
 ("TPL-14f", "QAM_EXECUTION_REPORT.md", 15, "| Director release present (`QAM_APPROVAL.md` §3; for Q4: §4) |", "| Director release present (`QAM_APPROVAL.md` §3); for Q4: QA Lead dispatch present (§4) |"),
 ("TPL-14g", "QAM_EXECUTION_REPORT.md", 17, "; Director Q4 release present |", "; QA Lead Q4 dispatch present |"),
 ("TPL-14h", "FINDINGS.md", 42, "| Q4 release — state `RELEASED FOR Q4` | Director |", "| Q4 dispatch — state `RELEASED FOR Q4` | QA Lead |"),
 ("TPL-14i", "QAM_STATE.md", 51, "| | Director | → `RETEST SCOPE APPROVED — NOT RELEASED` → `RELEASED FOR Q4` | repaired candidate `<<…>>`; Q4 scope approval + release |",
  "| | QA Lead | → `RETEST SCOPE APPROVED — NOT RELEASED` → `RELEASED FOR Q4` | repaired candidate `<<…>>`; Q4 scope approval + dispatch |"),
]
l47 = base_line(T + "QAM_TEST_PLAN.md", 47)
out = [f"""
---

## Amendments under the {AUTH}

- **TPL-07b — AMENDED** to match Row QAM-21 item 5 as approved: archival is verified before the repository copy is removed; the archive is Director-controlled; the receipt fields are named. It lands with that row.
- **TPL-13 — NEW, approved** (sensitive row 4, option (a)): the stop-conditions line of the test plan.
- **TPL-14a … TPL-14i — NEW, reconciliation** (open reading 1): "Preserve RELEASED FOR Q4 as a QA Lead dispatch and readiness state rather than a repeated Director approval requirement." Nine places in six template files said the Director releases each retest. Each is changed by the smallest substitution that states the approved reading. State names are not changed. The Director's commit of the repair and the Director's release for Q2 are not changed. Marking `E` (reconciling words), authority as above ("Reconcile associated template rows").
- **Template label:** confirmed. "Ensure approval and installation labels accurately reflect the actual lifecycle stage at publication": the label says the v0.4 additions are approved by the Director and not reviewed by the QA Lead; if the QA Lead reviews the set before publication, the label and the README line are changed by a map amendment before Gate 4, not silently.
- **Reconciled count (final):** set v0.3 = 25 files; set v0.4 = 28 files; 14 existing files gain content (the twelve listed earlier plus `QAM_ENTRY.md` and `QAM_STATE.md`); 11 existing files change by the label only; the label is reworded at all 47 places. The README's v0.4 line (Row TPL-R2) names thirteen changed files besides the README: the eleven listed in `C_REGRESSION.md` plus `QAM_ENTRY.md` and `QAM_STATE.md`. Per-file notes (Row TPL-R5) gain: `QAM_ENTRY.md` and `QAM_STATE.md` — "Set v0.4 (<EXECUTION-DATE>) records the Q4 dispatch as the QA Lead's."; `QAM_APPROVAL.md`, `FINDINGS.md` and `QAM_EXECUTION_REPORT.md` each gain "; Q4 dispatch wording" at the end of their note.

## Row TPL-13 — `QAM_TEST_PLAN.md` §5: stop conditions (approved replacement)

- **Contributing IDs:** IN-2026-12-24-008 (D-02), IN-2026-12-24-007 (D-01)
- **Placement:** `{T}QAM_TEST_PLAN.md` L47, under `## 5. Stop conditions for execution` (heading L45)
- **Anchor (exact, L47):** "{l47}"
- **Operation:** REPLACE the whole line

<<<BEGIN
The `STOP-*` table in `QAM_PLAYBOOK` §11 applies. Module-specific triggers, each named as an instance of one of the eight stop types: `<<…>>`. A product FAIL, of any severity, is recorded as a finding and unaffected checks continue.
END>>>

- **Span marking:** the approval's wording, verbatim; code formatting of `STOP-*` and `QAM_PLAYBOOK` kept as in the live line.
"""]
for rid, f, n, old, new in rows:
    line = base_line(T + f, n); assert line.count(old) == 1, (rid, f, n)
    out.append(f"""
## Row {rid} — `{f}` line {n}: Q4 dispatch is the QA Lead's

- **Contributing IDs:** IN-2026-12-24-043 (QDB-03; open reading 1)
- **Placement:** `{T}{f}` L{n}
- **Anchor (exact, L{n}):** "{old}"
- **Operation:** REPLACE the anchor text only, inside the line; every other character of the line is unchanged

<<<BEGIN
{new}
END>>>
""")
append("C_QAM_TEMPLATES.md", "".join(out))
# regression file: note confirmation and README text count
append("C_REGRESSION.md", f"""
---

## Status under the {AUTH}

- **CONFIRMED without change:** every row in this file (QAM-R1 … R6, QA-07, TEST-02, ENG-03, ARCH-03, RRM-06, TPL-12a … f, TPL-11a, TPL-11b) and the three templates. "Mandatory regression is approved for every QAM. Preserve all three regression templates and all approved regression principles. Required incomplete regression prevents Gate Q." The last sentence is already carried by Row QAM-R5: "Required regression must be completed before Gate Q."
- **One consequential correction to the README text above (Row TPL-R2):** "eleven files" becomes "thirteen files", and `QAM_ENTRY.md` and `QAM_STATE.md` are added to the list, because Rows TPL-14a, TPL-14b and TPL-14i change them. The exact final text:

<<<BEGIN
> **Set v0.4 (<EXECUTION-DATE>).** DocSet Sync `SYNC_2026-12-24_cyber-pharma-field-learnings` added or amended fields and checklist lines in thirteen files — `QAM_ENTRY.md`, `QAM_STATE.md`, `QAM_PREFLIGHT.md`, `QAM_RISK_REQUIREMENTS.md` (§2 only), `QAM_TEST_PLAN.md`, `QAM_APPROVAL.md`, `FINDINGS.md`, `QAM_CERTIFICATION.md`, `QAM_CLEANUP_REPORT.md`, `QAM_MANIFEST.md`, `QAM_EXECUTION_REPORT.md`, `QAM_PACKAGING.md` and `HANDOFFS/ENGINEERING_HANDOFF.md` — and added three new files under `REGRESSION/`. The set now has 28 files. Not changed: the standing requirements QAM-SR v1.0 (`QAM_RISK_REQUIREMENTS.md` §1). The additions were approved by the Director at Gate 2 of that sync. They have not been reviewed by the QA Lead; this line is updated when that review happens. Set v0.3 is archived at `_ARCHIVE/QAM_TEMPLATES_v0_3/`.
END>>>
""")
for n, extra in (("C_QA_PLAYBOOK.md", "QA-03, QA-06 (both paragraphs) and QA-07 — CONFIRMED without change."), ("C_UI_UX_BUILDING_MANUAL.md", "UIUX-01 — CONFIRMED \"as dated field notes only\". No change."), ("C_ENGINEER_PLAYBOOK.md", "ENG-01 closing sentence — CONFIRMED without change.")):
    append(n, f"\n## Status under the {AUTH}\n\n- {extra}\n")
append("D_PROTOTYPING_PLAYBOOK.md", f"\n## 8. Status under the {AUTH}\n\n- Section 1 of the playbook — CONFIRMED without change.\n")
print("amendments applied")
