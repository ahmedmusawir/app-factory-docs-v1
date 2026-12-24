# Summary of changes from the previous UPDATE MAP

> Run `SYNC_2026-12-24_cyber-pharma-field-learnings`. Prepared by Claudy, Sync Engineer seat, 2026-12-24.
> **Previous map:** revision 1, presented at Gate 2 on 2026-12-24 at 14:45.
> **This map:** revision 2, after the Director's Gate 2 policy rulings (`GATE2_POLICY_RULINGS_2026-12-24.md`).
> **Standing:** revised draft. Not approved. Not frozen. No canonical document has been changed.

## 1. The numbers, before and after

| Measure | Revision 1 | Revision 2 | Why it moved |
|---|---|---|---|
| Existing canonical documents to be edited | 13 | 13 | The same thirteen. No document was added or dropped. |
| New canonical documents | 1 (`PROTOTYPING_PLAYBOOK.md`) | 1 | Unchanged. Now ruled: version 1.0, Active (K-21). |
| Rows in canonical documents | 49 | 63 | 14 added: QAM-00, QAM-S1, QAM-R1 to QAM-R6, QA-07, TEST-02, ENG-03, ARCH-03, RRM-06, DEP-02. |
| Template set | v0.3, 25 files; change conditional on decision K-18 | v0.4, 28 files; approved in principle | Three new regression templates. |
| Template rows | 26 | 34, plus the 3 new files | 8 added: TPL-11a, TPL-11b, TPL-12a to TPL-12f. |
| Existing template files that gain content | 9, plus the README | 11, plus the README | `QAM_EXECUTION_REPORT.md` and `QAM_PACKAGING.md` joined. |
| Intake IDs | 109 | 111 | IN-2026-12-24-110 (Director walkthrough) and -111 (regression), admitted by rulings SA-1 and SA-2. |
| Dispositions of journal entries | CHANGE 97 · CHANGE + DEFERRED 1 · CHANGE + NO-CHANGE 2 · SPLIT 3 (103 entries) | CHANGE 99 · CHANGE + REJECTED 1 · CHANGE + NO-CHANGE 2 · SPLIT 3 (105 items) | The deferred part (credential relocation) was rejected. Two items admitted. |
| Propagation searches | 20 | 23 | Three added: Hub Git authority; template acceptance wording; application Git authority. |
| Propagation hits | 211 (185 live) | 300 (270 live) | The three new searches. |
| Hits that drive a change | 2 | 6 (5 distinct lines) | Deployment matrix line 38; the playbook's template-set header line; one MANIFEST purpose cell. |
| Commits planned before the one push | checkpoint, 14 documents, template set (conditional), record commits | the same, plus one housekeeping commit (K-19); template set is now definite | Rulings K-18 and K-19. |
| Open Operator decisions | 13 (K-13 to K-23, SA-1, SA-2) | 0 awaiting a first ruling; 7 points for the Architect's review or the Director's word | All ruled. |

## 2. What each ruling changed

