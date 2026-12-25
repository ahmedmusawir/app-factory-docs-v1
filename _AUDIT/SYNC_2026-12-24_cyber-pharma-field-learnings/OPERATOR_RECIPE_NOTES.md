# OPERATOR RECIPE NOTES — running log for `AI_Augmented_Recipe_Factory_Doc_Sync.md`

> **Status:** LIVING — appended at each phase; consolidated into one operator lessons report at closeout.
> **Run:** SYNC_2026-12-24_cyber-pharma-field-learnings · **Seat keeping it:** Claudy (Sync Engineer)
> **Purpose:** what an operator actually has to do, on Windows, to run a Factory doc sync from a fresh clone, so that a future operator can be walked through it from one Markdown file.

## 1. Actual operator startup procedure (as it happened)

1. Fresh `git clone` of the Hub on Windows (folders stamped 11:11).
2. Created `_INBOX/` by hand (it does not exist after a clone — see §2) and dropped ten Markdown files in it.
3. Put eight reference ZIPs in a separate folder OUTSIDE the repository: `C:\_MY_PROJECTS\FACTORY_SYNC_REFERENCE`.
4. Opened Claude Code in the clone root, with the reference folder added as an additional working directory.
5. Pasted one launch prompt: the standard activation line, a seat line, and ten numbered sections of scope.

## 2. Windows-specific requirements found

