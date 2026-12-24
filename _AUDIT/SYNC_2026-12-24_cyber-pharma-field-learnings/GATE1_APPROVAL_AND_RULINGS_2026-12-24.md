# GATE 1 — APPROVAL AND DIRECTOR RULINGS

> **Run:** `SYNC_2026-12-24_cyber-pharma-field-learnings` · **Recorded by:** Claudy (Sync Engineer) · **Received:** 2026-12-24, about 14:02 Asia/Dhaka
> **Status:** Operator's words, recorded verbatim. This file is the authority for decisions K-01 … K-12. It is cited by the UPDATE MAP (§K, §O) and is part of the durable run record.
> **What was approved:** the Gate 1 package as presented in `PHASE_1_SCOPE_AND_DECISIONS.md` and `PHASE1_LEDGER.md`, subject to the supplemental review below.

## 1. The Operator's message, verbatim

```
GATE 1 — SCOPE APPROVAL WITH SUPPLEMENTAL EVIDENCE

APPROVED on the existing Gate 1 scope and classification,
subject to the following supplemental review.

Two additional reference packages are now available:

..\FACTORY_SYNC_REFERENCE\EXECUTED_MODULES\
    CYPH_OWEDBOOK_ACTIONS.zip
    CYPH_PAYMENT_PORTAL_ACTIONS.zip

These contain post-execution project records from
both Cyber Pharma repositories.

Inspect both packages comprehensively.

Prioritize:

- Completed QAM structures and certification records
- QA acceptance criteria and evidence matrices
- Findings, repairs and retesting
- Manual Director walkthroughs
- Regression testing
- Gate Q and Gate D records
- Engineering and QA handoffs
- RRM execution records
- Customer feedback remediation
- Cleanup and permanent evidence retention
- Previously missing doctrine and campaign records

Compare prescribed methodology, actual execution
and submitted doctrine journals.

Identify reusable lessons, contradictions and
missing improvements.

Distinguish completed execution evidence from
historical scaffolding and blank templates.

Any newly discovered policy proposals must be
presented for approval, not silently adopted.

Update REFERENCE_INDEX.md accordingly.

All external references remain read-only.
No ZIPs or extracted reference payloads in Git.

DIRECTOR RULINGS:

K-01: Approved. Merge both Prototyping Playbooks.

K-02: Approved. Lightweight contract-based prototype
verification without full QAM certification.
QA Lead drafts; Architect freezes.
Show all six reconciled contradictions at Gate 2.

K-03: Approved. QA Executor owns isolated QA runtime.

K-04: Approved. Preserve default routing with
explicitly activated direct QA Lead routing.

K-05: Approved as recommended.

K-06: Approved as recommended.

K-07: Approved as recommended.

K-08: Approved where supersession is supported
by evidence. Recency alone cannot override an
explicit Director ruling.

K-09: Authorized to install official Python 3.12
using winget. Verify and run all baseline lints.

K-10: Investigate the six deleted session files.
Restore individually only if confirmed unintended.
Preserve ambiguous deletions and report them.

K-11: Approved. 10x Lab remains standalone.

K-12: Search the supplemental evidence for missing
records. Park genuinely unsupported items without
blocking unrelated work.

_INBOX/.gitkeep approved for publication.

Continue maintaining operator recipe notes,
including the supplemental reference workflow.

EXECUTION AUTHORIZATION:

Complete supplemental discovery and all permitted
Gate 2 preparation in one autonomous assignment.

If supplemental evidence materially changes the
approved scope, consolidate those changes into
one required scope amendment before proceeding.

Otherwise proceed directly to the complete
propagation search, impact analysis, baseline
validation and exact UPDATE MAP.

Do not introduce unnecessary checkpoints.

Stop at mandatory Gate 2 approval.

No canonical implementation or publication yet.

Proceed.
```

## 2. How each ruling is applied (Engineer's reading — for the Operator to correct at Gate 2)

