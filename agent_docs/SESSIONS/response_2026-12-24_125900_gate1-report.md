# Gate 1 report — December 2026, Cyber Pharma Field Learnings

Seat: Claudy, Sync Engineer. Run: `SYNC_2026-12-24_cyber-pharma-field-learnings`.

Discovery and intake are complete through Gate 1. Nothing canonical has been written: no branch, no commit, no push. This is a fresh campaign, not a resume. The proposed base is `main` at `bdeaecf`, level with GitHub.

Three things to know first:

- **Python is not installed on this machine**, so the four lints could not run. The lint baseline is inferred, not proven.
- **Six old session files were already deleted from the working tree** before I started. I have not touched them.
- **The journals lean on three documents that are not in the batch.**

## 1. Verified intake inventory

Ten Markdown files, exactly as expected, all read in full: four campaign journals, four doctrine journals, two Prototyping Playbook candidates. The four doctrine journals hold 103 candidate lessons (34, 22, 21 and 26). All eight journals were written from the QA Lead seat.

## 2. Verified external reference inventory

Eight ZIP packages, exactly as expected. All eight pass a full integrity test, as do four ZIPs nested inside the APBM-007B pack. The originals are unchanged, and no embedded script or instruction was run.

- **RRM-002 is complete.** It is small because it is text-only with an empty evidence folder, like its three siblings. It is actually larger than RRM-001.
- **All eight packages are "before" pictures**: the pack as issued, with empty logs and blank result tables. They show how the method was packaged. They cannot confirm how the campaigns ran.
- **The campaigns ran against today's doctrine.** The 18 playbook copies inside the packs are identical to the Hub's live files, so the journals' section citations still point at live text.

## 3. Classification and scope

| Cargo | Class | Treatment |
|---|---|---|
| 4 doctrine journals | Doctrine journal / lesson | 103 entries, one ID each. Every entry is a candidate; Gate 2 decides each one. |
| 4 campaign journals | Supporting record | Preserved as evidence. No doctrine change of their own. |
| 2 playbook candidates | New canonical document | One new document, after your ruling. |

Of the 103 entries, 96 proceed as candidates, 4 wait on a ruling from you, and 3 go back to the project because their own author says they are not for the playbooks.

The entries overlap heavily. I grouped them into 18 themes and found 7 places where a later journal supersedes an earlier one. Each theme will land as one merged statement, not as duplicates.

Provisional impact: about 14 to 18 existing documents, plus one new one. `QAM_PLAYBOOK` takes about forty entries. The others are the QA, RRM, Deployment, Testing, Engineer, Architect, Handoff Package and Software Factory playbooks, and four reference manuals. Up to ten QAM templates may change.

What does not land: Cyber Pharma product, pricing, vendor and people detail, and six rulings the 007A journal itself marks as engagement-specific. The 10x Lab playbooks stay untouched; live doctrine already says ABM and APBM method is outside the Factory DocSet.

## 4. Prototyping Playbook comparison

The two files are not a file and its copy. They are different documents that partly contradict each other.

- **Candidate A** (`PROTOTYPING_PLAYBOOK.md`, 248 lines, "version 0.1 candidate"). Written by the QA Lead from the twelve-prototype campaign. Full lifecycle, checklists, data-release steps, handoff contents. Traceable to the journal and to your rulings. Carries Cyber Pharma specifics.
- **Candidate B** (`PROTOTYPING_PLAYBOOK (1).md`, 57 lines, "v1.0"). Written for the Architect, no author stated. Fully generic. Adds things A lacks: a test for whether to prototype at all, controls for live work, a failure classification, and a transfer step. It cites four companion files that were not supplied.

They disagree on six points. The two that matter most: whether a prototype carries a QA module and gates (A says no), and who freezes the contract (A says the QA Lead writes it; B says the Architect freezes it).

**Recommendation:** one canonical playbook built on A's skeleton with B's unique content merged in, Cyber Pharma specifics generalized, and the full text shown to you at Gate 2. Both originals are preserved unchanged in the audit record.

## 5. Genuine conflicts and missing evidence

- **Conflict with live doctrine.** Two journals record your ruling that the QA Lead instructs the Engineer directly after Q1. Live QAM section 11 and RRM section 9 say the Architect issues the repair instruction.
- **Conflict inside the intake.** One entry is marked CONFLICT by its own author: who owns the QA runtime.
- **Missing: "DC-001" and "DC-002".** Three entries extend the Director-walkthrough rule, but its text is not in the batch, the Hub or any package.
- **Missing: two earlier journals.** The APBM-003 doctrine journal and an Architect-side 007B journal exist only inside the reference packages.
- **Missing: Candidate B's templates and worked example.**
- **Eight templates and one manual** named as homes do not exist in the Hub.

## 6. Recommended decisions

| ID | Decision | Recommendation |
|---|---|---|
| K-01 | Two playbook candidates | Merge into one, as in section 4 |
| K-02 | The six playbook contradictions | A prototype is not a module and has no QAM or gates; the QA Lead drafts and the Architect freezes the contract; lands as version 1.0, Active |
| K-03 | Who owns the QA runtime | The QA Executor owns it; your apps stay up and untouched |
| K-04 | QA Lead instructing both seats | Keep the live default; add the direct mode as an option you switch on in writing per module |
| K-05 | How instructions travel | The file is the record; the full text is also pasted unless the recipient opens the file itself |
| K-06 | Fourteen Stripe, Supabase and React facts | Land as dated field notes, not timeless rules |
| K-07 | Reusable method versus project detail | Apply the filter in section 3; flag every rewording |
| K-08 | Overlapping entries | Later campaign's wording wins; every supersession recorded |
| K-09 | No Python | Install Python 3.12 before Gate 2 |
| K-10 | Six deleted session files | Restore them; removal would be a separate named housekeeping commit |
| K-11 | 10x Lab | Stays standalone; those portions are parked |
| K-12 | Missing documents | Proceed without them, unless you add them to `_INBOX/` first |

K-01 and K-09 to K-12 are needed now. K-02 to K-08 can be ruled now, or at Gate 2 with the wording in front of you.

Also confirmed by your approval: `_INBOX/.gitkeep` is in publication scope and is the only placeholder needed (no other empty folder exists); the reference ZIPs are never committed.

## 7. Proposed campaign route

LARGE, with independent QA, as you instructed. The evidence agrees on nine of ten conditions.

After your approval: intake snapshot, then the propagation search and the UPDATE MAP, then Gate 2. Sol and Cody follow in fresh sessions. One push, only after Gate 4.

## 8. Exact next operator action

Reply "APPROVED with all recommendations", or "APPROVED" plus changes by ID. Say who installs Python. If you want the missing documents in scope, drop them into `_INBOX/` first and tell me.

Detailed evidence is in `_AUDIT/SYNC_2026-12-24_cyber-pharma-field-learnings/`:

- `PHASE_1_SCOPE_AND_DECISIONS.md`
- `PHASE1_LEDGER.md`
- `REFERENCE_INDEX.md`
- `OPERATOR_RECIPE_NOTES.md`

Awaiting your APPROVED on scope and classification.

Do you approve the Gate 1 scope with all recommendations, including restoring the six deleted session files with git restore, and shall I install Python 3.12 on this machine with winget, or will you install it?
