# RUN SUMMARY — SYNC_2026-12-26_factory-support-assets

Written by Claudy (Sync Engineer) on 2026-12-26 at 13:58 (+06:00), after the last content commit and before the push.

## 1. What this run is, and what it is not

A bounded follow-on to the December sync (PR #14). It installs three sets of support assets: the doc-sync operator recipe, the prototyping templates and worked example, and the benchmarking playbook with the reconciled `stark-bench` skill.

**It ran under a Director-authorized, one-time exception to the normal approval and independent QA cycle.** The ruling is quoted in full in `DIRECTOR_RULING_2026-12-26.md`. It is not future doctrine.

**There is no independent QA certification for this run.** No acceptance specification was written by the QA Lead. No QA Executor verified the branch. No Gate Q verdict exists. Every check below was written and run by the Engineer who made the changes. That is self-verification: it shows the branch is what the Engineer intended, not that the intent is right.

## 2. Identity

| Item | Value |
|---|---|
| Repository | `ahmedmusawir/app-factory-docs-v1` |
| Branch | `docs/sync-factory-support-assets-2026-12-26` |
| BASE_SHA | `baae6c97d9217d79070974ea5c57655600d4afeb` (`main` = `origin/main` on 2026-12-26) |
| CONTENT_SHA | `9050748ed24240af8408c45ba7478f934c373985` (last commit that changes published content) |
| Route under the skill | LARGE (six intake items, a new canonical document, skill content). Gates replaced by the exception |
| Pushed tip | The records commit directly after CONTENT_SHA. Read it from `origin/<branch>`; a file cannot name its own commit |

## 3. Commits

| Commit | Subject |
|---|---|
| `e1bae11` | chore(sync): run-state checkpoint |
| `df820df` | docs(PROTOTYPING_PLAYBOOK): v1.1 - pointers to the prototyping templates and worked example, installed under _PROTOTYPING |
| `d2c659e` | docs(BENCHMARKING_PLAYBOOK): v1.0 - new doc entering Hub, promoted from draft under the Director's adoption decisions |
| `87ba4eb` | docs(stark-bench): v0.2 - skill reconciled to BENCHMARKING_PLAYBOOK, one unpacked master |
| `274666f` | docs(BENCHMARKING): CR-BENCH-03 sanitized example under _BENCHMARKING |
| `0aa7174` | docs(RECIPES): doc-sync operator recipe, as received |
| `9050748` | docs(MANIFEST): recompute derived fields |
| (next) | chore(sync): run summary and verification records |

Lints ran before every commit and passed every time.

## 4. Dispositions

| ID | Intake | Disposition |
|---|---|---|
| IN-2026-12-26-01 | `JARVIS_RECIPE_FACTORY_DOC_SYNC_v1_0.md` | CHANGE. Landed byte for byte as `_RECIPES/JARVIS_RECIPE_FACTORY_DOC_SYNC.md`. No version in the filename (Hub law; the Director's ruling names this filename). Its own section 15 still names the versioned filename: left as received. |
| IN-2026-12-26-02 | Prototyping support assets | CHANGE. `_PROTOTYPING/templates/CONTRACT.md`, `CLOSURE.md`, `REGISTER.csv` byte for byte. `_PROTOTYPING/examples/WORKED_EXAMPLE.md` with one persona name replaced by its seat. `PROTOTYPING_PLAYBOOK` 1.0 to 1.1: two pointer sentences, no rule changed; 1.0 archived. Closes GAP-2026-12-24-05. |
| IN-2026-12-26-03 | `BENCHMARKING_PLAYBOOK.md` 1.0-DRAFT | CHANGE. New canonical document, Tier 3, version 1.0, Active, by 23 exact rows. |
| IN-2026-12-26-04 | `stark-bench` v0.1 (zip and `.skill`, identical payloads) | CHANGE. One unpacked master at `_SKILLS/stark-bench/`, version 0.2, eight files. Sixteen conflicts and two defects resolved (`CONFLICT_REGISTER.md`). |
| IN-2026-12-26-05 | `STREAM_ONE_CR-BENCH-03_REPORT.pdf` | NOT LANDED, confidential. A sanitized example is at `_BENCHMARKING/examples/CR-BENCH-03/`: summary, redacted v0.1 config, the frozen rubric. |
| IN-2026-12-26-06 | Rest of the prototyping package | NO-CHANGE. The package's playbook copy differs from the canonical edition; the canonical edition stands. `FACTORY_CHANGES.patch` was not applied. Journals, source index, QA review and work order stay outside the repository. |
| GAP-2026-12-26-01 | The playbook cites evaluation doctrine "E1, v0.2"; the Hub does not hold it | Row BP-03 says so in the sentence. |

## 5. Verification results (Engineer's own, 2026-12-26)

Full output: `VERIFICATION_LOG.txt`. Tool: `TOOLS/verify_landing.py`, run against the live branch at CONTENT_SHA.

| Check | Result |
|---|---|
| Rehearsal on a disposable clone before landing | PASS |
| Four lints at BASE | PASS, 0 findings, 38 files, 36 canonical names |
| Four lints before each of the seven content and checkpoint commits | PASS each time |
| Four lints at CONTENT_SHA | PASS, 0 findings, 39 files, 37 canonical names |
| Content changes are exactly: 3 files modified, 18 added, 0 deleted, 0 renamed | PASS |
| Every landed blob equals the built file, byte for byte | PASS |
| Archive fidelity: `_ARCHIVE/PROTOTYPING_PLAYBOOK_v1_0.md` blob equals the BASE blob | PASS |
| MANIFEST derived fields equal the scan from disk (the December run's `manifest_scan.py`) | PASS, 37 documents |
| Every Hub-root path named in a published file exists; no broken relative link | PASS |
| One copy of each reusable asset; no examples inside the skill; no archive, package, PDF, patch or diff published | PASS |
| Skill consistency: file set, version 0.2 in four places, no historical roster or v0.1 seat, `SKILL.md` under 500 lines, `bench.py` compiles, template config is placeholders only | PASS |
| Private-information scan over all 35 published files, content and records | PASS, no hit |
| Synthetic smoke test of `bench.py` v0.2, run from the landed skill | 53 of 53 |

Two things about these checks, stated plainly:

- **First live run: 27 PASS, 1 FAIL.** The failing check was "no added file is a second copy of another added file". It had counted the Engineer's report, which is logged in both `agent_docs/RESPONSES/` and `agent_docs/SESSIONS/` by standing practice. The check was narrowed to published content, where the rule belongs, and re-run: 28 PASS, 0 FAIL. No content changed between the two runs.
- **The private-information scan looks for known strings.** It searches for the two private repository names, their pinned commits and local paths as they appear in the v0.1 config, the local user name, e-mail addresses, prices and secret markers. It was shown to hit the unsanitized v0.1 config (11 of 13 strings). The list of private strings is kept outside the repository. A private fact phrased in other words would not be caught by it; the published files were also written or read in full by the Engineer.

Not tested: a real benchmark campaign. No model was run. The skill at v0.2 has only ever seen invented repositories and invented reports.

## 6. Deviations from the factory-docs-update skill

All under the exception, all listed in `DIRECTOR_RULING_2026-12-26.md` section 3: no separate Gate 1 and Gate 2; no formal UPDATE MAP (the wording record is `ADOPTION_ROWS.md`); no Gate 3, Gate 4 stop or Gate Q; skill and new root folders written inside a sync run; intake snapshot by hash reference only. The built tree (`PROPOSED/`) is not committed: the landed files are the single copy, and `LANDED_CONTENT_SHA256SUMS.txt` lists their hashes. `PROPOSED_SHA256SUMS_rev1_superseded.txt` is the list cited in the 12:49 request, before the Director's folder ruling moved the assets.

One reading is the Engineer's and not the Director's stated words: that flags raised before the freeze go to the Operator (ruling request R-6; rows BP-05, BP-12, BP-13, BP-14).

## 7. Kept outside the repository

On the Director's machine, under `FACTORY_SYNC_REFERENCE/2026-12-26_SUPPORT_ASSETS/`: the three supplied files, including the benchmark report PDF; and in `_ENGINEER_PRIVATE/`, the unsanitized v0.1-to-v0.2 skill diff and the private-string list used by the scan.

## 8. Follow-ups (not done, not started)

| ID | Item |
|---|---|
| XB-2026-12-26-01 | Skill `stark-bench` v0.1 is installed in the Director's own Claude account. It is outside this repository and was not touched. After the merge it has to be replaced with v0.2 by hand. |
| FU-2026-12-26-01 | An independent read of the benchmarking playbook 1.0 and of skill v0.2. None has happened. Most of the 23 playbook rows are Engineer-proposed wording. |
| FU-2026-12-26-02 | The merged December branch still exists on origin (`docs/sync-cyber-pharma-field-learnings-2026-12-24`). The local copy was deleted (its tree equalled `main`). Deletion on origin is the Director's call. |
| FU-2026-12-26-03 | `FACTORY_CHANGES.patch` proposed eight pointer paragraphs. Five of its target documents already point to the prototyping playbook; the Blueprint, the APBM playbook and the Handoff Package playbook do not. Not changed here. |
| FU-2026-12-26-04 | Playbook notes for its next revision: overlapping sessions against meter-based cost; the published instrument against "never shown to the Marshal"; Law 3 for review tasks (`CONFLICT_REGISTER.md` section D). |
| Carried | QA-F04, QA-F05, FU-1 to FU-5, XB-2026-12-24-01 … -07, DRIFT-2026-12-24-01 … -05 from the December run: untouched. |

The doctrine release tag decision is the Director's.
