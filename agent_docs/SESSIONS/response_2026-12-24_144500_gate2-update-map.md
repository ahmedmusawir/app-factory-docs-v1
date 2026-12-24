# Gate 2 report — the UPDATE MAP is ready for your approval

Seat: Claudy, Sync Engineer. Run: `SYNC_2026-12-24_cyber-pharma-field-learnings`.

Gate 1 follow-through, the supplemental evidence review and the full UPDATE MAP are complete. Nothing canonical has been written: no branch, no commit, no push.

The supplemental evidence did not materially change the approved scope, so I went straight to the map. It produced two new proposals, which are presented for approval and not adopted.

## 1. Gate 1 follow-through

- **Python (K-09):** Python 3.12.10 installed with winget, signed by the Python Software Foundation. The baseline at `bdeaecf` is four lints passing with zero findings.
- **Session files (K-10):** they were removed by a typed command, `del .\session_2026*`. That is not confirmed unintended, so none was restored.
- **Intake snapshot:** ten files copied, identical to the inbox.

## 2. Supplemental evidence

Both archives pass a full integrity test: 15,088 files of real post-execution records across fifteen module folders. `REFERENCE_INDEX.md` now has a Part B for them.

- **Journal check:** 63 entries checked against executed records. None is wholly contradicted; three cite incidents the records do not show. The 26 prototype entries could not be checked, because that campaign's records are in neither archive.
- **Missing records found:** DC-001 (the walkthrough rule) and DC-002 (regression strategy), in the Architect's ABM007 journal. DC-001 is recorded there as a Director-approved requirement for all future QAMs.
- **What the journals left out:** APBM-007B did not end at its certificate. The next day a manual walkthrough found fifteen findings, including a payment defect the QA fixtures had masked.
- **Still missing:** Candidate B's templates and worked example, and the 17 November "QA Lead routes repairs" ruling file.

The evidence corrected about a dozen rows. Three matter:

