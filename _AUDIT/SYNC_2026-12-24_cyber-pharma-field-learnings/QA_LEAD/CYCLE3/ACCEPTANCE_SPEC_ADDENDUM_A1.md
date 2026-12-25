# Acceptance specification — Addendum A1 (AMENDED-v3)

> Run `SYNC_2026-12-24_cyber-pharma-field-learnings`. Written by the QA Lead (Friday), 2026-12-25, at the Director's instruction: "Friday will update the independent acceptance criteria and dispatch Cody for the final consolidated QA cycle."
> **Adds to** `DOCSET_SYNC_ACCEPTANCE_SPEC.md` (Gate 3 approved 2026-12-24 18:10). That file is not edited.
> **Derived from:** the Director's rulings 1 to 8 of 2026-12-25 (`GATE_Q_DIRECTOR_RULINGS_2026-12-25.md`) and the approved `UPDATE_MAP_AMENDED-v3.md` with its four built files. Nothing is derived from the landed branch.
> **Director approval of this addendum:** given by dispatching the QA Executor with it.

## 1. What changes in the approved specification

AC1 to AC55 stand. They were proven at the cycle 2 tip `a42fe06` and are proven again there in cycle 3 by checker version 3. The Director's rulings supersede these parts:

| Criterion | Was | Now |
|---|---|---|
| AC4, AC40 | `10x Lab/` byte-identical; no tier document names a 10x Lab file | Superseded by rulings 1 and 3. See AC56, AC57, AC61 |
| AC36 | Preserved passages word for word | Stands, except the places the Director authorized in amendment section 6: `DEPLOYMENT_PLAYBOOK.md` lines 31 and 32 (module list and cited source only), and the BIM workflow reference |
| AC37 | No heading change | Stands, except two titles that named BIM, and the new rule headings. No section number changes |
| AC38 | QAM-SR v1.0 byte-identical | Stands, except one cell of SR-7, by Director ruling with the QA Lead's concurrence. See AC69 |
| AC43, AC46, AC53 | 35 documents; lints "37 live docs" | 36 documents; lints "38 live docs" |
| AC44 | One bump and one Version History row per document | Five documents are bumped by this amendment. Eight already bumped keep their version and gain a second row dated 2026-12-25 |
| AC45 | 38 archive files | 48: ten more, all byte-identical to the outgoing files |
| AC47 | 15 new CHANGELOG rows | 15 dated 2026-12-24 and 19 dated 2026-12-25 |
| AC48 | `ABM_PLAYBOOK`, `APBM_PLAYBOOK`, `10x Lab` forbidden in tier documents | The two playbook names are canonical. "10x Lab" may appear only as the reserved research space or as provenance, never as a file path |
| Out of scope | Parked item XB-2026-12-24-01 | Stays parked for the next sync (amendment section 7, choice 10) |

## 2. New acceptance criteria

All are graded at Gate Q in cycle 3. **M** is `QA_LEAD/gate_q_check_cycle3.py` or the lints. **R** is a read, cited by path and line.

