# Director rulings — SYNC_2026-12-26_factory-support-assets

Recorded by Claudy (Sync Engineer). The Director's words are quoted exactly as received. This file is not edited after the checkpoint commit.

## 1. Adoption decisions, in the mission of 2026-12-26 (received before 12:20 +06:00)

> Director's proposed adoption decisions:
>
> - Adopt Tier 3 placement.
> - Three runs per contestant by default.
> - Explicit documented waivers are permitted.
> - Require a different model family for independent
>   verification and prefer an independent vendor.
> - Adopt <TASK>-BENCH-<NN> campaign naming.
> - Reconcile stark-bench for a v0.2 release.

## 2. Final Director ruling (received 2026-12-26, read at 13:50 +06:00)

> TO: Claudy — Sync Engineer
> FROM: Director
>
> FINAL DIRECTOR RULING
>
> All previously approved adoption decisions stand.
>
> I approve the following folder structure:
>
> 03_BUILD_METHODOLOGY/
>     PROTOTYPING_PLAYBOOK.md
>     BENCHMARKING_PLAYBOOK.md
>
> _PROTOTYPING/
>     templates/
>     examples/
>
> _BENCHMARKING/
>     examples/
>
> _SKILLS/
>     stark-bench/
>
> _RECIPES/
>     JARVIS_RECIPE_FACTORY_DOC_SYNC.md
>
> Keep canonical playbooks in Build Methodology,
> supporting assets in their dedicated folders,
> and the complete stark-bench v0.2 skill in _SKILLS.
>
> Reconcile all paths and cross-references.
> Maintain only one copy of each reusable asset.
>
> This is a DIRECTOR-AUTHORIZED, one-time exception
> to the normal Doc Sync approval and independent
> QA cycle.
>
> Do not treat this exception as future doctrine.
>
> Proceed immediately in ONE SHOT:
>
> 1. Create the proposed synchronization branch.
> 2. Implement all approved changes.
> 3. Update MANIFEST and CHANGELOG as required.
> 4. Run all four lints and applicable smoke tests.
> 5. Verify links and scan all publication files
>    for private or restricted information.
> 6. Keep confidential PDFs, source archives and
>    unsanitized diffs outside the public repository.
> 7. Commit and push the completed branch.
> 8. Return the PR creation URL, title and description.
>
> No further routine approval stops.
> No separate Gate 3 or Gate Q campaign.
> No unrelated improvements.
> No push to main.
> No merge.
> Stop only for a genuine blocker.
>
> Record the actual verification results and the
> Director's exception. Do not claim independent
> QA certification.
>
> The Director will create the PR and merge.
>
> PROCEED TO COMPLETION.

## 3. The exception, named (factory-docs-update CLAUDE.md §6)

The ruling overrides, for this run only:

- **D2 and the Gate 1 / Gate 2 stops.** No separate scope approval and no formal UPDATE MAP. The wording record is `ADOPTION_ROWS.md`.
- **D20, Gate 3 and Gate Q.** No acceptance specification by the QA Lead and no verification by the QA Executor. The route would have been LARGE. No Gate Q verdict exists for this run and none is claimed.
- **D18, the Gate 4 stop.** The push of the run branch is authorized in advance.
- **D21 and D10.** A skill folder (`_SKILLS/stark-bench/`) and three new top-level folders (`_PROTOTYPING/`, `_BENCHMARKING/`, `_RECIPES/`) are written inside a sync run.
- **D11, the intake snapshot.** The snapshot is a hash reference only (`INTAKE_SNAPSHOT/REFERENCE.md`), because the ruling keeps source archives out of the repository and allows one copy of each reusable asset.

What these rules prevent: an Engineer approving and certifying his own work. That is exactly what has not been independently checked here. Not overridden: D6 (no write to `main`, no merge), D9 (lints before every commit), D7 archive fidelity, D22 commit hygiene.

## 4. How the Engineer read the ruling (INFERENCE, the Engineer's, not the Director's words)

The Engineer's request of 12:49 asked for nine rulings, R-1 to R-9. The final ruling does not name them. It says "Implement all approved changes" and "No further routine approval stops". The Engineer read that as follows:

| Request | Reading |
|---|---|
| R-1 scope and route | Accepted, with the approval and QA cycle replaced by the exception. |
| R-2 boundary exceptions | Accepted, and widened by the approved folder structure. |
| R-3 recipe filename without a version | Accepted: the ruling names `JARVIS_RECIPE_FACTORY_DOC_SYNC.md`. |
| R-4 prototyping | Home replaced by the ruling: `_PROTOTYPING/templates/` and `_PROTOTYPING/examples/`. The two pointer sentences follow from "Reconcile all paths and cross-references". The one persona-name substitution in the worked example is kept as proposed. |
| R-5 benchmarking playbook rows | Accepted as proposed. |
| R-6 flags before the freeze go to the Operator | Accepted as recommended. **This is the one wording decision the Director did not state in his own words.** It is rows BP-05, BP-12, BP-13 and BP-14. |
| R-7 skill v0.2 | Accepted as proposed. |
| R-8 report PDF stays private; sanitized example | Accepted. The example's home is replaced by the ruling: `_BENCHMARKING/examples/CR-BENCH-03/`. No leaderboard. |
| R-9 cleanup | The merged local branch is deleted. The branch on origin is left alone: the ruling does not mention it. |

If any of these readings is wrong, the correction is a follow-up commit on the run branch before the merge.
