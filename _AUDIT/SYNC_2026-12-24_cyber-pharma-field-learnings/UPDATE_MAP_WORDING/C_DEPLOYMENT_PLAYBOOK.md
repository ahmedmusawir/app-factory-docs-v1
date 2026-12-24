# Touch-list rows — DEPLOYMENT_PLAYBOOK

> Part of the UPDATE MAP for `SYNC_2026-12-24_cyber-pharma-field-learnings` (map §C). Authored by Claudy. Placements verified against `bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a`.
> **Marking:** `V` = INTAKE-VERBATIM · `E` = ENGINEER-PROPOSED (approve or strike).

- **Path:** `03_BUILD_METHODOLOGY/DEPLOYMENT_PLAYBOOK.md` · **← count (MANIFEST):** 2
- **Live header at BASE (L4):** `> **Version:** 1.0 · **Date:** 2026-10-18 · **Status:** Active (sections marked OPEN are not doctrine until ruled)`
- **Proposed version:** 1.0 → 1.1 (Status text unchanged)
- **Version History order:** single row at L90; new row appended below (newest-last)
- **Proposed Version History row** (`E`):

```
| 1.1 | <EXECUTION-DATE> | New §5.5 — release preparation, settings and the deployment record, from the first deployed release run under this doctrine (December 2026), landed by DocSet Sync `SYNC_2026-12-24_cyber-pharma-field-learnings` after Director approval at Gate 2: preparation-only deployment bundle and deployed-verification plan; settings a release newly reads and setting-gated features; a named recorder for every deployment; pointers for the certified-commit rule, secrets in addresses and tools that read real settings files. No authority granted; no OPEN item closed. [IN-2026-12-24-071, -072, -073, -075, -082, -083] |
```

---

## A point about this document's own rule

This playbook marks every section RULED or OPEN (L15–L18), and says an item becomes doctrine "only by a recorded Director ruling landed through DocSet Sync". The three entries below carry the journal statuses PROPOSED (QDC-09, QDC-11) and PRACTISED (QDC-10); none is yet a Director ruling. **The Operator's approval of this row at Gate 2 is the ruling.** The proposed section heading therefore reads "RULED", and its first line names that approval. If the Operator prefers, the section can land as OPEN instead (recorded questions, no force) — say so at Gate 2.

## Row DEP-01 — new §5.5: release preparation, settings and the deployment record

- **Contributing IDs:** IN-2026-12-24-072 (QDC-10), IN-2026-12-24-071 (QDC-09), IN-2026-12-24-073 (QDC-11), IN-2026-12-24-075 (QDC-13, pointer), IN-2026-12-24-082 (QDC-20, deployment part), IN-2026-12-24-083 (QDC-21, pointer)
- **Placement:** after L63 (end of `## 5. Release Identity and the Gate D Interface`, heading L59), before `## 6. Hub → Project Distribution and Pinning` (L65)
- **Anchor (exact, end of L63):** "every deployment names a rollback or recovery plan suited to the changed surfaces, its operator and its evidence."
- **Operation:** INSERT-AFTER (new fractional section; no existing section is renumbered)

<<<BEGIN
## 5.5 Release Preparation, Settings and the Deployment Record — RULED

Ruled by the Director on 2026-12-24 (RUL-17; campaign reference K-20, DocSet Sync `SYNC_2026-12-24_cyber-pharma-field-learnings`). This section adds preparation and record duties. It grants no deployment authority and closes no item in §8.

**Two documents before the first command.** A release that includes a database change or a new setting gets both documents before the first command: a preparation-only deployment bundle, and a deployed-verification plan written on top of it. The bundle is written while running nothing. It holds the migration commands with expected output and stop conditions, the required order and why, the settings, the deploy commands, read-only smoke checks, and rollback. The bundle states plainly what cannot be undone. The plan opens with the decisions only the Director can make.

**A setting-gated fix is not delivered by a deploy.**

1. Before any deployment, Engineering lists every setting the release reads that the previous release did not, and for each one: whether the committed deploy files carry it, and what the application does when it is missing or wrong.
2. A feature switched by a setting reports its live state on the application's build-information page, in a word a person can read.
3. If the deploy files do not carry a needed setting, the release record carries a standing warning until they do, and that file change is scheduled as its own release.

**Someone records the deploy while it happens.** Each deployment has a named recorder. The record holds, by name and never by value: what ran before, the commands run, the revision names, the times, any secret or setting created, and the smoke results. The migration tool's console output is saved with its receipts.

