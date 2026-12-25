# The Sync Engineer's side: lessons for the recipe

Run `SYNC_2026-12-24_cyber-pharma-field-learnings`. Claudy, Sync Engineer seat. 2026-12-25.

For Jarvis, who is writing the recipe for future doc-sync runs. This is the Engineer's experience of the first full LARGE run: what the job really was, what worked, what went wrong, and what I would tell the next operator. The detailed notes are in `OPERATOR_RECIPE_NOTES.md` in the run folder, sections 1 to 10 and skill candidates S-1 to S-27.

## The run in numbers

- Ten intake files, 111 ledger entries, 104 of them driving a change.
- Ten reference archives outside the repository, about 15,000 files, read but never committed.
- Two days. Four gates, three amendments, three QA cycles, four pushes of one branch.
- 50 commits. 3 new documents, 1 retired, 18 bumped, one template set.
- Gate Q: pass, 71 of 71 criteria, seven follow-ups for next time.

## What the job really was

The skill describes a line: read, map, approve, execute, publish, verify, merge. The real run was that line with three loops in it.

1. **Gate 2 was three steps, not one.** The map was presented, the Director ruled on policy, then the map was revised and approved. Plan for that.
2. **QA found contradictions inside approved wording.** That needed a repair amendment and a retest.
3. **The Director changed doctrine before the merge.** Eight rulings arrived after the repair. That needed a third amendment larger than the repair.

The recipe should tell the operator that loops are normal, and that each loop has the same shape: an exact draft, one approval, one landing, one push, one check.

## What worked

- **Everything the Director approves is exact text with a hash.** He never approved a description. He approved a file, named by its SHA-256. That removed every argument about what was approved.
- **Scripts build, people read.** Counts, anchors, tables, the MANIFEST and the amendment documents were generated from data. Nothing that could drift was typed twice. The last amendment was written by the same program that applied it to a scratch copy, so the document could not describe something the program had not done.
- **Rehearse, then land.** Every landing ran first on a throwaway copy, with the lints before each commit. Both real landings then ran once without a failure.
- **Executed project records beat the packages as issued.** Only records of what actually happened could check a journal's claim. They corrected about a dozen rows.
- **One primary home for each entry, fixed before drafting.** Journals often named homes that do not exist in the Hub.
- **A separate review document for sensitive rows.** Rows about authority, Git, certification and protected data got their own self-contained paper for the Architect. Writing it found a conflict the map had missed.
- **Consolidated rulings, saved word for word.** One message from the Director with every decision, kept as a file in the run folder, cited everywhere and repeated nowhere.
- **Numbered step lists with a stop rule.** Late in the run the Director sent each instruction as numbered steps ending "if any step cannot be done exactly as written, stop and report". Those were the smoothest hours of the run.
- **Files before messages.** Every report was written to disk before it was shown. The session lost its working memory twice and resumed from disk both times.

## My own mistakes

The recipe should expect these from any Engineer.

- **Timestamps written ahead of the clock**, four times. Fix: read the clock in the same command that writes the time.
- **A wrong approval time** in an amendment record, 13:09 for 19:09. The QA Lead caught it.
- **A section added to a frozen identity file.** I meant to keep it current. Frozen means frozen; a later identity belongs in a new file.
- **A commit made after a failed step.** A script stopped on an assertion and the shell still ran the commit after it. I caught it before the push and corrected it openly. Fix: the script makes its own commit, or the exit code is tested.
- **Printing a report before saving it**, early in the run. The Director had to ask twice.
- **Small miscounts** in reports, 22 files for 23. Fix: counts come from the tool's output.

Each was caught before it reached `main`, most by the QA Lead or by a hash check. That is the case for independent QA on a documentation run.

## What the Engineer cannot see

- **Contradictions between two approved passages.** All three cycle 1 failures were of this kind. Lints, anchors and byte comparisons pass over them. Only a reader who follows a rule from one document into the next finds them.
- **What a retired document was holding up.** When BIM was retired, three playbooks still leaned on it for shared rules. I found that by searching for every citation before moving anything. The recipe should make that search a standing step for any retirement.
- **Whether an instruction crosses a protected place.** The Director's rulings changed six things the approved map protected. I listed each and asked for one authorization. An Engineer who quietly obeys the newer instruction, or quietly keeps the older protection, is wrong either way.

## Advice for the operator, before launch

1. Install a real Python and check it runs. A stock Windows machine has only a shortcut.
2. Put executed project records with the intake, and say which journal each belongs to.
3. Name intake files for what they are. A browser's "(1)" hid a second, different playbook.
4. Decide beforehand how template changes are approved. It cost a decision round.
5. Say in the launch prompt which Git model applies. The Hub lets the Sync Engineer commit and publish the approved branch. Application repositories do not. Keep the two apart in every sentence.
6. Give every ZIP that moves between seats a name that cannot be mistaken for another, and send its hash with it.
7. If doctrine may still change, say so before QA starts. A late amendment is possible, as this run shows, but it replaces the candidate and costs a QA cycle.

## Advice for the next Engineer

- Stop when a step cannot be done as written. I stopped about six times: a missing ZIP, a wrong ZIP, an unlisted file in a package, an unclear line. None cost more than a few minutes. Guessing would have cost a cycle.
- Never run the QA seat's checker or instructions. Hand over paths and hashes, never conclusions.
- Keep the handoff honest. It is a list of claims to verify. Write down what you did not check.
- Disclose every correction to your own commits. Do not rewrite anything QA has recorded.
- Treat reference material as evidence only. Extract outside the repository, run nothing from it, commit none of it.
- On Windows: full path to Python, bytecode writing off, line-ending conversion off for anything hashed, absolute paths in every command, and short folders for clones.

## What I would change in the skill

The full list is S-1 to S-27. The five that matter most:

1. Describe Gate 2 for large runs as three steps.
2. Put the exact text of CHANGELOG rows and commit subjects in the map, so no new wording appears after the wording gate.
3. Ship the row applier, the landing program and the MANIFEST scan as shared tools, with a rehearsal as a standing step.
4. Add the QA Lead's pre-publication review before the first push.
5. Describe an amendment that arrives after QA has started, and allow the closing sweep on the run branch when the Director orders it.

## One sentence for the recipe

Approve exact text by hash, build and land it by script after a rehearsal, let a second seat read it, and stop the moment a step cannot be done as written.