| Ruling | Change to the map |
|---|---|
| **K-13** — credential relocation REJECTED | Row QAM-18 withdrawn. Five conditional template spans withdrawn. Row QAM-19 gains one sentence in the Director's words: "They are dedicated QA credentials only; production credentials are never used as QA fixtures." The live rule and the locked SR-5 stand. |
| **K-14** — two Git authority models | New Row DEP-02 replaces the Hub synchronization row of the Deployment matrix. The seven application rows are untouched. The map's run header and commit plan now say the Sync Engineer does the Hub's Git work, with publication after Gate 4. |
| **K-15** — alternative deployment procedure, with safeguards | Row QAM-23's second paragraph rewritten: two permitted procedures; eight mandatory conditions on the alternative. Row DEP-01's pointer sentence updated. Map section K.2 holds the step-by-step reconciliation with RUL-03 and RUL-10. |
| **K-16** — sign-in link redemption | No change: Row AUTH-01 already lands the dated note, states the conflict and parks the route. |
| **K-17** — rehearsal of Git commands | Row ENG-01's closing sentence replaced with the Director's wording (disposable, isolated clones; never the real repository or its remotes). |
| **K-18** — template set v0.4 | The set revision is definite. Label variant B is final. README line rewritten. Count reconciled: 25 to 28 files; 12 gain content; 13 change by the label only; 47 label occurrences; archive `_ARCHIVE/QAM_TEMPLATES_v0_3/`. Row QAM-00 (the playbook's template-set header line) lands. One MANIFEST purpose cell loses the word "accepted". |
| **K-19** — six session files | Map section E and the commit plan: one separate housekeeping commit for exactly those six deletions, on the run branch, inside the one push. |
| **K-20** — Deployment section 5.5 | Row DEP-01's opening line cites the ruling. |
| **K-21** — prototype verification | Two sentences added to the new playbook's section 1 in the Director's words: the list of what the lightweight verification includes, and that live-operation and data-release controls apply independently. |
| **K-22, K-23** | No change: both were approved as drafted. |
| **SA-1** — mandatory Director walkthrough | Row QAM-S1 moved from "proposal" to the touch list and extended with the Director's record requirements. Two template rows added (TPL-11a plan, TPL-11b record). Row QAM-R6 adds it to the definition of a conforming pack. |
| **SA-2** — mandatory regression (Director override) | The largest change. Six playbook rows (QAM-R1 to R6), five pointer rows (QA, Testing, Engineer, Architect, RRM), six template rows, three new template files. No Regression Playbook. Structure, rationale and the reconciliation with the Architect's earlier wording: `UPDATE_MAP_WORDING/C_REGRESSION.md` section 0. |
| **Standing QA Executor authority** (ruling 15) | Row QAM-17's second paragraph: the journal's wording replaced by the Director's. The power to raise a sandbox limit, and the grant to fix QA-only hygiene problems, are not landed. |
| **Post-certification exception** (ruling 16) | Row QAM-23's first paragraph: the journal's two routes replaced by the Director's narrow cosmetic exception. |
| **Architect review required** (ruling 17) | New document `JARVIS_GATE2_SENSITIVE_ROWS_REVIEW.md`. Map section O now has three check lines: policy rulings given; Architect review pending; Director approval pending. |

## 3. Wording that was proposed in revision 1 and does not land

| Text | Source | Reason |
|---|---|---|
| The QA credential file lives outside every repository | D-16, first rule | Rejected, ruling K-13 |
| The Executor may raise one sandbox effects limit once by up to half | QDB-03 | Replaced by ruling 15: "Expansion of the approved test scope" and "New external side effects" are not permitted |
| A named product change may merge uncertified under a written Director acceptance (route B) | D-17 | Replaced by ruling 16: "There is no broad Director waiver permitting arbitrary functional changes to bypass QA" |
| "the Engineer prepares and rehearses it" (the commit kit, without limits) | D-07 | Replaced by ruling K-17 |
| Deferring the regression requirement to a later campaign | Engineer's recommendation | Overridden, ruling SA-2 |

## 4. Found while preparing the Architect's review (new since the rulings)

One genuine conflict the first map had missed. The template `_templates/QAM/QAM_TEST_PLAN.md`, line 47, invites "Module-specific triggers" and says a product FAIL continues "unless a trigger here says otherwise". Row QAM-15 says only the eight stop types stop work. A template row to close it (TPL-13) is drafted in the review document, sensitive row 4, and in map section K.4 item 7. It is NOT in the touch list. It needs the Architect's or the Director's word.

## 5. What did not change

- Route LARGE. Independent QA required. Baseline commit `bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a`.
- The 10x Lab stays standalone. The sync skill is not modified. No workflow reference or diagram is edited.
- External reference packages stay outside Git. `_INBOX/.gitkeep` is preserved.
- Of the 49 rows of the first map in canonical documents, five were reworded by rulings (QAM-17, QAM-19, QAM-23, ENG-01, DEP-01) and the other 44 are word for word as presented. Seven Version History rows were extended to name the new content.
- Nothing canonical has been written. No branch, no commit, no push.

---

## 6. Revision 3 — after the Director's Gate 2 conditional approval

| Measure | Revision 2 | Revision 3 |
|---|---|---|
| Existing canonical documents · new | 13 · 1 | 13 · 1 |
| Rows in canonical documents | 63 | 64 (QAM-15b) |
| Template set | v0.4, 28 files | v0.4, 28 files |
| Template rows | 34, plus 3 new files | 44, plus 3 new files (TPL-13, TPL-14a to TPL-14i) |
| Existing template files with content changes · label only | 12 · 13 | 14 · 11 |
| Searches · hits · change hits | 23 · 300 · 6 | 25 · 368 · 17 |

What each amendment changed is in `GATE2_CONDITIONAL_APPROVAL_2026-12-24.md` §2. Wording the Engineer wrote to reconcile is listed in map §K.5.

**Correction to revision 2.** Section 2 above did not list Row RRM-05, and it should have. That row still pointed to the two post-certification routes that ruling 16 had replaced. It is corrected in revision 3. The review package of 16:15 contained the stale row.
