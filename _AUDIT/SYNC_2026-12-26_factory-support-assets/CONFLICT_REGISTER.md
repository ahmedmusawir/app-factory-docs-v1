# CONFLICT REGISTER — BENCHMARKING_PLAYBOOK 1.0-DRAFT against stark-bench v0.1

Run `SYNC_2026-12-26_factory-support-assets`. Written 2026-12-26 by Claudy (Sync Engineer). Status: the v0.2 column was implemented under the Director's final ruling of 2026-12-26 (`DIRECTOR_RULING_2026-12-26.md`). It has not been independently reviewed.

Sources read in full: the supplied playbook draft (741 lines) and every file of the v0.1 skill (`CLAUDE.md`, `SKILL.md`, `README.md`, `scripts/bench.py`, `templates/bench.json`, `templates/TASK_REVIEW.md`, `references/BENCH_LAWS.md`, `references/REFEREE_RUBRIC.md`, `references/VERIFIER_BRIEF.md`). `stark-bench.zip` and `stark-bench.skill` hold the same nine files with the same hashes.

Every row is EVIDENCE unless it says otherwise. "Playbook" means the supplied draft. Section numbers are the draft's.

## A. Conflicts between the playbook and the v0.1 skill

| ID | Subject | Playbook says | Skill v0.1 says | Proposed in v0.2 |
|---|---|---|---|---|
| C-01 | Who verifies | Section 5: the Verifier is its own seat, from a different model family than the referee. "The agent seats never merge." The Marshal never opens a report and never scores. | The Bench Marshal verifies. `SKILL.md` Phase 5: "You write `06_RESULTS\VERDICTS_<TAG>.md`". `VERIFIER_BRIEF.md`: "For the helper agent (Bench Marshal)". `BENCH_LAWS.md` roles: Marshal "verifies claims". | Verification is a separate seat, launched with `Seat: Verifier` in a new session. The Marshal hands over and never verifies. |
| C-02 | Auditor or second referee | Section 8.8: a second referee from a different model family scores every lettered report separately. Both are frozen before either sees the other. | An "Auditor" checks the referee's ratings and arithmetic before reveal (`BENCH_LAWS.md` roles, `REFEREE_RUBRIC.md` step 5, `reveal`: "frozen and audited"). | The auditor seat is removed. `freeze --stream 2` records the second referee's scorecard. |
| C-03 | Runs per contestant | Law 4: three runs minimum. Director's decision: three by default. | One run. `BENCH_LAWS.md`: "WAIVED in v0.1 by operator choice." One run folder per contestant; `start` refuses a second. | `runs_per_contestant` defaults to 3. Run folders `R1` to `R3`. `init` refuses fewer without a written Law 4 waiver. |
| C-04 | Standing waivers | Section 4: a law is waived only by the Operator, in writing, before the first run, per campaign. | Laws 3 and 4 are waived inside the skill itself, for every campaign that uses it. | No standing waiver. Waivers live in the campaign config. `init` requires a baseline contestant or a written Law 3 waiver. |
| C-05 | Usage recording | Stage 4 step 8, section 10 and section 15: meter before and after each run; a missing reading is a GAP. Section 17 item 5: the skill should require it. | `SKILL.md` step 8: "Offer a note". `README.md`: "Optional, and useful for the cost page". | `start --usage-before` and `done --usage-after --tool-version` are required. `NOT AVAILABLE: <why>` is recorded as a gap. |
| C-06 | Run-log embargo | Stage 6 and L-BENCH-002: only lettered files go to the referee before the freeze. The run log breaks blindness. | No warning. `README.md` Step 2: "Paste the output to the referee." Step 4: on NEEDS ATTENTION "paste it to the referee". Both outputs show names; `done` shows sizes beside names. | Every relevant command prints the embargo. The docs forbid sending `00_CONTROL` or command output before the freeze. |
| C-07 | Scoring freeze | Section 8.7 and Gate B7: the scorecard is hashed; the hash, date and scorer model form a freeze record; the key opens only when both scoreboards are frozen. | `reveal --confirm` is the only guard. Nothing is recorded. | New `freeze` command writes `00_CONTROL/FREEZE.json`. `reveal` refuses until streams 1 and 2 are frozen. A correction is a new version with a reason. |
| C-08 | Effort setting | Stage 1: "The effort setting is recorded for every contestant." | The config has no effort field. Effort appears only inside the contestant id. | `effort` is required per contestant and goes into the manifest. `NOT SHOWN BY TOOL` is printed as a gap. |
| C-09 | The rubric and the Marshal | Stage 2: the rubric "is never shown to a contestant or to the Bench Marshal." | `references/REFEREE_RUBRIC.md` ships inside the folder the Marshal reads, with "Do not read ... unless the operator asks you to explain it." | The rubric leaves `references/`. The CR-BENCH-03 original is kept, unchanged, at `_BENCHMARKING/examples/CR-BENCH-03/`. The standing instrument is the playbook's section 9. |
| C-10 | A coached run | Stage 4 table: a content or quality hint makes the run "ASSISTED — NOT RANKED", scored blind, ruled on after the freeze. | `CLAUDE.md`: "Anything more voids the run." `README.md`: "You helped the model by mistake → redo." | No redo. The Marshal records what was typed with `note`. The ruling comes after the freeze. |
| C-11 | A similarity flag | Stage 5: "A flag is not a verdict." A second test, shared long prose lines, decides. The ruling is recorded. | `SKILL.md`: "N% the same → void and redo after finding the leak." `check` needs zero flags. `blind --force` "only if the referee says so". | The script counts shared long prose lines. A leak cannot be cleared. Plain overlap is cleared by the Operator's recorded `rule`. |
| C-12 | Verdict contents | Section 8.4: every verdict carries a justified severity. The verifier also spends a bounded effort on High or Critical defects nobody raised. | `VERIFIER_BRIEF.md`: "Severity view: only if asked". No unraised-defect search. | Both added to the brief. |
| C-13 | Who rules on flags before the freeze | Stage 4: "Flags go to the referee exactly as printed." Stage 5: "The referee rules on it." But Stage 6: nothing with sizes beside names goes to the referee before the freeze. | Same as the playbook's Stage 4: relay flags to the referee. | The playbook contradicts itself here. Proposed: the Operator rules before the freeze; the referee sees the flags with the run log after it. Rows BP-05, BP-12, BP-13, BP-14. **Needs the Director's ruling R-6.** |
| C-14 | Campaign id and bench location | Section 3: `<TASK>-BENCH-<NN>` on the bench folder. Section 6: the bench lives outside every working repository. | Neither is checked. | `init` checks both and stops. |
| C-15 | Project values in the reusable skill | Section 6: "Real paths, URLs and credentials stay in local config." | `templates/bench.json` holds two private repository names, their commits, local paths and the CR-BENCH-03 roster. `SKILL.md` and `README.md` hold the same paths, the roster and tool persona names. | Placeholders only; `init` refuses a config with placeholders. History is kept, redacted, at `_BENCHMARKING/examples/CR-BENCH-03/`. |
| C-16 | Governing references | The playbook is the law for benchmarks. | "Governed by: APP_FACTORY_SKILLS_PLAYBOOK v1.1" (the Hub is at 1.2). `BENCH_LAWS.md` cites "E1_CONSTITUTION-EVAL_DOCTRINE v0.2" and "E3 of the July doc pack". Neither is in the Hub. | Unversioned references to the two Hub playbooks. `BENCH_LAWS.md` points to the playbook for the laws. |

