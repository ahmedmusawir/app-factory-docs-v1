🔵 ENTERING PLAN MODE
Task: Factory support asset integration — run `SYNC_2026-12-26_factory-support-assets`

Recon is done and the exact proposed content is built, rehearsed and waiting for you. Nothing is committed, no branch exists, and nothing was pushed. I need nine rulings, in one reply.

## Where we are

- Local `main` is clean and level with `origin/main` at `baae6c9`. PR #14 landed by rebase: `refs/pull/14/head` is `789a4d5`, and its tree equals the tree of `main`.
- Four lints pass at the base: zero findings, 38 files, 36 canonical names.
- All three inputs were read where you put them, outside the repo. `_INBOX/` is not used. Archives were unpacked only in my session scratchpad.
- `stark-bench.zip` and `stark-bench.skill` hold the same nine files with the same hashes.

## Two things you should know first

1. **The Hub is public.** An anonymous read of the remote succeeds. The benchmark report PDF names two private repositories with their pinned commits, lists their open defect families, including security ones, and shows billing figures. It must not be committed. It stays where it is, and I propose a sanitized example in its place.
2. **The playbook contradicts itself in one place.** Stage 4 says flags go to the referee exactly as printed. Stage 6 says nothing with sizes beside names reaches the referee before the freeze. Flags carry both. That is ruling R-6.

## Route

LARGE, on three conditions of the route tree: six intake items (limit is three), a new canonical document, and skill content. I do not propose a downgrade. LARGE means the QA Lead writes the acceptance spec at Gate 3, and the QA Executor verifies after the push.

## 📋 PLAN

1. Record your rulings verbatim, take the intake snapshot, freeze the map — the approved rows become the contract.
2. Hand the frozen package to the QA Lead for Gate 3 — independent review before anything lands.
3. Create `docs/sync-factory-support-assets-2026-12-26` from `baae6c9` and land everything in one shot, by the same script that built the rehearsal — no new wording after approval.
4. Six commits: run-state checkpoint; PROTOTYPING_PLAYBOOK with its templates; BENCHMARKING_PLAYBOOK; stark-bench; the recipe; MANIFEST derived fields. Lints before every commit. No Co-Authored-By trailer.
5. Stop at Gate 4 with the evidence. On your word, one push of the run branch. Then the QA Executor, Gate Q, and your pull request.

FILES TO MODIFY:
- `03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md`: 1.0 to 1.1. Two pointer sentences, in sections 5 and 16, and a history row. No rule changes. Without them the four new files are orphans.
- `MANIFEST.md`: 36 to 37 documents, one new row, one bumped row, four dependency rows, the scan note. Checked against the December run's scan tool.
- `CHANGELOG.md`: five ledger rows and the header date.
- `RECOVERY.md`: refreshed (already done, as a run-state write).

FILES TO CREATE:
- `_RECIPES/JARVIS_RECIPE_FACTORY_DOC_SYNC.md`: the recipe, byte for byte.
- `03_BUILD_METHODOLOGY/_templates/PROTOTYPING/CONTRACT.md`, `CLOSURE.md`, `REGISTER.csv`: byte for byte.
- `03_BUILD_METHODOLOGY/_templates/PROTOTYPING/WORKED_EXAMPLE.md`: as received, with one persona name replaced by its seat.
- `03_BUILD_METHODOLOGY/BENCHMARKING_PLAYBOOK.md`: version 1.0, Active, from the draft by 23 exact rows.
- `_SKILLS/stark-bench/`: eleven files, version 0.2, one unpacked master. No zip, no `.skill`.
- `_ARCHIVE/PROTOTYPING_PLAYBOOK_v1_0.md`: the outgoing version, from the base blob.
- `_AUDIT/SYNC_2026-12-26_factory-support-assets/`: the run records.

