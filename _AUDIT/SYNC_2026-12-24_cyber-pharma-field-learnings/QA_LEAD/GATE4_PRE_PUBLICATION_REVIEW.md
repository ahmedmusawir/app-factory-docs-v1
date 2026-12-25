# Gate 4 pre-publication review

> From: Friday, QA Lead. To: the Director. Run `SYNC_2026-12-24_cyber-pharma-field-learnings`, 2026-12-25.
> Input: `SYNC_2026-12-24_GATE4_QA_LEAD_a01.zip`, SHA-256 `5b0489c1b3197db2844e85e8f0765e1b54e3d15dedcf9462b3b129f1cab9e944`, all 128 file checksums verified.
> **This is advice before publication. It is not Gate Q.** I worked from packaged copies of the files, not from the branch. The QA Executor's run on the pushed branch is the evidence for the verdict.

## 1. What I checked, and the result

I rebuilt the packaged files as one throwaway commit on top of BASE and compared it with the text built from the approved map and AMENDED-v1.

| Check | Result |
|---|---|
| 13 documents, new playbook, 28 templates against the approved rows and the eight amendment rows | Identical, byte for byte, in all 42 files |
| `QAM_ENTRY.md` line 37 | Only the release words changed; credential words identical to BASE |
| Changed paths | Equal to the approved list |
| 38 archives | Same Git blobs as the BASE originals |
| MANIFEST: rows, count 35, dependency map, appendix | Correct against my own recompute |
| CHANGELOG | 15 new rows, together at the end, IDs present, no older row edited |
| Preserved passages, headings, locked standing requirements | Unchanged |
| References, forbidden names, persona names | Clean |
| Four lints | PASS, zero findings, 37 live docs |
| Specification | My file plus the approval line only |

Not checked, because it needs the branch: commit shape and order, what changed after CONTENT_SHA, and the publication time. The commit list in the package reads as the map requires, but it is the Engineer's list.

## 2. Three things to fix before the push

All three are run records. No document, template, index or archive changes.

| # | Finding | Why it matters | Fix |
|---|---|---|---|
| 1 | `GATE2_FINAL_MAP_IDENTITY.md` gained a section "After AMENDED-v1" after it was frozen | AC49 allows an amendment as its own file plus one entry in map section O. The checker stops with BLOCKED on this file, so Gate Q could not start | Restore the file to its frozen bytes, SHA-256 `90c852fe6e142fd0056a64ec7077f2661010d3257347a884527712b8b51c9722`. Put the removed section in a new file, `AMENDED-v1_IDENTITY.md` |
| 2 | The approval time of AMENDED-v1 reads "13:09 Asia/Dhaka" in three places: the amendment file, lines 4 and 188, and the map section O entry. The handoff and the identity record say 19:09. The draft is timed 18:10, so 13:09 cannot be right | The Director's approval record should not carry a time before its own draft | Correct the three places to 19:09 and record the amendment file's new SHA-256 in `AMENDED-v1_IDENTITY.md` |
| 3 | My checker, version 1, was written before AMENDED-v1 existed. On the amended branch it gives one false FAIL, at `QAM_ENTRY.md` line 33 | Mine to fix | Replace the `QA_LEAD` folder with the one in this package. Version 2 carries the eight amendment rows and proves them exactly |

Checker version 2 was rehearsed again: a clean stand-in branch gives zero failures, and 33 of 33 planted defects are caught.

## 3. Points the Engineer raised

- **The 15 CHANGELOG rows.** Read against the documents: accurate, and none overstates. The template row says the QA Lead's review is pending. I recommend approving them.
- **Line 3 notes in `QAM_ENTRY.md` and `QAM_APPROVAL.md`.** They do not mention the amendment's changes. Incomplete, not false. Carry to the QA Lead's adoption review of set v0.4.
- **IDs -087 and -103.** In two Version History rows, not in map section A for those documents. The Engineer followed the ledger, which is right. Follow-up, no action in this run.
- **Eight remote branches, not six.** Already parked as drift; this run did not touch them.
- **One blank line.** My version 1 checker expected a blank line before the new line in `QAM_CERTIFICATION.md`. The map says "one line", so the Engineer's reading is the correct one. Version 2 agrees with him.

## 4. Recommendation

Approve Gate 4, including the 15 CHANGELOG rows, once the three record fixes are committed. They fit in one records-only commit ahead of the Gate 4 record.