## B. Defects in v0.1 found while reading (not conflicts)

| ID | Defect | Evidence | Proposed in v0.2 |
|---|---|---|---|
| D-01 | Letters run out at 26 reports per specimen. | `bench.py` v0.1: `letter = chr(65 + i)`. Thirteen contestants at three runs is 39 reports. | Labels continue `AA`, `AB`. |
| D-02 | `start --redo` moves the old run to `_VOID` and only then checks whether the bench is already blinded. | `bench.py` v0.1 `cmd_start`: the `KEY.json` check sits after the void. | The blinded check is first. Smoke-tested. |

## C. Where the two already agree (no change)

Pinned clean clones and the hashed task. Fixed kickoff lines and one scripted reply. One fresh folder and one new session. `_VOID` keeps voided runs. Letters drawn per specimen. The key sealed in `05_SEALED`. Name warnings handled by the Operator, not the Marshal. The four verdict names. "No charity, no cruelty." The stop on earlier review output in a specimen. `templates/TASK_REVIEW.md` is carried over byte for byte.

## D. Gaps in the playbook itself

| ID | Gap | Proposed |
|---|---|---|
| GAP-2026-12-26-01 | Section 4 cites "the Factory evaluation doctrine (E1, v0.2)". The Hub does not hold it. | Row BP-03 says so in the sentence. No dangling reference. |
| NOTE-1 | Stage 4 lets sessions overlap in time. Section 10 measures cost as meter-after minus meter-before. Two overlapping sessions on one meter cannot both be measured. | Not changed. Reported for the next revision. |
| NOTE-2 | Section 9 publishes the standing instrument in the Hub, and Stage 2 says the rubric is never shown to the Marshal. | Not changed. The skill no longer ships the rubric; the per-campaign frozen copy stays with the referee. |
| NOTE-3 | Law 3 (baseline first) was waived in CR-BENCH-03 and is not among the Director's six decisions. | The law stands as written. The skill enforces baseline or waiver (ruling R-7). |