| # | Finding | Consequence | Fix for the recipe |
|---|---|---|---|
| W-1 | Python is not installed. `python` and `python3` resolve to the Microsoft Store alias, which only prints an install hint and exits 9009. `py` does not exist. | The four doctrine lints cannot run. The skill requires a lint baseline at discovery and a lint run before every commit. | Prerequisite check in the recipe: `python --version` must print a real version (3.12 matches CI). Install before launching. |
| W-2 | `core.autocrlf=true` on this clone. | Working-tree files are CRLF; Git blobs are LF. A byte diff reports false differences. | Already handled by the skill (Git-object comparison). Any ad-hoc comparison must normalize line endings first. |
| W-3 | Empty folders are not tracked by Git. `_INBOX/` was absent after the clone. | Operator had to know to create it. | `_INBOX/.gitkeep` (in this run's proposed scope). |
| W-4 | Two shells are available to the agent (PowerShell 5.1 and Git Bash). Git Bash supplies `unzip`, `sha256sum`, `tar`. | Archive integrity and hashing worked without installing anything. | Recipe note: Git for Windows is a prerequisite; it brings the archive tools. |
| W-5 | A file name with a space and parentheses arrived in the inbox: `PROTOTYPING_PLAYBOOK (1).md` (a browser duplicate-download name). | Two different documents looked like a file and its accidental copy. They are not copies. | Recipe note: rename downloads to say what they are before dropping them in `_INBOX/`; never rely on `(1)`. |
| W-6 | `RECOVERY.md` in the clone still described the previous campaign on a Linux machine. | Harmless (the skill treats it as advisory) but confusing to a human reader. | Recipe note: ignore `RECOVERY.md` content from a prior machine; the agent verifies against Git. |

## 3. Intake preparation — what helped and what did not

- Helped: all cargo in one folder; reference material outside the repository; the launch prompt stated the expected counts, so the inventory could be verified against a claim.
- Helped: the launch prompt said not to trust filename, timestamp or size for the two playbooks.
- Did not help: no provenance for `PROTOTYPING_PLAYBOOK (1).md` (no author, no source campaign in the file).
- Did not help: the journals cite predecessor material that was not in the batch (see ledger GAP-01, GAP-04, GAP-05). A one-line "what these documents depend on" check before launch would have caught it.

## 4. Successful activation prompt (shape)

```bash
Go read _SKILLS/factory-docs-update/CLAUDE.md and follow it.

SEAT: Sync Engineer
<campaign name, environment>
<scope sections: objective, intake location and expected inventory, external reference
 location and expected inventory, special instructions, route, Git authority, closeout>
BEGIN NOW — complete startup, discovery and intake through Gate 1.
```

Observed: the activation line plus a seat line was enough for seat resolution. "Route this LARGE" was honoured as an Operator escalation (the evidence also routes LARGE on its own).

## 5. Mandatory approval gates (operator's view) — status in this run

| Gate | What the operator approves | Status |
|---|---|---|
| Gate 1 | Scope and classification; the decisions in the Gate 1 package | APPROVED 2026-12-24, with twelve rulings and a supplemental evidence task |
| Gate 2 | The UPDATE MAP: exact docs, placements, wording, route | Presented; policy rulings; Architect review; CONDITIONAL APPROVAL (all 2026-12-24). Revision 3 returned with its checksum for the Director's final word. |
| Gate 3 | Sol's acceptance spec (fresh session) | not reached |
| Gate 4 | Publication (the one push) | not reached |
| Gate Q | Sol's verdict after Cody's verification (fresh sessions) | not reached |
| Merge | Tony creates the PR and merges (rebase-and-merge) | not reached |

## 6. QA handoffs

(to be completed at Gate 2 → Sol, and Gate 4 → Cody. Independent QA has NOT been started: the Director's instruction is to stay at Gate 2 until the map is approved.)

Rule for every handoff: each QA seat starts in a fresh session and reads the disk, not a summary from the Engineer. The Engineer hands over paths and hashes, never conclusions. Prompts given to the Director are in fenced bash code blocks, because his screen reader handles those best.

What Sol will need, already on disk: the map set (`UPDATE_MAP.md`, `UPDATE_MAP_WORDING/`, `PROPOSED_CONTENT/`, `INTAKE_ENTRIES.json`, `PROPAGATION.tsv`, `SEARCH_QUERIES.json`), the rulings file and the intake snapshot. Sol's launch line (fresh session):

```bash
Go read _SKILLS/factory-docs-update/CLAUDE.md and follow it.
Seat: QA Lead (Sol). Run: SYNC_2026-12-24_cyber-pharma-field-learnings. Derive the acceptance spec.
```

## 7. Git publication and merge procedure

As it happened, 2026-12-25:

1. Gate 4 was approved on a condition: three record fixes from the QA Lead's pre-publication review, in one records-only commit. Then the approval record commit, then the first push.
2. Every later push was ordered by the Director in one written message with numbered steps and the line "If any step cannot be done exactly as written, STOP and report. Do not push." Four pushes in all: Gate 4, the cycle 1 repair, AMENDED-v3, the closing sweep.
3. Each message named an input ZIP and its SHA-256. The Engineer checked the hash and the inner checksum list before opening anything.
4. The Engineer reported the pushed tip and the content SHA after each push. The Director alone opens the pull request and merges.

## 8. Cleanup and recovery

- The closing sweep ran before the merge, on the run branch, by the Director's instruction, so that one pull request carries the doctrine and every record. The skill puts it after the merge on a second branch.
- Each inbox file was compared with its committed snapshot copy before it was removed. `_INBOX/.gitkeep` stays.
- The session survived two context compactions. What made that safe: the run folder, the handoff and `RECOVERY.md` were updated at every transition, and every report was a file before it was a message.

## 9. Problems encountered and their solutions

| # | Problem | Solution |
|---|---|---|
| P-1 | Six tracked session files were already deleted in the working tree before the session began. | Not touched. Raised at Gate 1 for an Operator ruling (keep deleted as a named housekeeping commit, or restore). |
| P-2 | No Python, so no lint baseline. | Raised at Gate 1. Baseline is inferred from the prior run's independent check, and marked as inference until Python is available. |
| P-3 | Roughly 380 files inside the reference packages — too much to read in one session's working memory. | Four read-only helper agents read the packages in parallel and wrote notes to temporary storage outside the repository; the main session read all ten intake documents itself. |
| P-4 | The shell's working directory moved when a command changed into the reference folder. | Every later command used absolute paths or changed back explicitly. |
| P-5 | The run has 103 journal entries; the skill's ID template shows two digits. | Used three digits (`IN-2026-12-24-NNN`) and flagged it. |

## 9a. The supplemental reference workflow (added after Gate 1)

What happened: the Gate 1 report said the eight reference packs were all "before" pictures and that three documents the journals depend on were missing. The Operator answered Gate 1 with an approval, twelve rulings, and two more archives of executed project records (15,088 files, about 494 MB uncompressed) to inspect before the map.

What worked, in order:

1. **Inventory first, without extracting:** size, modification time, SHA-256, a full CRC test, a check for unsafe paths, and a folder-by-folder file count taken from the archive listing.
2. **A direct search for the missing records before any deep read.** One search across the extracted text for the missing labels found them in 25 files and told the helpers exactly where to look.
3. **One helper per module group, with the same brief:** separate completed evidence from scaffolding and blank templates; compare prescribed method, actual execution and the submitted journal; check the journal entry by entry (corroborated / partly / contradicted / not evidenced); list lessons the journal does not carry; never copy a secret or a personal address.
4. **The Engineer re-read every passage the map relies on** (the recovered decision text, its status lines, the ruling rows) instead of quoting a helper.
5. **Results went to three places only:** corrections into the affected map rows; found and not-found records into `REFERENCE_INDEX.md` Part B; new policy proposals into one scope amendment presented for approval.

What it changed: no approved entry was wholly contradicted, but about a dozen rows were corrected, one sub-rule was dropped because a recorded Director ruling contradicts it, and one rule the journal called "ruled" turned out to rest on its own author's amendment.

Lesson for the recipe: **ask for executed records at the start, not after Gate 1.** As-issued packs show how a method was packaged; only executed records can check a journal.

## 9b. Problems met in Phase 2, and their solutions

| # | Problem | Solution |
|---|---|---|
| P-6 | Python was absent. | Operator authorized `winget install --id Python.Python.3.12 --exact --scope user`. The interpreter is called by full path because an already-open shell still finds the Store alias first. |
| P-7 | The lint runner left a `__pycache__` folder inside `lints/`. | Removed at once; later runs set `PYTHONDONTWRITEBYTECODE=1`. |
| P-8 | Intake files arrived with Windows line endings; a normal commit would store different bytes than were received. | The snapshot will be staged with `git -c core.autocrlf=false add`, so a QA seat on any machine can verify the received hashes. |
| P-9 | 103 entries aimed at about fifteen documents; journal-named homes were often wrong (a "handoff" playbook that governs something else; a manual and eight templates that do not exist). | One primary home per entry, fixed in a written allocation before any wording was drafted; every named home checked against the live document's real subject. |
| P-10 | Too much wording to draft in one working memory. | The Engineer drafted the four core playbooks and the new document; three helpers drafted outer documents to a fixed row format; every helper draft was reviewed and corrected before it entered the map. |
| P-11 | Hand-kept counts drift. | The ledger, touch list, search results and every count in the map are generated by a script from the row files; the merged playbook's sources are classified sentence by sentence by a script. |
| P-12 | Line anchors can be wrong. | Every anchor, heading and header line cited in a row was machine-checked against the base commit. |
| P-13 | Would the new text fail the lints? | A throwaway copy of the live tree, outside the repository, with the new document and every proposed block added, was linted before Gate 2. |
| P-14 | The template set carries a "QA Lead accepted" label and locked standing requirements. | Not resolved by the Engineer: put to the Operator (K-13, K-18) with three options each. |
| P-15 | A live playbook row says Hub Git mutations are Director-only "for this sync"; the skill and the launch prompt say otherwise. | Put to the Operator (K-14) before any Git mutation. |
| P-16 | The Operator asked mid-run for reports to be saved in `agent_docs/SESSIONS/`. | Done from that point; also still saved in `agent_docs/RESPONSES/` because the root protocol requires it. Raised as an open question. |

## 9c. What the Gate 2 decision round taught (added 2026-12-24)

**The shape of Gate 2 in a large campaign.** It was not one approval. It was three steps: (1) the Engineer presents the map with its open decisions; (2) the Director rules on policy, in one consolidated message, and says plainly that this is not approval of the map; (3) the Engineer revises the map in one pass, the Architect reviews the sensitive rows, and only then does the Director approve. Plan for all three.

**Consolidated Director decisions.** One message with every ruling, each tagged with its decision ID, worked well. The Engineer saved it word for word in the run folder (`GATE2_POLICY_RULINGS_2026-12-24.md`) with one register table: decision, ruling, where it is applied. Every later document cites that file instead of repeating the rulings.

**Original build packages and executed modules are different evidence.** The packs as issued show what was asked for. The executed project records show what happened. Only the second can check a journal's claim. In this run the executed records corrected four rows and supplied two items the journals did not contain (the Director walkthrough and the regression requirement). Supply both, in separate folders, and say which journal each belongs to.

**Temporary external reference directory.** Reference ZIPs stay where the operator put them, outside the repository. The Engineer extracts them into a session temporary folder outside the repository, never runs anything from them, records size, date and SHA-256 before and after, and removes the extraction at closeout. Nothing from them enters Git.

**Before-and-after evidence comparison.** For each journal entry the Engineer recorded: what the journal says, what the executed records show, and one of four results (corroborated, partly, not evidenced, contradicted). An entry marked "ruled" in a journal was checked for the ruling itself. One such entry turned out to rest on an amendment written by the seat that proposed it; that became a decision for the Director instead of a silent change.

**Permanent reference inventory.** `REFERENCE_INDEX.md` in the run folder is the lasting record of every external package: name, size, dates, hash, integrity result, what was inspected, what was not, and what it can and cannot support. It is committed. The packages are not.

**Windows setup and troubleshooting.**

- Install a real Python 3.12 before launch (`winget install Python.Python.3.12`). The `python` command on a stock machine is only a Store shortcut.
- Run Python with `-I` on anything that reads extracted material, and with `-X utf8` when output contains arrows or dashes; the default console encoding fails on them.
- Set `PYTHONDONTWRITEBYTECODE=1` so a lint run leaves no cache folder in the repository.
- The clone converts line endings. Stage the intake snapshot with conversion off, or its hashes will not match the ones recorded at Gate 1.
- Use absolute paths in every command. A changed working directory caused several small errors.

**Regression requirements.** The Director overrode the Engineer's recommendation to defer the regression requirement. What made it fit in one pass: check what the doctrine already says first (it had the rules, but no place to write a plan, a coverage matrix or results); add the missing pieces as templates; point to the existing rules instead of repeating them; reconcile, line by line, any earlier wording by another seat. Future campaigns: when a requirement arrives late, ask "what already exists" before drafting.

**Two Git authority models — keep them apart.**

- In an application repository, every Git change is the Director's. Engineers and QA Executors read only. An Engineer may rehearse commands in a throwaway, isolated clone, never in the real repository.
- In the Doctrine Hub, the designated Sync Engineer prepares the branch, stages, commits and publishes the approved branch after Gate 4. The Director alone opens the pull request and merges. No agent pushes to `main`.
- The Hub exception must never be carried over to application work. The Deployment Playbook's own matrix row was out of date on this point and is corrected in this campaign.

**Sensitive rows get their own review document.** For rows that touch authority, certification, Git, deployment or protected data, the Engineer writes one self-contained document: the live wording, the wording first proposed, the wording now proposed, what changes in practice, who may do what before and after, limits, conflicts, evidence, a recommendation and the question left for the Director. Quotations are pulled by script, not retyped. Preparing it found one real conflict that the map had missed (a template line that contradicts a proposed rule).

**Delivery package.** One ZIP to the Director's Downloads folder, with an inventory and SHA-256 checksums inside. It leaves out: external reference payloads, credentials, customer information, the raw intake snapshot, and anything unrelated.

**Prompt for the Architect's review** (give it together with the ZIP):

```bash
You are Jarvis, Chief Architect seat, AI App Factory.
Open JARVIS_GATE2_SENSITIVE_ROWS_REVIEW.md from the attached package.
It is self-contained. Do not change any file. Do not approve the map; the Director does that.
For each of the eight sensitive rows and the seven additional rows, answer
CONFIRM, AMEND (with the exact replacement words) or STRIKE, using the reply form in section 6.
Answer the five open readings where you have a view.
Return only the completed reply form.
```

## 9d. Conditional approval at Gate 2 (added 2026-12-24)

- **An approval "subject to amendments" does not freeze the map.** The skill has the Director approve every word the Engineer adds. Reconciling an amendment adds words. So the Engineer applies the amendments, returns one exact revision with a checksum, and the Director approves that. Allow for one short extra message.
- **To save that message next time:** ask the Engineer to draft the reconciling rows for each option before the Architect's review, so the approval already covers them.
- **One ruling can touch many lines.** "RELEASED FOR Q4 is a QA Lead state" changed nine places in six templates. Search first, then edit.
- **Re-read pointers after a rule is replaced.** One pointer in another playbook still described the replaced rule. Lints and anchor checks passed over it; reading every landing block for the old idea found it.
- **Gate 3 needs the same clone.** The run folder is not committed until execution starts, so the QA Lead's fresh session must open in this folder, not in a new clone.

## 9e. Phase 4: landing the approved rows (added 2026-12-24)

- **Two programs did the work.** One builds every file from its baseline copy and the approved rows, and stops if any anchor is not where the map says. One makes the commits, with the lints and the archive proof before each.
- **The whole sequence was rehearsed in a throwaway clone first.** All 19 commits passed there, then ran once on the real branch.
- **Windows path length.** The first rehearsal clone failed: this repository holds paths of 188 characters. Clone to a short folder, or set `core.longpaths` to true.
- **The clean-tree guard worked.** It stopped the failed rehearsal at the first unexplained path.
- **"Governed by" counts as declared.** The MANIFEST dependency map reads it as well as "Pairs with" (`BIM_PLAYBOOK`). A scan that reads only "Pairs with" reports a false difference.
- **CHANGELOG wording was not in the map.** The map fixed the format and the IDs, not the words. They had to be written at execution and shown at Gate 4.

## 9f. Gate 4 to Gate Q (added 2026-12-25)

- **A pre-publication review by the QA Lead paid for itself.** It found three record errors before the first push: a section the Engineer had added to a frozen identity file, a wrong approval time, and an out-of-date QA Lead folder.
- **Name the ZIP exactly.** Two stops came from ZIP names: the reply had not been saved yet, and then the Engineer's own outgoing ZIP was offered in its place. The hash check caught both. Give outgoing and reply ZIPs names that cannot be confused.
- **Write the clock time you read, not the time you expect.** Four timestamps were written a few minutes ahead of the clock and had to be corrected. Read the clock in the same command that writes the time.
- **A chained command can commit after a failed step.** One script stopped on an assertion and the shell still ran the commit that followed. It was caught before the push. Let the script make its own commit, or test the exit code.
- **Cycle 1 failed on wording the Director had approved.** All three findings were contradictions between two approved passages. Lints and anchor checks cannot see that; a second reader can.
- **A late doctrine change is best handled as one amendment built by script.** The Director's eight rulings arrived after the repair. One data file held every operation and every exact text. One program applied it to a scratch copy of the pushed tip, ran the lints and the MANIFEST scan, and wrote the amendment from what it had actually done. A second program rehearsed the 20 commits on a scratch copy, then made them. The QA Lead compared the committed files with the approved text byte for byte.
- **Retiring a document needs a search for what leans on it.** Three playbooks cited the retired one for shared rules. Those rules needed a new home before the citations could move.
- **List the protected places an instruction overrides.** The rulings changed six things the approved map protected. Naming each one in the amendment let the Director authorize them in one line.
- **Unlisted files in a package are a stop.** A compiled Python cache file arrived inside a QA package, absent from its checksum list. The Director ruled it out of the repository.

## 10. Opportunities to simplify future campaigns

1. A pre-launch checklist the operator runs once: Python present; `_INBOX/` present; every file in `_INBOX/` named for what it is; every document the journals cite is either in the batch or deliberately left out.
2. Journals written to a common entry shape (ID, status word, proposed rule, named homes, evidence) made entry-level classification fast. Three of the four journals share it; make it the standard.
3. Ask journal authors to name Hub homes that exist. Eleven named homes in this batch are not Hub documents or templates.
4. State the precedence rule for overlapping journals in the launch prompt. This run's ruling: a later entry replaces an earlier one only where evidence supports it; recency never overrides an explicit Director ruling.
5. Supply executed records with the intake, and say which journals they belong to.
6. Ask each journal author to mark, per entry, whether a "ruled" status rests on a Director ruling file and where that file is. Several "ruled" entries here could not be traced to one.
7. Decide before launch how template changes are approved (QA Lead acceptance, or Director approval with an honest label). It cost a decision round here.
8. Keep `_INBOX/` file names descriptive; a browser's "(1)" suffix hid a second, different playbook.

## Skill improvement candidates (recorded separately — NOT applied in this campaign)

Target: `_SKILLS/factory-docs-update/` (cross-boundary item XB-2026-12-24-04).

| # | Candidate | Why |
|---|---|---|
| S-1 | Exempt `_INBOX/.gitkeep` from the cargo scan and from the "inbox must end EMPTY" sweep rule. | With the placeholder in place, a literal reading classifies it as cargo and removes it at sweep. |
| S-2 | Add a Windows prerequisite to the README: a real Python on PATH; name the Microsoft Store alias trap. | The lint baseline step silently has no interpreter on a stock Windows machine. |
| S-3 | Say what to do when the lint baseline cannot be captured at discovery (GAP, inferred baseline, hard requirement before Gate 2). | The skill assumes the lints run. |
| S-4 | Allow three-digit run-scoped IDs. | Campaign-size intakes exceed 99 items. |
| S-5 | Name the pre-Gate-1 durable-folder drafts (ledger, reference index) as permitted run-state writes. D10 allows durable-folder writes in any phase; D2's examples list only post-Gate-1 drafts. | Removes a doubt about where Gate 1 evidence may be kept. |
| S-6 | Add a standing place for external reference material: a `REFERENCE_INDEX.md` in the durable folder, with hash, size, dates, inspection limits. | This campaign needed it; the skill has only `INTAKE_SNAPSHOT/REFERENCE.md` for oversized cargo. |
| S-7 | Add a rule for journal entries whose status is "candidate" (not yet approved): Gate 1 admits, Gate 2 approves per entry. | The taxonomy's class 2 describes entries "approved for doctrine"; these arrive unapproved by design. |
| S-8 | Add a rule for two cargo units that claim the same canonical name. | Today it falls under BLOCKED by inference. |
| S-9 | Say how the intake snapshot keeps received bytes on a `core.autocrlf=true` clone (stage with conversion off). | Otherwise the committed blobs differ from the hashes recorded at Gate 1. |
| S-10 | Allow the UPDATE MAP to be a set of files (index + per-document wording files + generated data), and name the set as what is frozen at Gate 2. | A single-file map for 100+ IDs cannot be reviewed aloud. |
| S-11 | Add a standing step for supplemental reference evidence: inventory, journal claim check, found/not-found table, and a scope amendment for any new proposal. | This run had to invent it. |
| S-12 | Add the template set to the skill's mechanics: its label, its locked standing requirements, set versioning and set archiving. | The skill treats templates as ordinary files; they are governed. |
| S-13 | Reconcile skill rule D5 (Claudy runs Git in the Hub) with `DEPLOYMENT_PLAYBOOK.md` §3's Hub row. | They disagree at BASE. Resolved on the doctrine side by Director ruling K-14 (Row DEP-02); the skill needs no change, but should cite the ruling. |
| S-14 | Require a pre-Gate-2 lint probe of proposed text on a throwaway copy. | Cheap, and it removes a class of Gate 4 surprises. |
| S-15 | Describe Gate 2 for LARGE runs as three steps: map presented; policy rulings; revised map with an Architect review of sensitive rows, then approval. | The skill describes one approval. This run needed three steps, and the Director said so in his own words. |
| S-16 | Add a standing "sensitive rows review" document, with fixed fields and scripted quotations, for rows touching authority, certification, Git, deployment or protected data. | The Director required it; it also found a conflict the map had missed. |
| S-17 | Add a rule for a housekeeping commit the Operator authorizes during a run (what it may contain, where it sits in the commit plan, how it is verified). | Ruling K-19 authorized one; the skill only says such files are never committed. |
| S-18 | Tell the Engineer to present every reusable prompt in a fenced bash code block. | Operator accessibility requirement. |
| S-19 | Add an anchor verifier to the shared tools: every quoted anchor and heading in the wording files checked against BASE by script. | Done by hand-written script in this run (152 checks). |
| S-20 | Put the exact text of every CHANGELOG row and commit subject in the map. | Otherwise new wording appears at Phase 4, after the gate that approves wording. |
| S-21 | Ship the row applier, the landing program and the MANIFEST scan as shared tools, with a rehearsal in a throwaway clone as a standing step. | Written by hand in this run. They removed hand-editing from 42 files. |
| S-22 | Say how an approved amendment enters map section O when the line there reads "Amendments: none". | The template gives no rule; this run replaced the line. |
| S-23 | Add a pre-publication review by the QA Lead as a standing step before the Gate 4 push. | It found three record errors that would otherwise have been published. |
| S-24 | Say that identity files written at a freeze are themselves frozen; later identities go in a new file per amendment. | The Engineer added a section to one and had to restore it. |
| S-25 | Describe an amendment that arrives after QA has started: built on the pushed tip, a new content SHA with its own name in the handoff, and an addendum to the acceptance specification. | The skill covers bounded repairs, not a Director amendment late in the run. |
| S-26 | Allow the closing sweep on the run branch before the merge when the Director orders it, and say what the certificate then covers. | Done in this run by instruction; the skill only describes a second branch after the merge. |
| S-27 | Update the skill's own text for the retired BIM playbook and the reset 10x Lab, and add `agent_docs/SESSIONS/` to the post-content allowance (Gate Q item FU-5). | The skill still describes them as they were. |
