# AMENDED-v3 draft: your eight rulings, ready for one approval

Run `SYNC_2026-12-24_cyber-pharma-field-learnings`. Claudy, Sync Engineer seat. 2026-12-25, 12:30.

The draft is written and checked on a scratch copy. I edited no document in the repository, made no commit and pushed nothing. The pushed tip is still `a42fe06`.

One point first: QA-F01, QA-F02 and QA-F03 were already repaired and pushed under AMENDED-v2 before these rulings arrived. This amendment builds on top of that.

## Where the draft is

- **Amendment:** `_AUDIT/SYNC_2026-12-24_cyber-pharma-field-learnings/UPDATE_MAP_AMENDED-v3.md`, with every exact old and new text.
- **Draft SHA-256:** `6fe569ccd0d1d8be724bc0b803765b4b2c67a258b1de02be5c68fa6509b04215`
- **Your rulings, word for word:** `GATE_Q_DIRECTOR_RULINGS_2026-12-25.md`, in the same folder.
- **For the QA Lead:** `C:\Users\The Moose\Downloads\SYNC_2026-12-24_AMENDED-v3_DRAFT_a01.zip`, SHA-256 `6446be7b3fd9a5f41d02ee2bc7a7a543ceaeb77a91af9aa57aca9e63a6167f81`. It holds the amendment, your rulings, the four complete new files and one patch of every changed line.

## What it does

- **ABM and APBM adopted.** Two new playbooks in `03_BUILD_METHODOLOGY/`, both at version 1.1. The experimental originals move unchanged to `_ARCHIVE/`.
- **BIM retired.** `BIM_PLAYBOOK.md` moves to `_ARCHIVE/`. All its active references are reconciled one by one, in 56 edit rows across 23 files. 29 mentions stay, all history or statements of the retirement, and the amendment lists each.
- **10x Lab reset.** It holds only `.gitkeep`.
- **One-shot rule.** One owning rule for engineering at the top of the ABM playbook, in your words. One owning rule for two-shot QA in QAM section 1, also in your words, with the conditional repair chain, the single QA branch and Git authority.
- **Entry points.** Short mandatory pointers in the constitution, the Blueprint, the Architect, Engineer, QA, Testing and RRM playbooks, the Recon Questionnaire, both QA entry templates, `QAM_ENTRY`, the preflight and test-plan templates, the parent entry snippet and the workflow reference. `QAM_APPROVAL` gains a field where the QA Lead confirms the plan is built for one-shot execution.
- **Index.** MANIFEST goes from 35 to 36 documents; CHANGELOG gains 19 rows.

## Checks on the proposed text

- **Lints:** all four pass, now counting 38 live docs.
- **MANIFEST:** every derived field equals a fresh scan.
- **Old text:** every row's old text is found exactly once at the pushed tip.
- **Names:** no persona or model name in any added text.

These are my own checks, not QA.

## The one thing I found that you did not ask for

Three other playbooks rely on BIM for rules every module type shares: the manager file, baseline-first regression, the failure policy, contracts and seams, and the Definition of Done. Retiring BIM without a new home would have dropped approved doctrine.

I carried those rules, unchanged, into a new Appendix A of the ABM playbook and repointed the citations. I left out two BIM rules because your Ruling 4 replaces them: "Stop means stop" between stages, and the anti-pattern "Momentum through a stage gate".

## Protected places your approval would authorize

The approved map protects these, and your rulings require changing them:

1. **10x Lab standalone (K-11):** superseded by Rulings 1 and 3.
2. **Deployment playbook lines 31 and 32 (K-14):** only the module list and the cited source change. The rule stays: agents never mutate Git, the Director does.
3. **The four workflow references (K-04):** one of them, the BIM workflow, is renamed for ABM and APBM and its diagram relabelled. The other three are untouched.
4. **Locked QA standing requirement SR-7:** one cell says "BIM / FEAT / FIX touching backends". Changing it needs the QA Lead's adoption record, or your ruling that the one-cell change stands without one.
5. **Two section titles** that name BIM change. No section number changes.
6. **One bump per run:** eight documents already bumped in this run keep their version and gain a second history row.

I did not touch the sync skill, the lints or the CI, as you instructed.

## Choices I made, which you can change

- **Versions:** both adopted playbooks enter as 1.1, with the originals archived as 1.0.
- **APBM companion files:** the original points to templates that are not in the Hub. I pointed to the ABM playbook's package and templates instead.
- **APBM Git wording:** it allowed an "authorized Git owner" and delegated commits. Under Ruling 7 I named the Director in each place.
- **Director walkthrough:** your Ruling 5 says "where required". The approved QAM text already makes it part of every QAM, so the new rule points to that and does not weaken it.
- **Not changed:** the FFM playbook's own approval gates, because Ruling 4 covers ABM and APBM only.

The full list is in section 7 of the amendment.

## After you approve

I record the approval, then land the whole amendment in one shot: the moves, one commit per document with lints before each, the index, the handoff, and one push of the same branch. The QA Lead updates the acceptance criteria and sends Cody the final cycle. I open no pull request and do no merge.

Cody should not start a cycle on `a42fe06` now, because this amendment replaces it as the candidate.

Do you approve AMENDED-v3 as drafted, including the six protected places and Appendix A, and do you rule that the one-cell change to SR-7 stands, so I can land it in one shot and push the branch `docs/sync-cyber-pharma-field-learnings-2026-12-24`?