FILES I WILL NOT TOUCH:
- The prototyping package's own `PROTOTYPING_PLAYBOOK.md`: it differs from the canonical edition, and the canonical edition stands.
- `FACTORY_CHANGES.patch`: not applied, by your instruction. Five of its eight target documents already point to the prototyping playbook. The Blueprint, the APBM playbook and the Handoff Package playbook do not. I leave that alone and note it for a later intake.
- `CAMPAIGN_JOURNAL.md`, `DOCTRINE_UPDATE_JOURNAL.md`, `SOURCE_INDEX.md`, `QA_REVIEW.md`, the work order, both nested archives: they stay outside the repo.
- `STREAM_ONE_CR-BENCH-03_REPORT.pdf`: stays outside the repo.
- Every other tier document, `_SKILLS/factory-docs-update/`, `lints/`, `.github/`, and all December certification records.
- The December follow-ups QA-F04, QA-F05 and FU-1 to FU-5: not reopened.

## Conflicts between the playbook and the v0.1 skill

Sixteen conflicts and two code defects. The full register, with quotes from both sides, is `CONFLICT_REGISTER.md`. In short, the skill at v0.1 against the playbook:

| ID | v0.1 does | Playbook requires | v0.2 |
|---|---|---|---|
| C-01 | The Bench Marshal verifies claims | A separate Verifier seat, different model family | Own seat, own session |
| C-02 | An auditor checks the referee | A second referee scores separately | Auditor removed |
| C-03 | One run per contestant | Three runs | Three by default |
| C-04 | Laws 3 and 4 waived inside the skill | Waivers per campaign, in writing | Waivers in the campaign config |
| C-05 | Usage note is optional | Meter before and after, or a gap | Required on `start` and `done` |
| C-06 | Tells you to paste output to the referee | Run log embargoed until the freeze | Embargo printed and enforced in the docs |
| C-07 | `reveal --confirm` is the only guard | Hashed freeze of both scoreboards | New `freeze`; `reveal` refuses without both |
| C-08 | No effort field | Effort recorded for every contestant | Required |
| C-09 | Rubric ships in the Marshal's folder | Rubric never shown to the Marshal | Moved to the historical example |
| C-10 | A coached run is voided and redone | Scored blind, shown as assisted, not ranked | Note it; rule after the freeze |
| C-11 | Any similarity flag means redo | A flag is not a verdict; shared-prose test | Script runs the test; Operator's ruling recorded |
| C-12 | Severity only if asked; no extra search | Justified severity always; bounded search | Both in the brief |
| C-13 | Flags relayed to the referee | Contradicts its own embargo | Operator rules — needs R-6 |
| C-14 | Campaign id and bench location unchecked | `<TASK>-BENCH-<NN>`; outside every repo | `init` checks both |
| C-15 | Private repo names, commits, paths, roster in the template | Real paths stay local | Placeholders; history kept redacted |
| C-16 | Cites a versioned playbook and two documents the Hub lacks | — | Unversioned references |
| D-01 | Letters run out at 26 reports | Three runs can mean 39 | Labels continue `AA`, `AB` |
| D-02 | `--redo` voids a run before checking the bench is blinded | — | Check moved first |

## What is already verified

- **Rehearsal on a disposable clone: PASS.** Three files modified, eighteen added, nothing deleted, no archive or binary. Archive blob equals the base blob. Four lints pass on 39 files and 37 canonical names. MANIFEST equals the scan from disk. Every path the new documents name resolves.
- **Synthetic smoke test of `bench.py` v0.2: 53 of 53.** Invented repositories and invented reports only. No model was run and no campaign was started.
- **Not yet done:** the skill has never run a real campaign at v0.2, and nobody independent has read any of this. That is what Gate 3 and Gate Q are for.

ASSUMPTIONS:
1. Your six adoption decisions are final as written in the mission.
2. "Prefer an independent vendor" means a vendor other than the referee's, with no contestant in the field.
3. The skill belongs in this run, although the sync skill normally parks skill work for a separate job.
4. A recipe is not canonical doctrine, so it gets no MANIFEST row.