**Related rules stated elsewhere.** Where deployment comes before closeout, two record-completion procedures are permitted; the alternative deploys the exact certified commits first, under eight mandatory conditions, and is flexibility in timing only (`QAM_PLAYBOOK.md` §14). For any link that carries a secret, the release record names each log it can land in, and the hosting platform's logs are checked before real customer data (`QA_PLAYBOOK.md` §29). A tool that reads a real settings file is run by the Director, or under a written, one-time exception (`QAM_PLAYBOOK.md` §12).
END>>>

- **Span marking:** heading, status word and the two-sentence opening `E`. The four bold lead-ins: "A setting-gated fix is not delivered by a deploy" `V` (QDC-09 title); "Someone records the deploy while it happens" `V` (QDC-11 title); "Two documents before the first command" and "Related rules stated elsewhere" `E`. Paragraph "Two documents": sentence 1 `V` (QDC-10: "A release that includes a database change or a new setting gets both documents before the first command") with the two documents named from the entry's title — `E`; sentences 2–3 `V`-derived (QDC-10 "What happened": "running nothing: the migration commands with expected output and stop conditions, the required order and why, the settings, the deploy commands, read-only smoke checks, rollback, and what cannot be undone") — `E` for the recast; sentences 4–5 `V` (QDC-10). Items 1–3 `V` (QDC-09) with "app" → "application". Recorder paragraph `V` (QDC-11). Last paragraph `E` (pointers).
- **Translations flagged (K-07):** "app"/"app's" → "application"/"application's". No product detail is carried (the invitation-email incident behind QDC-09 is not described).
- **Relation to live text:** agrees with §5 L63 ("Do not generalize 'redeploy runs the last phase only' without checking changed configuration, secrets, permissions, migrations and deployment prerequisites"; "every deployment names a rollback or recovery plan"). Agrees with §2 (L22–L24): no seat gains authority. QDC-09's third named home, "the acceptance spec template (a 'how do we know it is on' line)", does not exist in the Hub (GAP-2026-12-24-03); item 2 carries the idea.
- **Minimal-form note (D14):** one fractional section, following the `SOFTWARE_FACTORY_PLAYBOOK.md` §2.5 precedent. Documents that cite `DEPLOYMENT_PLAYBOOK.md` §3, §5, §7 and §8 keep working.

---

## Entries considered for this document and NOT given text here

| Entry | Why |
|---|---|
| D-04 (IN-…-010) — "DEPLOYMENT_PLAYBOOK.md (local runtime)" | This playbook has no local-runtime section and does not govern QA runtime mode. Stated once in `QAM_PLAYBOOK.md` §10 (Row QAM-13). NO-CHANGE here. |

## Existing live text checked against the incoming entries

| Path:line | Quote | Relation | Note |
|---|---|---|---|
| `DEPLOYMENT_PLAYBOOK.md:18` | "Open items are closed only by a recorded Director ruling landed through DocSet Sync." | GOVERNS how this row lands | See "A point about this document's own rule" |
| `DEPLOYMENT_PLAYBOOK.md:24` | "neither is replaced by a successful deploy command, a healthy container or a green build" | AGREES | QDC-09 is a concrete case of it |
| `DEPLOYMENT_PLAYBOOK.md:63` | "every deployment names a rollback or recovery plan suited to the changed surfaces, its operator and its evidence" | AGREES; extended | Row DEP-01 |

## Not caused by this run — recorded for the Operator (map §K, decision K-14)

`DEPLOYMENT_PLAYBOOK.md:38` (matrix row "Doctrine Hub synchronization") reads: "Director-only Git mutations for this sync (RUL-15); read-only Git inspection is allowed. Historical Hub exceptions do not override this assignment". It was written for the October synchronization. The sync skill (`_SKILLS/factory-docs-update/CLAUDE.md` D5) and the Operator's launch prompt for this run both give the Engineer seat branch, commit and one-push authority inside the Hub. The skill says that where it and a playbook disagree, the playbook wins and the conflict goes to the Operator. No intake item authorizes changing this row, so it is not on the touch list. The Operator's explicit confirmation is requested before Phase 4.

---

## Revision after the Director's Gate 2 policy rulings

- **K-20:** section 5.5 is approved "as Director-ruled, subject to the safeguards in K-15 and final sensitive-row wording review". Its opening line now cites that ruling.
- **K-15:** the pointer sentence in "Related rules stated elsewhere" now describes the two permitted procedures; the full rule and its eight conditions are in `QAM_PLAYBOOK.md` §14 (Row QAM-23).
- **K-14: NEW Row DEP-02**, below. It repairs the matrix row recorded as DRIFT-2026-12-24-03, now that a Director ruling authorizes the correction.

## Row DEP-02 — §3 matrix: the Hub synchronization row (NEW; sensitive — Git authority)

- **Contributing IDs:** none from the intake — Director ruling K-14 (`GATE2_POLICY_RULINGS_2026-12-24.md` §3)
- **Placement:** `03_BUILD_METHODOLOGY/DEPLOYMENT_PLAYBOOK.md` L38, in the table under `## 3. Context × Action × Seat Matrix` (heading L27)
- **Operation:** REPLACE the whole row

