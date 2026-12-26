✅ EXECUTION COMPLETE — run `SYNC_2026-12-26_factory-support-assets`

The branch is built, verified by me, committed and pushed. Nothing touched `main`. No pull request exists yet; that is yours. This run has no independent QA certification, by your one-time exception, and the records say so.

## Your move

Open this link, create the pull request, and merge with rebase-and-merge:

https://github.com/ahmedmusawir/app-factory-docs-v1/compare/main...docs/sync-factory-support-assets-2026-12-26?expand=1

Title:

```bash
docs: factory support assets - benchmarking playbook v1.0, stark-bench v0.2, prototyping templates, doc-sync recipe [SYNC_2026-12-26]
```

Description:

```bash
Run: SYNC_2026-12-26_factory-support-assets. Bounded follow-on to PR #14. Base baae6c9. Content commit 9050748.

DIRECTOR-AUTHORIZED ONE-TIME EXCEPTION to the normal Doc Sync approval and independent QA cycle (ruling of 2026-12-26, quoted in full in the run folder). No Gate 3, no Gate Q. This branch has NO independent QA certification. All verification below is the Sync Engineer's own.

What lands
- BENCHMARKING_PLAYBOOK v1.0, Active, Tier 3 (new canonical document, from the 1.0-DRAFT by 23 exact rows).
- _SKILLS/stark-bench/ v0.2, one unpacked master, reconciled to the playbook: separate Verifier seat, three runs by default with written waivers, required usage readings, run-log embargo, freeze before reveal.
- _BENCHMARKING/examples/CR-BENCH-03/: sanitized example. The campaign report PDF is NOT in this repository.
- _PROTOTYPING/templates/ (CONTRACT, CLOSURE, REGISTER) and _PROTOTYPING/examples/WORKED_EXAMPLE.md.
- PROTOTYPING_PLAYBOOK v1.0 to v1.1: two pointer sentences, no rule changed; v1.0 archived. Closes GAP-2026-12-24-05.
- _RECIPES/JARVIS_RECIPE_FACTORY_DOC_SYNC.md, as received.
- MANIFEST (36 to 37 documents) and CHANGELOG (six rows).

Not applied, by instruction: the prototyping package's own playbook copy and FACTORY_CHANGES.patch.

Engineer's verification at the content commit
- Four lints PASS, 0 findings, 39 files, 37 canonical names. Lints passed before every commit.
- 3 files modified, 18 added, 0 deleted. Every landed blob equals the built file. Archive blob equals the base blob.
- MANIFEST derived fields equal the scan from disk.
- All named paths resolve; one copy of each reusable asset; no archive, PDF, patch or diff published.
- Private-information scan over all published files: no hit.
- Synthetic smoke test of bench.py v0.2: 53 of 53. No real benchmark was run.

Records: _AUDIT/SYNC_2026-12-26_factory-support-assets/ (RUN_SUMMARY.md, DIRECTOR_RULING_2026-12-26.md, ADOPTION_ROWS.md, CONFLICT_REGISTER.md, VERIFICATION_LOG.txt).

Follow-ups, not in this PR: independent read of the playbook and the skill; replace skill v0.1 in the Director's Claude account by hand; delete the merged December branch on origin.

Merge method: rebase-and-merge.
```

## What I did

1. Recorded your ruling word for word, and named each rule it overrides.
2. Moved everything to your folder structure. Prototyping assets are under `_PROTOTYPING/`. The benchmark example is under `_BENCHMARKING/`. The skill holds no examples folder.
3. Deleted the merged December branch locally. Its tree equalled `main`.
4. Created `docs/sync-factory-support-assets-2026-12-26` from `baae6c9` and landed in eight commits, lints before each.
5. Verified the live branch, wrote the records, pushed once.

CHANGES MADE:
- `03_BUILD_METHODOLOGY/BENCHMARKING_PLAYBOOK.md`: new, version 1.0, Active.
- `03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md`: 1.1, two pointer sentences and a history row.
- `_PROTOTYPING/templates/CONTRACT.md`, `CLOSURE.md`, `REGISTER.csv`: new, byte for byte as received.
- `_PROTOTYPING/examples/WORKED_EXAMPLE.md`: new, one persona name replaced by its seat.
- `_BENCHMARKING/examples/CR-BENCH-03/`: new, three files — summary, redacted config, the frozen rubric.
- `_SKILLS/stark-bench/`: new, eight files, version 0.2.
- `_RECIPES/JARVIS_RECIPE_FACTORY_DOC_SYNC.md`: new, byte for byte as received.
- `_ARCHIVE/PROTOTYPING_PLAYBOOK_v1_0.md`: the outgoing version.
- `MANIFEST.md`, `CHANGELOG.md`: updated from disk.
- Run records, `RECOVERY.md`, the session file and the report logs.

THINGS I DIDN'T TOUCH:
- `main`. No push to it, no merge, no pull request.
- Every other tier document, `_SKILLS/factory-docs-update/`, `lints/`, `.github/`, and all December certification records.
- The merged December branch on origin. Your ruling did not mention it.
- Skill v0.1 in your own Claude account.
- The PDF, the source archives and the unsanitized skill diff. They are outside the repo, under `FACTORY_SYNC_REFERENCE\2026-12-26_SUPPORT_ASSETS\`.

## Verification, as it actually went

- Four lints: pass at the base, before every commit, and at the content commit. Zero findings, 39 files, 37 canonical names.
- Live branch check: 28 checks pass. **The first run was 27 pass and 1 fail.** The failing check had counted my own report, which is logged in two folders by standing practice, as a duplicated asset. I narrowed that check to published content and re-ran. No content changed between the runs.
- Private-information scan over every published file, content and records: no hit. It searches for known strings — the two private repository names, their commits and paths, the local user name, e-mail addresses, prices, secret markers. It would not catch a private fact written in other words. I also wrote or read every published file in full.
- Synthetic smoke test of the landed skill: 53 of 53. No model was run.

POTENTIAL CONCERNS:
- **Nobody independent has read this.** Most of the 23 playbook rows are wording I wrote to carry your six decisions through the document.
- **One decision is my reading, not your stated words:** flags raised before the freeze go to the Operator, not the referee. It is four rows, BP-05, BP-12, BP-13 and BP-14. If you disagree, I change them on the branch before you merge.
- The skill has never run a real campaign at v0.2.
- The recipe's own section 15 still names the versioned filename. Left as received.
- The pull request page will show the lint workflow result. Expect green; the local run is.

TESTS TO RUN:
- On the pull request page, check that the base is `main`, that 39 files changed in 8 commits, and that no PDF or zip is listed.
- Optional: `python lints/run_all.py` on the branch.

After the merge, tell me and I will refresh local `main`, delete the run branch and close the records.
