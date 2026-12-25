# Gate Q, cycle 1 — QA Lead adjudication

> From: Friday, QA Lead. To: the Director. Run `SYNC_2026-12-24_cyber-pharma-field-learnings`, 2026-12-25.
> Candidate: `6ac461d3b5cf66b9347f52db85c6e2b25f0142c1` on `docs/sync-cyber-pharma-field-learnings-2026-12-24`. CONTENT_SHA `796c218f43a8fb50e386dfcd2cf77903a52d89f5`.
> Evidence: the QA Executor's package `Gate_Q_6ac461d_Cody.zip`, SHA-256 `eff9bcb4b566eec18063b57b56648a5b07b2a37e6f16648aba2431c1acdf233e`.

## 1. Result of cycle 1

**Not certified yet: FAIL on 3 of 55 criteria. 52 PASS.**

The Engineer's work is not at fault. Every approved word landed exactly where the map put it. The three findings are places where two approved sentences give a cold reader two different instructions. The fix is to the approved wording, so it needs the Director's approval as AMENDED-v2.

## 2. What I verified myself

- I cloned the pushed branch and ran checker version 2 at the same commit. My output is identical to the QA Executor's, line for line: zero failures.
- The four lints pass at the pushed tip with zero findings.
- `origin/main` is still at BASE.
- I read each of the three findings against the pushed text. All three are real.

The QA Executor's 52 PASS results are accepted. His matrix cites path and line for every row, and the rows I spot-checked hold.

## 3. The three findings

| Finding | Criterion | Where | The two instructions | My grade |
|---|---|---|---|---|
| QA-F01 | AC22 | `QAM_PLAYBOOK.md` line 260; `_templates/QAM/QAM_TEST_PLAN.md` line 87 | The playbook says human checks happen in one grouped session. The plan template offers "one session / n sessions" | Confirmed. Low |
| QA-F02 | AC33 | `PROTOTYPING_PLAYBOOK.md` lines 168 to 177 | Step 3 runs a privacy scan program on the real file before the release exists. Step 6 says every program that reads the file must check the release first | Confirmed. Medium, because it is the data protection gate |
| QA-F03 | AC35 | `QAM_PLAYBOOK.md` lines 227, 233 to 236 and 248 | One paragraph lets QA build from manifest-matched copies when the Director commits last. Later lines say QA always builds from the exact bound commits | Confirmed. Medium |

The QA Executor graded F02 and F03 High. I grade them Medium: in each case the text already contains the intended answer, and a careful reader can find it. An agent that applies the words literally cannot, and these documents are run by agents.

## 4. What must become true

The wording is the Engineer's to propose and the Director's to approve. These are the outcomes, with the reading I recommend for each. The policy choice is the Director's.

| Finding | Required outcome | Recommended reading |
|---|---|---|
| QA-F01 | Playbook and plan template state the same session rule | The playbook rule stands: one grouped session. The template placeholder stops offering "n sessions". This is what the Director approved, and both field campaigns ran it in one session |
| QA-F02 | The six steps can be done in order without breaking step 6 | The scan in step 3 runs under its own separate written authorization, bound to the file by SHA-256, and checks that before reading. Step 6 covers every other program |
| QA-F03 | One identity rule for a commit-last run | Under a Director ruling that he commits last, "bound candidate" and "bound commit" mean the content manifest until the commit exists. The default for every other run is unchanged |

Limits on the repair:

- Three small wording changes, in files already on the touch list. No new file in the DocSet, no version change, no new CHANGELOG row, no change to MANIFEST or archives.
- No protected passage of map section L is touched.
- Nothing else is edited.

## 5. Retest

After the repair is pushed, the QA Executor repeats sections 2 and 3 of his instructions in full at the new tip, rereads every changed file, and regrades AC22, AC33 and AC35. I will issue checker version 3 with the approved AMENDED-v2 rows before that run.

## 6. Carried forward, not blocking

- `QAM_PREFLIGHT.md` and `QAM_ENTRY.md` have no fields for a commit-last run. For the QA Lead's adoption review of template set v0.4.
- The earlier notes stand: line 3 notes in two templates, IDs -087 and -103, eight remote branches.