| ID | Ruling (short) | How it binds the UPDATE MAP |
|---|---|---|
| K-01 | Merge both playbooks. | One new document, `03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md`. Section-by-section source table (A / B / merged / ENGINEER-PROPOSED) in the map. |
| K-02 | "Lightweight contract-based prototype verification without full QAM certification. QA Lead drafts; Architect freezes. Show all six reconciled contradictions at Gate 2." | The playbook states that a prototype is verified against its contract and does not carry a QAM certificate. Contract authorship: QA Lead drafts, Architect freezes. The six contradictions are each shown with the two source texts and the reconciled text. The Operator's phrase "without full QAM certification" is used as the governing wording; the Engineer's Gate 1 phrasing ("not a module: no module identity, no QAM, no Gate Q, no Gate D") is shown as a proposal for the Operator to confirm or narrow. |
| K-03 | "QA Executor owns isolated QA runtime." | QDB-06 leaves BLOCKED and becomes CHANGE. |
| K-04 | "Preserve default routing with explicitly activated direct QA Lead routing." | QDB-04 and QDC-19 leave BLOCKED and become CHANGE: the live default chain is preserved word for word; the direct mode is added as an option that must be explicitly activated. Workflow references and diagrams are not changed. |
| K-05 | Approved as recommended. | The file is always the record; the full text is also pasted unless the recipient opens the file itself; every block names its recipient. |
| K-06 | Approved as recommended. | T-01 … T-14 land as dated field notes with provenance. |
| K-07 | Approved as recommended. | The generalization filter of `PHASE_1_SCOPE_AND_DECISIONS.md` §5.4 applies; every translation is flagged in the map. |
| K-08 | "Approved where supersession is supported by evidence. Recency alone cannot override an explicit Director ruling." | A later entry replaces an earlier one only where the map shows evidence that it supersedes (the later journal says so, or the earlier practice is recorded as withdrawn). Where an earlier entry rests on an explicit Director ruling, that ruling stands unless a later explicit Director ruling changes it. Each of the seven supersessions is re-tested against this standard in the map. |
| K-09 | Install official Python 3.12 with winget; verify; run all baseline lints. | Done — see §3. |
| K-10 | Investigate; restore only if confirmed unintended; preserve ambiguous deletions and report. | Done — see §4. None restored. |
| K-11 | 10x Lab remains standalone. | XB-2026-12-24-01 stays parked. No Hub document gains a reference to a 10x Lab file. |
| K-12 | Search the supplemental evidence; park genuinely unsupported items without blocking. | Supplemental search in progress; results in `REFERENCE_INDEX.md` Part B and in the map §K. |
| — | `_INBOX/.gitkeep` approved for publication. | Map §D / §G row. |

## 3. K-09 — Python and the lint baseline (EVIDENCE)

- Installed with `winget install --id Python.Python.3.12 --exact --scope user --silent`. winget reported "Successfully verified installer hash" and "Successfully installed". Source: `https://www.python.org/ftp/python/3.12.10/python-3.12.10-amd64.exe`.
- Interpreter: `%LOCALAPPDATA%\Programs\Python\Python312\python.exe` — `Python 3.12.10`; Authenticode signature **Valid**, signer "Python Software Foundation".
- The Microsoft Store alias still sits earlier on PATH in already-open shells; this run calls the interpreter by its full path.
- **Baseline run:** `python -B lints/run_all.py` at `bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a`, 2026-12-24 about 14:03.

```
[ENCODING] PASS — 0 hits across 36 live docs
[RETIRED-TERMS] PASS — 0 hits across 36 live docs
[VERSIONED-REFS] PASS — 0 hits across 36 live docs (34 canonical names loaded)
[HEADER-PRESENCE] PASS — all 36 live docs carry the standard header
=== RESULT: PASS ===
Exit code: 0
```

- **Baseline: 0 pre-existing findings.** GAP-2026-12-24-06 is closed. ("36 live docs" = 34 tier documents + MANIFEST + CHANGELOG.)
- Side effect: the lint runner's child processes wrote `lints/__pycache__/` (ignored by `lints/.gitignore`). Removed immediately. Later runs set `PYTHONDONTWRITEBYTECODE=1`.

## 4. K-10 — the six deleted session files (EVIDENCE and finding)

| Question | Evidence | Result |
|---|---|---|
| Were they present after the clone? | `git ls-files --debug`: index timestamps `1798089092` = 2026-12-24 11:11:32 local, the clone time | Yes |
| Does any commit on any branch delete or rename them? | `git log --all --diff-filter=DR -- 'session_*.md'` | No |
| Are they in the Recycle Bin? | Shell namespace 10, names like `session_2026*` | No |
| Were they moved elsewhere in the clone, or into the sibling folder `_OLD`? | recursive search by name; hash comparison | No (the `_OLD` session files are from other projects, April 2026) |
| Is there a command that removed them? | PowerShell command history contains the line `del .\session_2026*` | **Yes** |

**Finding:** the six files were removed by a typed wildcard delete command. That is a deliberate action, consistent with nothing being in the Recycle Bin and with exactly the six `session_2026*` files — and no other file — being gone. The history file carries no timestamp or folder, so the command cannot be tied to this clone with certainty.

**Disposition under the ruling:** not confirmed unintended → **none restored**. All six remain deleted in the working tree, uncommitted. They are excluded from every commit this run makes (commits use explicit paths). The map (§E) asks the Operator to choose at Gate 2: record the deletion as one named housekeeping commit, or restore.

Related observation: the October run kept its session file in `agent_docs/SESSIONS/`, and on 2026-12-24 the Operator asked for reports to be dropped in `agent_docs/SESSIONS/`. The root `CLAUDE.md` still says session files live at the repository root. This run's `session_2026-12-24.md` is at the root, as the root protocol says. Root instructions are outside this family's scope (XB-2026-12-24-05).

## 5. Intake snapshot (taken on approval)

`INTAKE_SNAPSHOT/` holds the ten intake files, copied from `_INBOX/` at 2026-12-24 14:04. SHA-256 of all ten copies equals the SHA-256 recorded in `PHASE1_LEDGER.md` Part 1. Immutable from this point.

Line endings: all ten files arrived with Windows (CRLF) line endings. To keep the committed copies byte-identical to what was received, the snapshot will be staged with end-of-line conversion switched off for that one `git add` (`git -c core.autocrlf=false add`), so the stored blobs carry the received bytes on every platform. The map (§N) records this, and the ledger hashes can then be verified by a QA seat on any machine.
