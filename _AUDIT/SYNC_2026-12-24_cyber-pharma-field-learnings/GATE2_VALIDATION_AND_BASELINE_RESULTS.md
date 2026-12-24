# Validation and baseline results — revised UPDATE MAP (revision 2)

> Run `SYNC_2026-12-24_cyber-pharma-field-learnings`. Checks run by Claudy, Sync Engineer seat, on 2026-12-24, on Windows with Python 3.12.10.
> These are the Engineer's own pre-approval checks. They are not independent QA. Independent QA has not started.

## 1. Baseline

| Check | Result |
|---|---|
| Baseline commit | `bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a` |
| Local `main` and `origin/main` | Both at the baseline commit |
| Branches in the clone | One: `main`. The run branch has not been created. |
| Canonical files compared with the baseline (five tier folders, `MANIFEST.md`, `CHANGELOG.md`, `_ARCHIVE`, `_SKILLS`, `lints`, `.github`, `10x Lab`, root `CLAUDE.md`) | 0 lines of difference |
| Commits or pushes made by this run | None |
| The four doctrine lints at the baseline (`lints/run_all.py`) | ENCODING pass · RETIRED-TERMS pass · VERSIONED-REFS pass · HEADER-PRESENCE pass · 0 findings · 36 live documents · exit code 0 |
| Live canonical documents on disk and in `MANIFEST.md` | 34 and 34 |
| Template set at the baseline | 25 files; the set label occurs 47 times, in all 25 files |

## 2. Checks on the proposed text

| Check | How | Result |
|---|---|---|
| Every quoted anchor and heading in the wording files exists at the stated line of the baseline | `TOOLS/verify_anchors.py` | 152 checks. 151 matched. 1 flagged, and it is a false flag: the anchor for Row ENG-02 is written with a leading ellipsis; its words are present on line 1385 (checked separately). |
| Seven whole-line facts the rows depend on (Deployment matrix line 38; MANIFEST line 47; the template-set header line; the credential rule at line 198; RUL-03 at RRM line 113; RUL-10 at Deployment line 63; the retest state in `QAM_ENTRY.md` line 73) | same script | All 7 matched (included in the 151) |
| The four lints on the proposed text | A throwaway copy of the baseline outside the repository; every proposed block appended to its document; the new playbook and the three new templates added; `<EXECUTION-DATE>` filled in (`TOOLS/lint_probe.py`) | 99 blocks and new files applied. All four lints pass, 0 findings, 37 live documents, exit code 0. |
| Propagation search | `TOOLS/propagation.py`, 23 searches | 300 hits: 270 in live documents, 30 in out-of-scope zones (21 in the 10x Lab, 9 in the sync skill — awareness only). Dispositions: 247 consistent, 17 history, 30 out of scope, 6 change. 0 without a disposition. |
| The six hits that drive a change | map section B | `QAM_PLAYBOOK.md:190` (Row QAM-17, operation B) · `RRM_PLAYBOOK.md:107` (RRM-03) · `DEPLOYMENT_PLAYBOOK.md:38` (DEP-02, found by two searches) · `QAM_PLAYBOOK.md:8` (QAM-00) · `MANIFEST.md:47` (purpose cell) |
| Every intake entry has a disposition and a home | `TOOLS/build_map.py` (it stops if one is missing) | 105 items: 99 change, 2 change with a no-change part, 1 change with a rejected part, 3 split. |
| Every row is tied to an entry | same | 3 rows carry no intake ID, each explained: RRM-03 (field-note sentence), DEP-02 (ruling K-14), QAM-00 (template-set header line). |
| New playbook: where each sentence came from | `TOOLS/classify_playbook.py` | 559 sentences: 325 from candidate A, 129 from candidate B, 36 in both, 69 new (the two sentences added for ruling K-21 are among the new ones). |
| Architect review document: quotations | `TOOLS/build_jarvis.py` | 46 quotations, all pulled by script from the baseline or from the wording files. None retyped. |

## 3. Limits of these checks

- The lint probe appends blocks to the end of each document. It tests the words, not the placement. Placement is tested by the anchor check and will be tested again at execution, document by document.
- The lint probe does not include the proposed Version History rows or the two whole-row replacements (Deployment line 38; the playbook header line). Those are checked at execution.
- The lints cover the top-level documents of the five tiers, `MANIFEST.md` and `CHANGELOG.md`. They do not cover the template set. Template text was checked by anchor only.
- The journals' claims were checked against executed records by helper agents, with sampling. The Engineer verified the hashes, the DC-001 text and the cited ruling rows directly. Details and limits: `REFERENCE_INDEX.md` Part B6.
- The prototype journals could not be checked against executed records. None were supplied.

## 4. Not yet done, by instruction

The Director's instruction: "Do not modify canonical doctrine yet. Do not publish. Do not initiate independent QA yet. Remain at Gate 2."

- The map is not frozen.
- The QA Lead's acceptance spec (Gate 3) is not started.
- No canonical document, archive, MANIFEST row or CHANGELOG row has been written.
- The run branch does not exist. Nothing has been committed or pushed.

---

## 5. Re-run for revision 3 (after the Gate 2 conditional approval)

Sections 1 to 4 describe revision 2. These figures supersede them where they differ.

| Check | Result |
|---|---|
| Anchors and headings against the baseline | 165 checks: 164 matched, 1 false flag (Row ENG-02, leading ellipsis; same as before) |
| Four lints on a throwaway copy holding the proposed text | All pass, 0 findings, 37 live documents, exit 0; 109 blocks and new files applied |
| Propagation, 25 searches (S24 retest release and S25 plan stop conditions added) | 368 hits: 298 consistent, 17 history, 36 out of scope, 17 change (16 distinct lines); 0 without a disposition |
| Approved wording present in the landing text | Checked by script against the verbatim approval |
| Playbook sentence classification | Not re-run; the playbook text did not change |

The lint limits in section 3 still apply: templates and Version History rows are outside the probe, and appended blocks test words, not placement. A clean probe did not catch the stale RRM-05 pointer; a read of the landing text did.
