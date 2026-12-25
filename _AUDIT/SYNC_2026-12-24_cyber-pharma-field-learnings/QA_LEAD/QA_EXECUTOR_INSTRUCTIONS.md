# QA Executor instructions — Gate Q verification

> From: Friday, QA Lead. To: Cody, QA Executor. Run `SYNC_2026-12-24_cyber-pharma-field-learnings`, version 2, 2026-12-25, against map revision 3, AMENDED-v1 and BASE `bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a`.
> **Not to be run yet.** Start only after the Gate 4 approval record is on the branch and the branch is pushed. The Director gives you the start message in section 7.

## 1. Your lane

You prove or disprove the 55 criteria of `DOCSET_SYNC_ACCEPTANCE_SPEC.md` at one commit, and send me evidence. You recommend; I decide the verdict.

- **You may write:** `QA_MATRIX.md` in the run folder, and raw command output in `QA_EVIDENCE/` beside it. Nothing else.
- **You may not:** edit any canonical document, template, map, specification, index or archive, not even a typo; commit, push, open a pull request or merge; read the Engineer's `agent_docs/RESPONSES/` or `agent_docs/SESSIONS/` as evidence. The handoff is a claim. Use it to find `CONTENT_SHA`, the disposition table, the parked list and the approval times, and verify each against Git.
- Work in your own clone, never in the Engineer's working folder.
- One continuous run. A failure is a finding: log it and carry on with everything it does not block.

## 2. Setup and preconditions

Replace `<SHA>` with the tip you read and `<CONTENT_SHA>` with the value in `SYNC_HANDOFF.md` section 0. Commands are for Git Bash.

```bash
git clone https://github.com/ahmedmusawir/app-factory-docs-v1 app-factory-docs-v1-qa
```

```bash
cd app-factory-docs-v1-qa
git fetch origin
git rev-parse origin/docs/sync-cyber-pharma-field-learnings-2026-12-24
git checkout --detach <SHA>
git rev-parse origin/main
```

The third line is `QA_START_SHA`. Write it in the matrix header before anything else. `origin/main` must still be the BASE value above. Then confirm the five preconditions of specification section 1. If one is unmet, stop with BLOCKED and name the one thing needed.

Specification identity: the checker prints the specification's SHA-256 with the approval line set back to PENDING. It must be:

`7fb6fd3020b63999444b08706bdafbc64b3c4f6b8132062cc84193b05dbad007`

Checker identity (version 2), from `git show <SHA>:_AUDIT/SYNC_2026-12-24_cyber-pharma-field-learnings/QA_LEAD/gate_q_check.py | sha256sum`:

`bc21d8ed29b30bf509bdad48addd6a250a60e3eeb50a044bc98c87690de031a3`

## 3. Mechanical pass

```bash
R=_AUDIT/SYNC_2026-12-24_cyber-pharma-field-learnings
mkdir -p $R/QA_EVIDENCE
python -B $R/QA_LEAD/gate_q_check.py --repo . --cand <SHA> --content <CONTENT_SHA> > $R/QA_EVIDENCE/gate_q_check.txt; echo "exit $?" >> $R/QA_EVIDENCE/gate_q_check.txt
```

```bash
python -B lints/run_all.py > $R/QA_EVIDENCE/lints.txt; echo "exit $?" >> $R/QA_EVIDENCE/lints.txt
```

What the checker does: it builds the expected text from the approved map and the BASE documents, then compares it with the commit. It reads Git objects, so line-ending settings do not affect it. It writes nothing.

| Word | What you do |
|---|---|
| PASS | Copy as evidence for the criteria it names. If the criterion also asks for a read, it is not finished |
| FAIL | A candidate finding. Confirm it once by hand with `git show <SHA>:<path>` or `git diff`, then log it. If you think the checker is wrong, say so and show why; do not edit it |
| READ | Read every printed line and grade it. Expected ones: new search hits in the 15 CHANGELOG rows, the Prototyping Version History note, the Gate 4 record position, the specification hash |
| BLOCKED | A precondition failed. Stop and report |

Before relying on it, spot-check the checker: pick one archive and one added row, and prove each by hand.

```bash
git rev-parse <SHA>:_ARCHIVE/AUTH_MANUAL_v1_5.md bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a:04_REFERENCE_MANUALS/AUTH_MANUAL.md
```

Expected lint result: four lints PASS, "37 live docs", exit 0.

**What the checker does not cover**, so do these by hand: AC3, AC7 to AC35 for meaning, AC42 beyond names, the publication time in AC52, AC53, AC54, AC55, and the handoff table in AC1.

## 4. Reading pass

This is where a wrong DocSet that passes every mechanical check gets caught. Use the table in specification section 5. For each criterion marked R:

1. Read the whole section at the candidate, not only the added lines.
2. Answer the question in that table in one sentence.
3. Cite path and line for the sentence that proves it, and for any sentence that pulls the other way.

Two sentences that disagree inside the approved scope are an Acceptance Failure, even if both are exactly what the map says. Log the contradiction; do not decide which one is right.

For AC30: the Director approved AMENDED-v1, and the checker proves its eight rows landed word for word. Your part is the read: open `QAM_ENTRY.md` section 3 and `QAM_APPROVAL.md` sections 2 to 4, and confirm that a QA Executor could now record regression results, and that nothing still gives the Q4 dispatch to the Director.

## 5. Bounded probe

After the criteria, spend one short pass on places that restate a changed rule: checklists, quick-reference tables and examples in documents next to the changed ones. Anything outside the approved scope is a Follow-Up Finding, never a failure.

## 6. What you return

1. `QA_MATRIX.md`, from `_SKILLS/factory-docs-update/sync-qa/templates/QA_MATRIX.md`, with one row for each of AC1 to AC55: check, method, SHA, result, evidence, finding. No row left Pending. Results: PASS, FAIL, BLOCKED, or N/A with a reason.
2. Findings `QA-F01` onward, with the fields in the template. Every finding has a path and line or pasted output.
3. The two raw outputs.
4. Your recommendation in the five-word vocabulary, and the exact `QA_START_SHA` tested.
5. One ZIP of those files with its SHA-256, for the Director to hand to me. Leave the files uncommitted; the Director decides who commits them.

For a retest I send the repaired criteria. You always repeat sections 2 and 3 in full at the new tip, then reread every file that changed.

## 7. Start message for the Director to paste, after the Gate 4 push

```bash
PASTE TO: CODY (QA Executor, docs-sync QA)

You are the independent QA Executor for SYNC_2026-12-24_cyber-pharma-field-learnings.
The branch docs/sync-cyber-pharma-field-learnings-2026-12-24 is pushed.
Read these from the pushed branch, in this order:
1. _AUDIT/SYNC_2026-12-24_cyber-pharma-field-learnings/QA_LEAD/QA_EXECUTOR_INSTRUCTIONS.md
2. _AUDIT/SYNC_2026-12-24_cyber-pharma-field-learnings/DOCSET_SYNC_ACCEPTANCE_SPEC.md
Follow the instructions from start to finish in one continuous run.
Do not edit canonical files, commit, push, open a pull request or merge.
Return the package described in section 6 to the QA Lead, through the Director.
```