- One sub-rule is dropped because a recorded Director ruling contradicts it (who may edit a frozen file's header).
- Direct QA Lead routing is narrowed to what the records show: one named module, after Q2 adjudication, Architect copied.
- "Deploy the certified commits, records afterwards" conflicts with RUL-03 and RUL-10 (decision K-15).

## 3. The map

- **Entries:** of 103, 100 land in whole or in part, and 3 go back to the project. Three of the 100 have a part held back: the credential-file rule, the header sub-rule, and a branch rule that is already live.
- **Touch list:** 13 existing documents and 1 new one, 49 rows, no section renumbered.
- **Search:** 20 searches, 211 hits, every one dispositioned. Only two live lines change in place; everything else is added text.
- **Checks run:**
  - Every anchor I cite was machine-checked against the base commit.
  - A throwaway copy with all proposed text added passes the lints for doctrine text.
  - The one probe hit is a template README line, outside the lint scope.

| Document | Rows | What lands |
|---|---|---|
| `PROTOTYPING_PLAYBOOK` (new) | full text | Merged playbook, version 1.0 |
| `QAM_PLAYBOOK` | 23 | Runtime ownership, preflight, one-shot Q2, effects limits, Director session, cleanup, certificates |
| `QA_PLAYBOOK` | 6 | Evidence layers; technical closure is not business validation |
| `RRM_PLAYBOOK` | 5 | Repair instruction contents; customer-feedback work order |
| `SOFTWARE_FACTORY_PLAYBOOK` | 3 | One lab per module; prototype note |
| `ENGINEER_PLAYBOOK` | 2 | Production-build walk, build proof, commit kit |
| `ARCHITECT_PLAYBOOK` | 2 | Pointers only |
| `STRIPE_SUBSCRIPTIONS_PLAYBOOK` | 2 | Seven dated field notes |
| `DEPLOYMENT_PLAYBOOK` | 1 | New section 5.5: deployment bundle, settings, recorder |
| `TESTING_PLAYBOOK`, `AUTH_MANUAL`, `DATABASE_MANUAL`, `STATE_MANAGEMENT_MANUAL`, `UI_UX_BUILDING_MANUAL` | 1 each | Pointers and dated field notes |

`HANDOFF_PACKAGE_PLAYBOOK` gets no change: the rule aimed at it contradicts that package's own design, so it lands in the QAM and Prototyping playbooks instead.

## 4. The Prototyping Playbook

Of 557 sentences and table cells, 490 are verbatim from the two candidates and 67 are mine. All 67 are listed for you, and 24 of them are only headings, header lines and renumbered references.

The six contradictions are shown side by side in `D_PROTOTYPING_PLAYBOOK.md`:

1. **Module status:** a prototype is not a module; it is verified against its contract without full QAM certification.
2. **Contract:** the QA Lead drafts, the Architect freezes.
3. **Naming:** the permanent name is the identity; numbers are fixed aliases.
4. **Dispositions:** Candidate B's four dimensions, carrying every value from Candidate A, plus FAIL.
5. **QA Executor:** assigned only when needed.
6. **Version:** 1.0, Active.

## 5. Decisions needed

"APPROVED with all recommendations" accepts the right-hand column.

| ID | Question | Recommendation |
|---|---|---|
| K-13 | D-16 moves the QA credential file out of the repository. Live doctrine says the opposite, including a locked standing requirement. | Defer to the QA Lead's adoption record |
| K-14 | `DEPLOYMENT_PLAYBOOK` says Hub Git mutations are Director-only "for this sync"; the skill and your launch prompt say I do them. | Confirm I perform this run's Git work |
| K-15 | "Deploy certified commits, records afterwards" conflicts with RUL-03 and RUL-10. | Land it as a second recorded way |
| K-16 | A field note says a sign-in link's GET must not redeem; the Auth manual's own example does. | Land the note with the conflict stated; park the route |
| K-17 | The commit kit has the Engineer rehearse Git commands in throwaway clones. | Approve; real repositories stay Director-only |
| K-18 | Every template file is labelled "QA Lead accepted". | Land set v0.4, labelled Director-approved and not QA-Lead-reviewed |
| K-19 | The six session files you deleted. | One housekeeping commit at closeout |
| K-20 | Status of the new Deployment section 5.5. | RULED, by your approval |
| K-21 | Your K-02 phrase versus Candidate A's stronger "no QAM, no Gate Q, no Gate D". | Keep Candidate A's sentence |
| K-22 | "Stage 0" already means recon elsewhere; one journal sentence contradicts the Engineer stop-and-ask rule. | Keep the name with a clarifier; drop the sentence |
| K-23 | Seat word in the `QA_PLAYBOOK` rows. | "Operator", that document's own word |
| SA-1 | DC-001: a mandatory human walkthrough inside Q2. | Approve |
| SA-2 | DC-002: regression coverage in every QAM. No pack exists yet. | Defer |

K-18 is the largest: it adds 26 template rows, relabels all 25 template files and archives set v0.3. The alternatives are to bring the QA Lead's acceptance first, or to park the template rows.

Eight rows widen authority or touch a high-risk area. They are listed in map section K and are approved with the map unless you strike them. The three most significant:

- A standing authority for the Executor during a retest.
- A route that lets a named post-certification change merge uncertified under your written acceptance.
- The real-data release gate extended from prototypes to modules.

## 6. Route and next action

LARGE, with independent QA. After your approval I freeze the map. You then launch Sol in a fresh session for the acceptance spec (the launch line is in `OPERATOR_RECIPE_NOTES.md`), and I wait for Gate 3 before executing.

Start with `UPDATE_MAP.md` in `_AUDIT/SYNC_2026-12-24_cyber-pharma-field-learnings/`. The exact wording is in `UPDATE_MAP_WORDING/`, one file per document, and the new playbook's full text is in `PROPOSED_CONTENT/`.

Awaiting your APPROVED on the UPDATE MAP.

Do you approve the UPDATE MAP with all recommendations, including my performing this run's Git work (K-14), landing template set v0.4 under the Director-approved label (K-18), and recording the six session-file deletions in one housekeeping commit at closeout (K-19)?