RISKS:
- Your six decisions are short, and the playbook is long. Most of the 23 playbook rows are wording I wrote to make "three runs" and the other decisions hold together through the roles, the bench layout, scoring and the checklist. Each is marked ENGINEER-PROPOSED. Strike any you dislike.
- The skill change is large: `bench.py` roughly doubles. It is tested only on synthetic data.
- Skill v0.1 is still installed in your own Claude account; I saw it in this session's skill list. I did not touch it. After the merge it has to be replaced by hand.
- The December run's sweep expected a separate closeout branch. I fold that housekeeping into this run instead (R-9).

## The one approval request

| # | Ruling | My recommendation |
|---|---|---|
| R-1 | Scope and route: six intake items, LARGE, base `baae6c9`. This one reply approves scope and the exact rows together | Approve. It overrides the skill's two separate stops; the rows are already exact and hashed |
| R-2 | Boundary exceptions for this run only: a new `_RECIPES/` folder; a new `_SKILLS/stark-bench/` folder; `_INBOX/` unused; the intake snapshot holds only the files cleared for a public repo, and the rest by hash | Approve |
| R-3 | Recipe filename without a version, `JARVIS_RECIPE_FACTORY_DOC_SYNC.md`. Content untouched, so its own section 15 still names the versioned file | Approve. Hub law keeps versions out of filenames |
| R-4 | Prototyping: home `_templates/PROTOTYPING/` for all four files; playbook 1.1 with two pointer sentences; "Frank" becomes "The business owner" in the worked example | Approve |
| R-5 | Benchmarking playbook rows BP-01 to BP-23, version 1.0 Active, including my reading of "independent vendor" | Approve |
| R-6 | Flags raised before the freeze go to the Operator, not the referee (BP-05, BP-12, BP-13, BP-14) | Approve. Otherwise the playbook and the skill disagree on day one |
| R-7 | Skill v0.2 as proposed: Verifier as a second seat in the same skill; baseline or a written Law 3 waiver; rubric out of `references/` | Approve |
| R-8 | The PDF stays private. The sanitized example is `examples/CR-BENCH-03/README.md` plus the redacted config: counts and lessons, no specimen names, no defects, no leaderboard | Approve. Say so if you want the leaderboard in |
| R-9 | Cleanup: I delete the merged local branch; you tell me whether I also delete it on origin; December housekeeping rides in this run's checkpoint commit | Approve the local delete; your call on origin |

Package identity, in `_AUDIT/SYNC_2026-12-26_factory-support-assets/`:

- `PROPOSED_SHA256SUMS.txt` — `d40232bf59ed0c84ff769af9bc295917c9b22d304a4b77c7a3a8befe1aff62ee` (20 files)
- `ADOPTION_ROWS.md` — `daeae370bd51f593c4813253991f3cdaef4e5a2a95ac14073ad31c9661109926` (43 rows, old and new text)
- `STARK_BENCH_v0_1_to_v0_2.diff` — `60d6e7ad224ea338a7175ad82bf3c7490f2d6d0d4e46bb9a6b1707df5190a035`
- Rehearsal tree: `c1a5546a6838cec3bbc1614b084b5b9c0e6ad606`

A reply you can paste:

```bash
TO: Claudy — Sync Engineer
RUN: SYNC_2026-12-26_factory-support-assets
R-1 to R-9: APPROVED as recommended.
R-9 origin branch: [delete it / leave it to me]
Package: PROPOSED_SHA256SUMS.txt d40232bf…f62ee
Proceed to snapshot, freeze and the Gate 3 handoff. Stop at Gate 4.
```

→ Awaiting approval before proceeding.

Do you approve rulings R-1 to R-9 as recommended, so that I record them, take the intake snapshot, freeze the map and prepare the Gate 3 package for the QA Lead — and for R-9, should I also delete the merged branch `docs/sync-cyber-pharma-field-learnings-2026-12-24` on origin?