Old L38:
```
| Doctrine Hub synchronization (`app-factory-docs-v1`) | Run branch, commits and the one authorized push inside the Hub only | Director-only Git mutations for this sync (RUL-15); read-only Git inspection is allowed. Historical Hub exceptions do not override this assignment | RULED (Operator ruling 2026-08-05, reconfirmed 2026-09-14; cited, not restated) |
```
New L38:

<<<BEGIN
| Doctrine Hub synchronization (`app-factory-docs-v1`) | Branch preparation, staging, commits and approved branch publication inside the Hub only; publication remains subject to Gate 4 approval | The designated Sync Engineer, performing the Git operations authorized by the governing sync skill. The Director exclusively creates the pull request and performs the merge. No agent pushes directly to `main`. This exception must never be generalized to application engineering or QA execution | RULED (Operator ruling 2026-08-05, reconfirmed 2026-09-14; RUL-16, Director ruling of 2026-12-24, campaign reference K-14, which ends the Director-only assignment made for the October 2026 synchronization under RUL-15) |
END>>>

- **Span marking:** the action and seat cells are `R` (the Director's words from ruling K-14, part B, set into the table's cells); the status cell is `E`.
- **Why this row exists:** the live row says Hub synchronization Git mutations are "Director-only … for this sync (RUL-15)" and "Historical Hub exceptions do not override this assignment". "This sync" was the October run. The Director has now ruled that "The existing Doc Sync exception remains authorized" for the designated Sync Engineer. Left as it is, the playbook would contradict the ruling and the sync skill.
- **What does not change:** the rows above it (project module engineering and QA) already say what ruling K-14 part A says: Engineer and QA Executor inspect read-only; every Git mutation in an application repository is the Director's. They are byte-identical after this row lands.
- **Unresolved for the Director:** whether to record this as a new numbered ruling in the Hub's own series (the status cell cites "K-14", this campaign's decision ID). Recommended: keep the campaign ID with its date; the ruling text is preserved in this run's audit folder.

**Revised Version History row for this document** (replaces the one at the top of this file):

```
| 1.1 | <EXECUTION-DATE> | New §5.5 — release preparation, settings and the deployment record, Director-ruled (K-20), from the first deployed release run under this doctrine (December 2026): preparation-only deployment bundle and deployed-verification plan; settings a release newly reads and setting-gated features; a named recorder for every deployment; pointers for the two permitted record-completion procedures (K-15), secrets in addresses and tools that read real settings files. §3 Hub synchronization row restated under Director ruling K-14: the designated Sync Engineer performs the Hub's Git operations; the Director alone opens the pull request and merges; never generalized to application engineering or QA execution. No OPEN item closed. Landed by DocSet Sync `SYNC_2026-12-24_cyber-pharma-field-learnings`. [IN-2026-12-24-071, -072, -073, -075, -082, -083] |
```

## Amendments under the Director's Gate 2 conditional approval with the Architect's review reply, 2026-12-24 (`GATE2_CONDITIONAL_APPROVAL_2026-12-24.md`)

- **DEP-01, DEP-02 — CONFIRMED.** Open reading 5: "Assign permanent, unique RUL identifiers following the existing canonical numbering convention. Retain the campaign K-14 and K-20 identifiers as provenance references. Do not overwrite or reuse existing ruling IDs." The highest identifier in the Hub at the baseline is RUL-15 (searched: no RUL-16 or higher anywhere). Assigned: **RUL-16** = Hub synchronization Git authority (campaign reference K-14), in the status cell of Row DEP-02; **RUL-17** = Deployment section 5.5 (campaign reference K-20), in the opening line of Row DEP-01. Both keep the campaign reference beside the number.
- **Version History row, final** (replaces the earlier ones in this file):

```
| 1.1 | <EXECUTION-DATE> | New §5.5 — release preparation, settings and the deployment record, Director-ruled (RUL-17; campaign reference K-20), from the first deployed release run under this doctrine (December 2026): preparation-only deployment bundle and deployed-verification plan; settings a release newly reads and setting-gated features; a named recorder for every deployment; pointers for the two permitted record-completion procedures, secrets in addresses and tools that read real settings files. §3 Hub synchronization row restated under RUL-16 (campaign reference K-14): the designated Sync Engineer performs the Hub's Git operations; the Director alone opens the pull request and merges; never generalized to application engineering or QA execution. No OPEN item closed. Landed by DocSet Sync `SYNC_2026-12-24_cyber-pharma-field-learnings`. [IN-2026-12-24-071, -072, -073, -075, -082, -083] |
```