| AC | Requirement | Derived from | Evidence | Fails if |
|---|---|---|---|---|
| AC56 | `ABM_PLAYBOOK.md` and `APBM_PLAYBOOK.md` are live in `03_BUILD_METHODOLOGY/`, version 1.1, Active, equal to the approved built files. The experimental originals are in `_ARCHIVE/`, byte-identical. No second active copy exists | Ruling 1; AMENDED-v3 §2, §3 | M | A built file differs, an original changed, or two active copies exist |
| AC57 | No active text classifies ABM, APBM or QAM as experimental, pilot-only, 10x-only or outside the Factory. Their experimental origin is kept only as history or provenance. `SOFTWARE_FACTORY_PLAYBOOK.md` §2.5 states the adoption and the module types | Ruling 1 | M; R: §2.5, both playbook headers, `QAM_PLAYBOOK.md` §1 and §16, `QAM_RISK_REQUIREMENTS.md` §2 | A live rule still treats any of the three as outside the mainstream Factory |
| AC58 | BIM is absent from active methodology. `BIM_PLAYBOOK.md` and the BIM workflow are out of the live tree and archived byte-identical. No live instruction routes an Architect or Engineer into a BIM procedure. Backend integration work is routed to ABM, an APBM phase or another approved type | Ruling 2 | M; R: every remaining BIM line the checker prints | A live line gives BIM as a way to do future work |
| AC59 | History is intact: closed BIM module names, campaigns, evidence, audit records and retrospectives are unchanged, and the change is not a blind text replacement | Ruling 2 | M: unchanged paths; R: the remaining BIM lines read as history | A historical record or module name was rewritten |
| AC60 | No approved doctrine was lost with BIM. `ABM_PLAYBOOK.md` Appendix A carries the shared mechanics unchanged: the manager file, the locked rules, standing Engineer doctrine, contracts and seams, anti-patterns and the Definition of Done. Only the two stage-gate rules are left out. Every citation that pointed to the BIM playbook now resolves | Ruling 2; AMENDED-v3 §7 choice 1, approved | M: references; R: Appendix A against `_ARCHIVE/BIM_PLAYBOOK_v1_1.md` §5, §6 locked rules, §7, §10, §11, §12 | A shared rule other than the two is missing or reworded in meaning, or a citation is dead |
| AC61 | The `10x Lab` folder holds only an empty `.gitkeep` | Ruling 3 | M | Anything else is in it |
| AC62 | One-shot engineering is stated once, as the owning rule at the top of `ABM_PLAYBOOK.md`: the eight-step lifecycle; all twelve blocker categories settled before release; continuous execution after release; the six things the Engineer does not stop for; the authorized stop conditions preserved; no unsafe work, scope expansion, weakened tests or fabricated results; the QAM handoff as part of completion. For APBM the unit is the approved phase, and phases are never collapsed | Ruling 4 | M; R: count the lists against the ruling | An item of the ruling is missing or weakened |
| AC63 | Two-shot QAM is stated once, as the owning rule in `QAM_PLAYBOOK.md` §1. Q1: all fifteen duties; no known unresolved authentication, environment, tooling or access problem carried into Q2; QA Lead approval and Director release under existing rules. Q2: all fourteen parts, continuous; a failed criterion is a finding; only the eight stop types; one complete report | Ruling 5 | M; R: count both lists against the ruling; read against `QAM_PLAYBOOK.md` §8 to §11 | An item is missing, or the rule disagrees with §8 to §11 |
| AC64 | Repair and retest are conditional, in the stated order, and not extra mandatory stages when Q2 passes. Architect and QA Lead boundaries stand, including optional direct routing. The QA Executor never repairs product code. The Engineer never certifies the Engineer's own work | Ruling 6 | M; R: the rule against `QAM_PLAYBOOK.md` §11, §14 and `RRM_PLAYBOOK.md` §9 | A repair round reads as mandatory, or a boundary moved |
| AC65 | One continuing QA branch: the ten steps; no unnecessary repair, disposable or competing branches; the commit-last alternative preserved. In application repositories no agent commits, pushes or merges. The Hub exception is not generalized. `ABM_PLAYBOOK.md` §10, `APBM_PLAYBOOK.md`, `RRM_PLAYBOOK.md` §7, `DEPLOYMENT_PLAYBOOK.md` §3 and `ENGINEER_PLAYBOOK.md` agree | Ruling 7 | M; R: the five places | Any live line lets an agent mutate Git in an application repository, or prescribes a second certification branch |
| AC66 | The one-shot rule reaches the entry points: the constitution §2.5, the Blueprint, the Architect, Engineer, QA, Testing and RRM playbooks, the Recon Questionnaire, the workflow reference, and the templates `CLAUDE.md`, `AGENTS.md`, `QAM_ENTRY.md`, `QAM_PREFLIGHT.md`, `QAM_TEST_PLAN.md`, `PARENT_ENTRY_ROUTING.md`. The Architect must state it in every ABM and APBM module. `QAM_APPROVAL.md` has a field where the QA Lead confirms one-shot design. Each pointer names the owning rule and restates nothing differently | Ruling 8 | M; R: each place | An entry point lacks the instruction, or a pointer says something the owning rule does not |
| AC67 | No live sentence on the ABM, APBM, engineering or QAM path requires an approval, report or permission between approved stages or test groups. FFM approval gates and operator-driven skills are outside the rulings and unchanged | Rulings 4, 5, 8; AMENDED-v3 §7 choice 9, approved | R: search for stop, wait, await, approval, gate in the two playbooks, `ENGINEER_PLAYBOOK.md` §17, `QAM_PLAYBOOK.md`, the templates | A stage-by-stage approval survives on those paths |
| AC68 | Everything approved before the rulings is preserved: mandatory regression, the eight stop types, the mandatory Director walkthrough within Q2, the credential convention, the cosmetic exception, and the QA-F01, QA-F02 and QA-F03 repairs | Director instruction: "Preserve all previously approved work" | M: checker version 3 at `a42fe06`, and exact match of every later change; R: those passages still read the same | An earlier approved rule was weakened by a v3 edit |
| AC69 | In the locked standing requirements, only the SR-7 "Applies to" cell changed, from "BIM / FEAT / FIX touching backends" to "ABM / APBM / FEAT / FIX touching backends". The requirement itself is unchanged | Director ruling of 2026-12-25; QA Lead concurrence | M; R: the row | Any other word in section 1 changed |
| AC70 | Integrity: versions, dates and Version History rows as amendment §5; ten new archives byte-identical; MANIFEST at 36 with rows equal to headers and derived fields equal to a fresh scan; 19 new CHANGELOG rows; four lints pass with "38 live docs"; references and links resolve; no persona or model name; no credential or sensitive value | Director's verify list; AMENDED-v3 §5 | M; lints | Any of these is wrong |
| AC71 | Scope and records: changed paths equal the approved list; the sync skill, lints and CI untouched; frozen records unedited; the amendment, its map entry and the rulings record present; after `V3_CONTENT_SHA` only run records; every content commit names AMENDED-v3; no pull request, no merge, `origin/main` at BASE | Director's execution instructions; AMENDED-v3 §6, §10 | M; R: `origin/main` | An unapproved path changed, or publication went beyond the branch |

## 3. Reads that matter most in cycle 3

1. `ABM_PLAYBOOK.md` and `APBM_PLAYBOOK.md`, whole. They are new to the Hub. Look for any sentence that disagrees with `QAM_PLAYBOOK.md`, `DEPLOYMENT_PLAYBOOK.md` §3 or the one-shot rule.
2. `QAM_PLAYBOOK.md` §1 new rule against §8 to §11 and §14.
3. Appendix A against the archived BIM playbook.
4. Every place the checker lists as still saying BIM.

## 4. Blockers

As in the approved specification, section 6. A contradiction inside the amended scope blocks certification even where every approved word landed exactly.
