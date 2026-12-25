# QA Executor instructions — Gate Q, cycle 3 (final consolidated cycle)

> From: Friday, QA Lead. To: Cody, QA Executor. Run `SYNC_2026-12-24_cyber-pharma-field-learnings`, 2026-12-25.
> This package comes to you from the QA Lead through the Director. It is not on the branch yet; it is committed at the closing sweep.

## 1. What happened since cycle 1

- Cycle 1 at `6ac461d`: your findings QA-F01, QA-F02 and QA-F03 were confirmed.
- AMENDED-v2 repaired them and was pushed at `a42fe06`. No separate cycle 2 run was made.
- The Director then issued eight rulings. AMENDED-v3 implements them on the same branch: ABM and APBM adopted, BIM retired, the 10x Lab emptied, one-shot execution and two-shot QAM stated as owning rules.
- Cycle 3 certifies the whole branch: everything up to AMENDED-v2, and AMENDED-v3.

Your lane is unchanged. You may write only `QA_MATRIX.md` and `QA_EVIDENCE/` in the run folder of your clone. You do not edit, commit, push, open a pull request or merge. One continuous run.

## 2. Files in this package

Keep this `QA_LEAD` folder outside your clone, where the Director put it.

| File | Use |
|---|---|
| `ACCEPTANCE_SPEC_ADDENDUM_A1.md` | The criteria for AMENDED-v3: changes to AC1 to AC55, and new AC56 to AC71 |
| `gate_q_check_cycle3.py` | The mechanical checker for this cycle |
| `v3_expected/` | The approved text of the 29 changed or built files. The checker compares against it |
| `SHA256SUMS.txt` | Checksums of everything above. Verify first |

On the branch you still use: `DOCSET_SYNC_ACCEPTANCE_SPEC.md`, `UPDATE_MAP_AMENDED-v3.md`, `GATE_Q_DIRECTOR_RULINGS_2026-12-25.md`, and `SYNC_HANDOFF.md` section 7 for `V3_CONTENT_SHA`.

## 3. Setup

Reuse your clone. Replace `<SHA>` with the tip you read, `<V3_CONTENT_SHA>` with the value in the handoff, and `<PKG>` with the path of this folder.

```bash
cd app-factory-docs-v1-qa
git fetch origin
git rev-parse origin/docs/sync-cyber-pharma-field-learnings-2026-12-24
git checkout --detach <SHA>
git rev-parse origin/main
```

The third line is `QA_START_SHA` for cycle 3. `origin/main` must still be `bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a`.

## 4. Mechanical pass

```bash
R=_AUDIT/SYNC_2026-12-24_cyber-pharma-field-learnings
python -B <PKG>/gate_q_check_cycle3.py --repo . --cand <SHA> --content <V3_CONTENT_SHA> > $R/QA_EVIDENCE/gate_q_check_cycle3.txt; echo "exit $?" >> $R/QA_EVIDENCE/gate_q_check_cycle3.txt
```

```bash
python -B lints/run_all.py > $R/QA_EVIDENCE/lints_cycle3.txt; echo "exit $?" >> $R/QA_EVIDENCE/lints_cycle3.txt
```

- The checker first runs checker version 3 at `a42fe06`. That proves the original map, AMENDED-v1 and AMENDED-v2, including your three repairs.
- Then it compares the candidate with the approved AMENDED-v3 text.
- Expected: zero FAIL. One READ lists every live line that still says BIM; 29 are approved as history.
- Expected lints: four PASS, "38 live docs", exit 0.
- PASS, FAIL, READ and BLOCKED mean what they meant in cycle 1. Confirm any FAIL once by hand. Do not edit the checker.

## 5. Reading pass

Grade AC56 to AC71 from the addendum. Each R needs path and line. Use the four reads in addendum section 3, and trace these cases:

1. **An Engineer on a released ABM.** From the module entry file to the QAM handoff, is there any point where the text tells the Engineer to stop and ask, other than an authorized stop condition?
2. **An APBM campaign of two phases.** Is each phase released separately, and is each executed in one shot?
3. **A QA Executor in Q1, then Q2.** Does anything known and unresolved travel into Q2? In Q2, does one failed criterion end the run?
4. **A failed Q2.** Follow repair and retest on the one QA branch. Who commits? Does any agent mutate Git?
5. **Backend integration work arriving tomorrow.** Starting from the constitution, where is an Architect sent? Does any path still end at BIM?
6. **A FEAT or RRM that used to cite the BIM playbook** for the manager file or the Definition of Done. Does the citation land on a rule that says the same thing?

Then regrade:

- **AC22, AC33, AC35:** your three findings. Trace the cases named in the cycle 1 adjudication and set each to CLOSED or STILL OPEN.
- **AC8, AC9, AC12 to AC14, AC16, AC23 to AC26, AC29:** reread, because AMENDED-v3 touched the files they were graded from. Confirm the earlier rule still reads the same next to the new text.
- Every other criterion of AC1 to AC55 keeps its cycle 1 result if the checker and lints pass, with the changes listed in addendum section 1.

Two sentences that disagree inside the amended scope are an Acceptance Failure. Log the contradiction; do not decide which is right.

## 6. What you return

1. `QA_MATRIX.md` updated: a cycle 3 row in the cycle log; rows AC1 to AC71, none Pending; findings updated, new ones numbered from QA-F04.
2. The two raw outputs.
3. Your recommendation in the five-word vocabulary and the exact `QA_START_SHA`.
4. One ZIP with its SHA-256, for the Director to hand to the QA Lead. Leave the files uncommitted.
