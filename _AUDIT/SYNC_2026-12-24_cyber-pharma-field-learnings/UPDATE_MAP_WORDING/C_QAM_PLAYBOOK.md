# Touch-list rows — QAM_PLAYBOOK

> Part of the UPDATE MAP for `SYNC_2026-12-24_cyber-pharma-field-learnings` (map §C). Authored by Claudy. Placements verified against `bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a`.
> **Marking:** `V` = INTAKE-VERBATIM (the entry's own words; local ID given). `E` = ENGINEER-PROPOSED (heading, lead-in, merge, shortening or translation by Claudy — approve or strike). Every `E` span says why.
> **Reading a row:** the text between `<<<BEGIN` and `END>>>` lands exactly as written. Nothing else in the file changes.

- **Path:** `03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md` · **← count (MANIFEST):** 2 header-declared; named in 12 documents' bodies
- **Live header at BASE (L4):** `> **Version:** 1.0 · **Date:** 2026-10-18 · **Status:** Active`
- **Proposed version:** 1.0 → 1.1 (first change since the document entered the Hub; minor bump)
- **Version History order:** single row at L263; new row appended below it (newest-last)
- **Proposed Version History row** (`E`):

```
| 1.1 | <EXECUTION-DATE> | Field lessons from the first module runs on a production project (November–December 2026), landed by DocSet Sync `SYNC_2026-12-24_cyber-pharma-field-learnings` after Director approval at Gate 2. Additions, no renumbering: §3 QA Lead reads governing text before instructing; optional direct QA Lead routing for one named module, off unless activated in writing. §4 frozen files and append-only logs fingerprinted separately. §6 instructions after Q1 travel as files; facts name where they were read. §7 handback records a production-build journey walk, build proof and event-delivery coverage. §8 readiness closed in Q1; QA Executor owns the isolated QA runtime; real cast; route to `main`; the effects envelope; plan design rules (dependency groups, delivery lane, real-time case, independent expected values, planned Director touches). §9 issuer-unique series names; budget amendments; certify by content. §10 basics-first preflight; production builds and the labelled degraded pass; the prepared Director session. §11 a failure is a finding; when Q2 is complete; stop answers; standing authority in a retest; declined checks; migration at retest entry. §12 private debug artifacts; tools that read real settings files. §13 QA Lead decision files enter the repository when issued. §14 preserved failed artifacts; cleanup sequence; run markers; certificate parts; post-certification changes; two recorded ways to prove a deployed build is the certified product. §17 the layer that found each defect. [IN-2026-12-24-007 … -011, -014, -015, -017, -018, -020 … -025, -041 … -070, -074 … -076, -078 … -081, -083, -087, -091, -093, -101] |
```

*(The ID list in that row is regenerated from the approved rows at execution; if a row is struck at Gate 2 its IDs leave the list.)*

---

## Row QAM-01 — §3: the QA Lead reads the governing text first

- **Contributing IDs:** IN-2026-12-24-007 (D-01)
- **Placement:** L47, under `## 3. Authority and the five seats` (heading L35)
- **Anchor (exact, end of L47):** "The Engineer's handoff reports what was built, not what the acceptance criteria ought to become after building it."
- **Operation:** INSERT-AFTER (new paragraph)

<<<BEGIN
**The QA Lead reads the governing text before instructing.** Before writing an approval, release, binding or stop instruction, the QA Lead reads the current text that governs it — this playbook, `QA_PLAYBOOK.md`, `RRM_PLAYBOOK.md` and the module's own governing playbook — not memory or summaries. The QA Lead may not add stop types, entry gates or confirmation ceremonies the playbooks do not define. A QA Lead amendment that narrows or widens a playbook rule names the section it departs from and why.
END>>>

- **Span marking:** bold lead-in `E` (label). Sentence 1 `V` (D-01) with one translation, below. Sentences 2–3 `V` (D-01).
- **Translations flagged (K-07 / K-11):** intake reads "reads the current QAM, QA, RRM and APBM text that governs it". "APBM" is a 10x Lab module type, so it is replaced by "the module's own governing playbook"; document short names are replaced by canonical filenames.
- **Minimal-form note:** one paragraph in the section that already defines the QA Lead's boundary.

## Row QAM-02 — §3: optional direct QA Lead routing (ruling K-04)

- **Contributing IDs:** IN-2026-12-24-044 (QDB-04), IN-2026-12-24-081 (QDC-19)
- **Placement:** directly after the paragraph inserted by Row QAM-01 (still under §3)
- **Operation:** INSERT-AFTER (new paragraph)

<<<BEGIN
**Direct QA Lead routing — optional, off unless activated.** The default routing in §11 stands: Lead disposition, then the Architect's ruling and bounded repair instruction. The Director may activate direct routing for one named module by a written ruling recorded in that module's rulings lane; it does not carry to the next module. While it is active, the QA Lead issues the bounded repair instruction to the Engineer after Q2 adjudication (§11), and the Architect stays copied. Its limits: the QA Lead states required behaviour and bounds, never the code. The Engineer lists every changed file. The Executor reads the full diff against that list before retesting. The QA Lead scopes repairs to adjudicated findings and never repairs product code. A question about what the product should do, as opposed to a defect against the written contract, still goes to the Director, who may recall the Architect. The Architect still owns the contract. Disclosed trade-off: the QA Lead scopes a repair and later certifies it; independence rests on the Executor's retest and the diff check.
END>>>

- **Span marking:** lead-in and sentences 1–3 `E` (implements ruling K-04, "Preserve default routing with explicitly activated direct QA Lead routing"; the activation mechanics — "written ruling recorded in that module's rulings lane", "one named module", "does not carry to the next module", "after Q2 adjudication", "the Architect stays copied" — are Claudy's wording, shaped by the executed records below). "the QA Lead states required behaviour and bounds, never the code. The Engineer lists every changed file. The Executor reads the full diff against that list before retesting." `V` (QDB-04). "scopes repairs to adjudicated findings and never repairs product code" and "the Architect still owns the contract" `V` (QDC-19). "A question about what the product should do … who may recall the Architect." `V` (QDB-04). Trade-off sentence `V` (QDB-04), two sentences joined by a semicolon.
- **Supplemental evidence that narrowed this row (K-08: evidence, not recency):** the journals describe the mode as "after Q1 … instructs both seats directly". The executed records show less. (1) The 007B ruling file the journal cites is not in the records; it is only cited by the certificate ("Director ruling of 17 November 2026 (QA Lead routes repairs)"). (2) The ABM007_FINAL rulings log records it as AM-20: "After Q2 adjudication the QA Lead issues the single repair work order… This replaces, for `ABM007_FINAL` only, the routing…", and the Director's message as "The QA Lead leads the rework. The Architect stays copied". (3) The very next 007B repair round was routed differently by the Director. The row therefore lands the mode as recorded: per module, after Q2 adjudication, Architect copied. The QA Lead instructing the QA Executor directly after Q1 approval needs no option — it is already the live default (§9).
- **Translations flagged:** none.
- **Minimal-form note:** the live §11 sentence at L188 is NOT edited; the option is stated once here and referenced from §11 (Row QAM-17) and from `RRM_PLAYBOOK.md` §9. The seat table at L37–43 is not edited. Workflow references and diagrams are not edited (ruling K-04).

## Row QAM-03 — §4: frozen files and append-only logs are fingerprinted separately

- **Contributing IDs:** IN-2026-12-24-053 (QDB-13, Hub part)
- **Placement:** L57, under `## 4. How this fits existing doctrine` (heading L49)
- **Anchor (exact, end of L57):** "Plan amendments alone cannot modify a contract."
- **Operation:** INSERT-AFTER (new paragraph)

<<<BEGIN
Status lines are not kept inside frozen contract files. If they must be, the manifest fingerprints the body without them. Append-only logs (rulings, effects amendments) are fingerprinted as "frozen up to this line", so later appended entries are expected and visible.
END>>>

- **Span marking:** `V` (QDB-13 items 1–2).
- **NOT LANDED — QDB-13 item 3** ("Changes to a frozen file's header belong to the pack's owner, not the Engineer"). The journal presents the Engineer's header edits as stepping out of lane. The executed records show the opposite: the module's rulings log holds a Director ruling of 17 November ordering "Update stale status headers", and the Engineer logged every resulting hash change. Under ruling K-08 a journal entry cannot override an explicit Director ruling, so item 3 is proposed as NO-CHANGE (not landed). Items 1 and 2 remove the underlying problem without it.
- **Translations flagged (K-11):** QDB-13 item 4 ("The QA Lead does not state a conclusion before the check that would establish it has run") is placed in Row QAM-04. The entry's 10x Lab portion ("`APBM_PLAYBOOK.md` freeze step", "the pack manifest template") is parked as XB-2026-12-24-01.
- **Minimal-form note:** attaches to the existing frozen-contract paragraph.

## Row QAM-04 — §6: instructions after Q1 travel as files; facts name their source

- **Contributing IDs:** IN-2026-12-24-066 (QDC-04), IN-2026-12-24-093 (PDC-10), IN-2026-12-24-091 (PDC-08), IN-2026-12-24-021 (D-15), IN-2026-12-24-063 (QDC-01), IN-2026-12-24-070 (QDC-08), IN-2026-12-24-053 (QDB-13 item 4)
- **Placement:** L99, under `## 6. Reliable entry through either runtime` (heading L85), end of section
- **Anchor (exact, end of L99):** "there must be no long custom kickoff prompt containing missing operating rules."
- **Operation:** INSERT-AFTER (new sub-heading and three paragraphs)

<<<BEGIN
### Instructions after Q1

After Q1, each instruction to the Engineer or the Executor is a file with a fixed name in a known folder. The sender lists the exact filenames the recipient will read. Every document a contract or prompt names is inside the inputs package, and the package's own index lists it. The Director confirms they are present before pasting. The file is the record. The message that starts the work also carries the full text of the instruction, unless the recipient opens the file itself, in which case one stable line pointing at the file is enough. This does not reopen the rule above: operating rules live in the QAM, never in a kickoff.

Every paste block starts with `PASTE TO: <seat> (<role>, <where>)`, and its text begins with that name. Each block is complete on its own. Explanation comes before the block. One terminal command per block. Plain language outside blocks; dense technical style only inside agent prompts. When a block replaces an earlier one, say so.

**State where each fact was read.** Any instruction, plan or verdict that asserts a fact about a file, commit, setting, script, port or repository rule names where it was read: the file and line, the command, or the report. If it was not read, it is written as an assumption and the first step of the instruction is to check it. No seat states a conclusion before the check that would establish it has run. A prompt carries the date and the candidate it was written against. Before reuse, the sender checks every identity and precondition in it against the current state, or reissues it.
END>>>

- **Span marking:** sub-heading `E`. Paragraph 1: sentence 1 `V` (QDC-04, first clause); sentence 2 `V` (QDC-04); sentence 3 `V` (PDC-08 — its journal-named home, `HANDOFF_PACKAGE_PLAYBOOK.md`, conflicts with that package's own design and gets no change; see map §F); sentence 4 `V` (QDC-04); "The file is the record … one stable line pointing at the file is enough." `E` (implements ruling K-05, merging QDC-04 "started by one stable line" with PDC-10 "carries the full prompt … and is also delivered as a file"); last sentence `E` (guards the live rule at L99). Paragraph 2 `V` (D-15) with one translation. Paragraph 3: lead-in `E`; sentences 1–2 `V` (QDC-01); sentence 3 `V` (QDB-13 item 4) with "The QA Lead does not state" widened to "No seat states" — `E`, strike to keep the intake's narrower subject; sentences 4–5 `V` (QDC-08).
- **Translations flagged (K-07):** D-15 reads "`PASTE TO: <NAME> (<role>, <where>)`"; `<NAME>` → `<seat>` (personas are not named in doctrine). The folder-picture habit in PDC-10 ("The Director confirms the inputs are in the folder with a picture before pasting") is reduced to QDC-04's "confirms they are present": the picture is one Operator's working method. The entries' named home "the prompt engineering manual" is not a Hub document (GAP-2026-12-24-02; XB-2026-12-24-02).
- **Minimal-form note:** one sub-section at the end of the section that already governs how a seat is started. `HANDOFF_PACKAGE_PLAYBOOK.md`, named by the entries, is not the home (allocation §2).

## Row QAM-05 — §7: three more items in the Engineer's completion record

- **Contributing IDs:** IN-2026-12-24-011 (D-05, pointer), IN-2026-12-24-067 (QDC-05, pointer), IN-2026-12-24-052 (QDB-12, handoff part)
- **Placement:** L118, under `### As Engineering finishes` (heading L109), last item of the bulleted list L113–L118
- **Anchor (exact, L118):** "- the meaning of each engineering evidence item, clearly labeled as a claim for independent QA."
- **Operation:** REPLACE the final full stop of L118 with a semicolon and APPEND-TO-LIST three items

Old L118:
```
- the meaning of each engineering evidence item, clearly labeled as a claim for independent QA.
```
New L118 and three appended lines:

<<<BEGIN
- the meaning of each engineering evidence item, clearly labeled as a claim for independent QA;
- for every new or changed user journey, one full walk on a production build that asserts the final rendered page and the stored state (`ENGINEER_PLAYBOOK.md`);
- the exit codes, with the command text, of the exact build command the deployment uses and of the strictest builder available (`ENGINEER_PLAYBOOK.md`);
- what event delivery was and was not tested: automatically delivered, or hand-delivered (§8).
END>>>

- **Span marking:** item 2 `V`-derived (D-05: "one full walk on a production build that asserts the final rendered page and the stored state") with pointer `E`. Item 3 `V`-derived (QDC-05: "the exact build command the deployment uses" and "the strictest builder available", "report both exit codes with the command text") `E` for compression. Item 4 `E` (from QDB-12's "Touches": "the engineering handoff template (state plainly what delivery was and was not tested)").
- **Translations flagged:** none.
- **Minimal-form note:** pointers only; the full rules land in `ENGINEER_PLAYBOOK.md`. One punctuation change to an existing line (full stop → semicolon) so the list stays grammatical.

## Row QAM-06 — §8: readiness gaps are closed in Q1

- **Contributing IDs:** IN-2026-12-24-018 (D-12), IN-2026-12-24-065 (QDC-03), IN-2026-12-24-074 (QDC-12)
- **Placement:** L139, under `## 8. Shot 1 — Q1 recon and test plan` (heading L124)
- **Anchor (exact, end of L139):** "Main-dev, scratch and replica are module-specific approvals; never choose one by habit."
- **Operation:** INSERT-AFTER (two paragraphs)

<<<BEGIN
Readiness gaps found in Q1 are closed in Q1, not turned into Lead gates. The private credential file, fixture manifest, served-build proof and, where the module has one, the event-listener check are readiness items. The Executor closes what it can during Q1. The Director gets one batched list for what only he can do. The approved plan then starts Q2 without a further Lead confirmation step, and preflight (§10) covers drift between approval and execution. Where a run needs a session, readiness includes one real sign-in, through the application's own flow, at the exact addresses the run will use. Ports are taken from the application's own address rules, never chosen for convenience.

Q1 recon reads each repository's branch rules and records the route to `main`: fast-forward, or pull request with which merge method, and who must approve. The certificate's conditions quote that route. Where the route creates a new commit, the proof is equal tree fingerprints with the certified commit.
END>>>

- **Span marking:** paragraph 1 sentence 1 `V` (D-12 title); sentences 2–5 `V` (D-12) with translations; sentences 6–7 `V` (QDC-03) with "The preflight for any run that needs a session includes" shortened to "Where a run needs a session, readiness includes" — `E`. Paragraph 2 `V` (QDC-12).
- **Translations flagged (K-07):** D-12 "listener check" → "where the module has one, the event-listener check"; "preflight (D-03)" → "preflight (§10)"; "app's" → "application's".
- **Minimal-form note:** placed after the existing readiness paragraph; the numbered check list L132–L137 is not edited (QDC-03 named "check 4"; the rule is stated beside it instead of rewriting it).

## Row QAM-07 — §8: who owns the QA runtime; the cast (ruling K-03)

- **Contributing IDs:** IN-2026-12-24-046 (QDB-06), IN-2026-12-24-047 (QDB-07)
- **Placement:** directly after the paragraphs inserted by Row QAM-06
- **Operation:** INSERT-AFTER (two paragraphs)

<<<BEGIN
**The QA Executor owns the isolated QA runtime.** The Q1 plan states it in plain words: the Executor owns the whole QA runtime — its own production builds on its own ports and, where the module needs one, its own event listener — all against the QA target approved for the module. The Director's own running applications stay up and untouched. Where two listeners would share one provider sandbox, the Director's listener stays off during live testing, because two listeners on one sandbox copy test events onto his development application. One sentence of why goes with it: QA certifies the code, not a database. Runtime commands come from the Executor, who has the real tool in front of it.

The Q1 plan names the cast by role and requires real, readable addresses wherever mail is part of what is tested. The role-to-alias table is shown to the Director on his own screen at setup and never enters a package. The Executor generates its own passwords and keeps them private.
END>>>

- **Span marking:** lead-in `E` (states ruling K-03 in its own words: "QA Executor owns isolated QA runtime"). Paragraph 1 body `V` (QDB-06 "Proposed rule" and "Also") with translations. Paragraph 2 `V` (QDB-07).
- **Translations flagged (K-07):** "all against the scratch database" → "all against the QA target approved for the module" (live L139 says scratch, main-dev and replica are module-specific approvals); "the Director's apps" → "the Director's own running applications"; "copy test payments onto his development app" → "copy test events onto his development application"; "its own event listener" made conditional on the module needing one.
- **Relation to live text:** paragraph 2's last sentence ("The Executor generates its own passwords") sits beside live L198 ("The Director creates the declared … QA credential file"). They describe different things — who makes test passwords versus who creates the file holding them — and are left to stand together. Flagged for the Operator.
- **Two entries pull on ports:** this row says the Executor runs "on its own ports" (QDB-06); Row QAM-06 says ports "are taken from the application's own address rules, never chosen for convenience" (QDC-03, learned when chosen ports blocked sign-in). Read together: the Executor's ports are its own, and they must be ports the application accepts.
- **Supplemental evidence:** the executed 007B records hold a Director-approved runtime ownership ruling of 17 November with the same content, and an Executor-owned runtime ran in all three QA rounds.
- **Minimal-form note:** QDB-06's status was CONFLICT in the journal; ruling K-03 resolved it. No live sentence is replaced.

## Row QAM-08 — §8: plan design rules

- **Contributing IDs:** IN-2026-12-24-078 (QDC-16), IN-2026-12-24-079 (QDC-17, Hub part), IN-2026-12-24-052 (QDB-12), IN-2026-12-24-050 (QDB-10, Hub part), IN-2026-12-24-051 (QDB-11), IN-2026-12-24-087 (PDC-04, pointer), IN-2026-12-24-048 (QDB-08 item 7), IN-2026-12-24-049 (QDB-09)
- **Placement:** L141, under §8
- **Anchor (exact, end of L141):** "Identify what cannot yet be tested."
- **Operation:** INSERT-AFTER (one lead-in sentence and a list)

<<<BEGIN
The plan also settles these points, each learned in the field:

- **Dependency groups.** A QA plan groups checks by external dependency. A group that cannot run before certification is carried forward only by a written Director ruling that names the journeys and the gate. The certificate states what it does not cover.
- **Where provider journeys run.** The acceptance contract names, for every journey that needs a provider event, the environment where it will run and what must exist there. If that environment does not exist when QA starts, the journey is assigned to the gate where it does.
- **Delivery lane.** The plan runs each provider-driven journey on automatically delivered events at least once. Hand-delivered signed events are for forged and negative cases only. Every result states which lane produced it. The provider's native retry on a permanent address is assigned to deployed verification by name.
- **Real time as well as simulated time.** Where a plan tests a timer, deadline or grace period with a simulated clock, it includes at least one case with no simulated clock, so a test-clock effect can be told from a real defect on the first pass. The acceptance contract names which clock is authoritative for each deadline.
- **Independent expected values.** Any test that asserts an amount records an independently derived expected value before execution, with its inputs. Where a calculation is central to the module, the fuller method in `PROTOTYPING_PLAYBOOK.md` — a reference implementation, a hidden set and planted defects — is available to module QA.
- **Director touches.** The plan states how many Director touches are expected and when. A step that needs the Director during a run is either announced to him by the QA Lead before the run, with roughly when, or it is not planned.
END>>>

- **Span marking:** lead-in sentence and the six bold labels `E`. Bullet 1 `V` (QDC-16). Bullet 2 `V` (QDC-17). Bullet 3 `V` (QDB-12). Bullet 4 `V` (QDB-10). Bullet 5 sentence 1 `V` (QDB-11); sentence 2 `E` (pointer for PDC-04, whose journal says "the same idea is available to module QA where a calculation is involved"). Bullet 6 sentence 1 `V` (QDB-08 item 7); sentence 2 `V` (QDB-09).
- **Translations flagged:** none in the text. Parked portions (XB-2026-12-24-01): QDC-17's "ABM and APBM pack authoring" and QDB-10's "pack authoring (clock contract)".
- **Supersession (K-08):** QDB-12 and QDC-17 are complementary, not superseding; both land. Evidence: QDC-17's own text says "Second campaign in a row" and cites QDB-12's campaign as the first.
- **Minimal-form note:** one list after the existing plan-drafting paragraph.

## Row QAM-09 — §8: the effects envelope

- **Contributing IDs:** IN-2026-12-24-045 (QDB-05 items 1 and 4), IN-2026-12-24-014 (D-08), IN-2026-12-24-025 (D-19), IN-2026-12-24-060 (QDB-20, creation part)
- **Placement:** directly after the list inserted by Row QAM-08 (before live L143 "Return one Q1 ZIP …")
- **Operation:** INSERT-AFTER (new sub-heading and three paragraphs)

<<<BEGIN
### The effects envelope

The effects envelope is the approved set of limits on what QA may create or spend. The plan estimates each limit from the count of live scenarios, doubles it, and reserves cleanup separately. Before the Director leaves, the Executor dry-runs the whole remaining plan against every limit and reports.

Effects that can be spent only once — for example new identities, sandbox purchases, real emails — are spent on the final repaired candidate, after the lower-layer proofs for that candidate pass. Ceilings are cumulative across runs and visible in every package's effect ledger. Extending a ceiling takes a Director ruling naming the exact allowance and when it may be used. The Engineer never consumes QA's allowance.

Effect accounting is instrumented from the first live run: QA records every outbound email, including generic sign-in link requests; request-level provider mutations; and, where a listener is used, its HTTP answers, by running it with a persistent log. A ceiling that cannot be counted cannot be certified as respected. The Executor marks every provider object at creation with the run identifier, so cleanup can find it (§14).
END>>>

- **Span marking:** sub-heading and sentence 1 `E` (definition, from the 007B journal glossary: "Effects budget, or envelope — the approved limits on what QA may create or spend in the sandbox and the scratch database"). Paragraph 1 sentence 2 `V` (QDB-05 item 1); sentence 3 `V` (QDB-05 item 4). Paragraph 2 `V` (D-08) with one translation. Paragraph 3 `V` (D-19) recast from a list into one sentence — `E` for the recast; final sentence `V`-derived (QDB-20: "The Executor marks every provider object at creation … with the run identifier").
- **Translations flagged (K-07):** D-08 "new Auth identities" → "new identities"; D-19 "the webhook listener's HTTP answers" → "where a listener is used, its HTTP answers"; QDB-20 "including payment methods and clocks" dropped here (product detail; kept as an example in Row QAM-21). The 007B list of thirteen limits (QDB-05 item 2) is NOT reproduced.
- **Relation to live text:** live L188 already says "Live validation that the governing policy reserves for the final repaired candidate runs on that candidate." D-08 is consistent with it and adds the cumulative-ceiling and ruling requirements.
- **Minimal-form note:** one sub-section; the journals' "effect capsule" has no live section, so the nearest real anchor is the Q1 plan (D13).

## Row QAM-10 — §9: series names and budget amendments

- **Contributing IDs:** IN-2026-12-24-020 (D-14, Hub part), IN-2026-12-24-045 (QDB-05 items 2 and 3)
- **Placement:** L151, under `## 9. Approval between the shots` (heading L145)
- **Anchor (exact, end of L151):** "Contract errata follow their separate Architect/Director authority."
- **Operation:** INSERT-AFTER (one paragraph)

<<<BEGIN
Each issuer uses its own prefix for an amendment or finding series: contract amendments `SA-n`; QA Lead plan amendments `QL-n`; Director rulings `DR-n`; findings `F-<shot>-nnn`. A bare "A1" is never reused across issuers. Every budget amendment lists every limit in the envelope with used, remaining and needed, including the campaign time window. The retest budget is requested at adjudication, not at release.
END>>>

- **Span marking:** sentences 1–2 `V` (D-14) recast from a list — `E` for the recast. Sentence 3 `V` (QDB-05 item 2, first sentence). Sentence 4 `V` (QDB-05 item 3).
- **Translations flagged:** D-14 reads "Engineering spec amendments: `SA-n`". In live doctrine the Engineer does not amend the contract (L57: "Contract errata follow their separate Architect/Director authority"; `_templates/QAM/HANDOFFS/ENGINEERING_HANDOFF.md:41` routes a contract question "to the Architect through the ruling lane"), so the series is named "contract amendments `SA-n`" without naming Engineering as issuer. D-14's 10x Lab portion ("`APBM_PLAYBOOK_v1_0.md` (amendment ledger)") parked as XB-2026-12-24-01.
- **Relation to live text:** live L169 reserves `STOP-*` for stops; live module records use `RUL-nn` for Director rulings in the Hub's own history. D-14's `DR-n` is a proposal for module records, not a rename of Hub ruling IDs. Flagged for the Operator.
- **Minimal-form note:** one paragraph at the approval checkpoint, where amendments are issued.

## Row QAM-11 — §9: certify by content when the Director commits last

- **Contributing IDs:** IN-2026-12-24-076 (QDC-14)
- **Placement:** L153, under §9, end of section
- **Anchor (exact, end of L153):** "Do not confuse tested product SHA, QA execution HEAD and evidence/closeout commit."
- **Operation:** INSERT-AFTER (one paragraph)

<<<BEGIN
**Certify by content when the Director commits last.** Where the Director rules that he commits at the end, the work under test is identified by its content. The method has three parts: a content manifest that fingerprints every file; building and serving only from copies that match the manifest; and, after the commit, a read-only check that the commit holds exactly those files, with nothing missing, extra or changed. Evidence then carries forward with nothing rerun. Certification still waits for the commit and the check.
END>>>

- **Span marking:** whole paragraph `E`. The entry's rule is an instruction to the sync ("Make this a named, standard method in the QAM playbook, with its three parts: the manifest, building only from matching copies, and the after-commit check"), so the method is written out from the entry's "What happened" text and from the companion campaign journal §4.3 ("Certification still waits for the commit and the check").
- **Translations flagged:** none.
- **Relation to live text:** consistent with L122 ("use an explicit pending identity, not an invented SHA").
- **Minimal-form note:** one paragraph.

## Row QAM-12 — §10: basics-first preflight

- **Contributing IDs:** IN-2026-12-24-009 (D-03), IN-2026-12-24-065 (QDC-03)
- **Placement:** L157, under `## 10. Shot 2 — Q2 continuous QA` (heading L155)
- **Anchor (exact, end of L157):** "not an automatic requirement to reinstall everything for every future module."
- **Operation:** INSERT-AFTER (one paragraph, a list, one paragraph)

<<<BEGIN
**Preflight first.** The first action of every QA run, within about two minutes, is a basics check, as far as each item applies to the module:

1. Every repository HEAD equals the bound candidate.
2. Each served application is a build of the bound commit. Compare build ID or source-map bytes; a process start time is not proof.
3. The event listener is running, and its secret equals the application's by in-memory comparison.
4. The private credential file is present, with restricted permissions and the expected keys.
5. Database ledgers match the manifest.
6. Browser engines are present.
7. There is enough free disk.
8. One real sign-in completes on each application at the exact addresses the run will use.

If an item the Director owns fails, the Executor stops at once and sends one short message: what is missing, the exact fix, and "reply done". It is never buried in a package after other work.
END>>>

- **Span marking:** lead-in `E` (label; "as far as each item applies to the module" is Claudy's qualifier). Sentence 1 and items 1–7 `V` (D-03) with translations. Item 8 `V`-derived (QDC-03; the companion campaign journal states it as "one real sign-in completes on each app at these addresses"). Final paragraph `V` (D-03).
- **Translations flagged (K-07):** item 1 "Both HEADs equal the bound pair" → "Every repository HEAD equals the bound candidate" (not every module has two repositories); item 3 "Webhook listener" → "The event listener"; item 4 "mode 600" → "restricted permissions" (POSIX-specific); "app" → "application".
- **Supersession (K-08):** none; D-03 (007A) and QDC-03 (ABM007) are complementary.
- **Minimal-form note:** the same list also lands, as a checklist, in the `QAM_PREFLIGHT.md` template (template rows), because the 007A journal asks that it go "into templates, not only prose".

## Row QAM-13 — §10: production builds, and the labelled degraded pass

- **Contributing IDs:** IN-2026-12-24-010 (D-04), IN-2026-12-24-067 (QDC-05, QA half), IN-2026-12-24-068 (QDC-06)
- **Placement:** L159, under §10
- **Anchor (exact, end of L159):** "existence checks prevent empty diffs or greps over nonexistent paths from passing vacuously."
- **Operation:** INSERT-AFTER (one paragraph)

<<<BEGIN
Engineering may run in development mode. QA always runs production builds made from the exact bound commits. Any new pin requires a rebuild and restart, because a running server serves its old build until restarted. The rebuild step in Director instructions shows the build finishing before the start command. QA's own build check runs the exact build command the deployment uses and the strictest builder available, and reports both exit codes with the command text. One exception: when a defect blocks the required runtime mode, the QA Lead may ask the Director for a labelled degraded pass so the run can finish. Results from it never support a certificate by themselves. The plan names the re-proof that follows the repair.
END>>>

- **Span marking:** sentences 1–4 `V` (D-04) with "dev mode" → "development mode". Sentence 5 `V`-derived (QDC-05: "Engineering's completion evidence and QA's Part A both run (a) the exact build command the deployment uses and (b) the strictest builder available, and report both exit codes with the command text"; "QA's Part A" is an undefined campaign label, translated to "QA's own build check") — `E`. "One exception:" `E` (joins the two entries). Remaining sentences `V` (QDC-06).
- **Translations flagged:** none beyond the expansion above.
- **Supersession (K-08):** QDC-06 does not supersede D-04. It is recorded in its journal as "RULED for this campaign (the Director allowed development mode for one pass)" and lands as the Director-granted exception to D-04's rule.
- **Relation to live text:** consistent with L159 ("Fresh-build evidence must come from a QA-controlled build when the claim depends on compilation").
- **Minimal-form note:** one paragraph. The entry's other named homes (`ENGINEER_PLAYBOOK.md` handback; `DEPLOYMENT_PLAYBOOK.md` "local runtime") get no text: the rule is stated once (allocation §2).

## Row QAM-14 — §10: the Director session is a prepared, guided task

- **Contributing IDs:** IN-2026-12-24-017 (D-11), IN-2026-12-24-048 (QDB-08 items 1–6), IN-2026-12-24-080 (QDC-18)
- **Placement:** L165, under §10, end of section
- **Anchor (exact, end of L165):** "never fake an unattended run. Count those touches accurately."
- **Operation:** INSERT-AFTER (three paragraphs)

<<<BEGIN
**A Director session is a prepared, guided task.** Human checks happen in one grouped session. The instruction sheet is a deliverable of the Q1 plan. It says which mailbox to open, the "To" alias for each role, the send time in the Director's time zone, the subject line, what a correct message contains, the path to a gallery of real screens, and one command for a question-and-answer helper. It contains no links and no passwords.

The Executor sends fresh sign-in links immediately before the session. Links are copied, never clicked, where a link works once. The QA Lead walks the Director through it one part at a time, naming the real inbox and the expected screen, confirms each screenshot against the expected values, and compiles his answers into one message for the Executor. The Director never edits a data file. Questions are yes or no with an optional note. "No" is a valid answer and becomes a finding. After each step the Executor runs a read-only verification and answers MATCH or MISMATCH. The Executor does not drive a browser for the Director. Role labels are always translated into the real inbox. Gallery screenshots are taken without keyboard focus.

Where the walkthrough and automated QA would share data, the walkthrough gets its own stack and a build sheet. The sheet states the commits, the build mode, the addresses, how each prepared state was made, and what could not be done.
END>>>

- **Span marking:** lead-in `V` (QDB-08 title, reworded "is" → kept). Paragraph 1: sentence 1 `V` (D-11, first clause); sentence 2 `V` (QDB-08 item 1, first clause); sentence 3 `V` (QDB-08 item 1) recast as a sentence — `E`; sentence 4 `V` (QDB-08 item 1). Paragraph 2: sentence 1 `V` (QDB-08 item 2, first sentence); sentence 2 `V` (QDB-08 item 3) with a condition added — `E`; sentence 3 merges QDB-08 item 4 with D-11 ("names the real inbox and the expected screen") — `E`; sentences 4–6 `V` (QDB-08 items 4–5); sentences 7–9 `V` (D-11); sentence 10 `V` (QDB-08 item 6, first sentence). Paragraph 3 `V` (QDC-18).
- **Translations flagged (K-07):** QDB-08 item 2 "Links expire in about an hour" dropped (a provider setting); item 3 "Each works once" folded into "where a link works once"; item 6's incident ("One taken with focus on a skip link looked like a broken header and had to be checked on three browsers") dropped; D-11 "Fresh identities use plus-addresses on an inbox the Director already controls" dropped (a mail-provider technique; available as practice, not doctrine); D-11 "(\"second owner\")" example dropped.
- **Supersession (K-08) — evidence required by the ruling:** D-11 (007A) says the grouped session happens "near the end of Q2 or Q4". The later journals place the walkthrough "inside Q2" under a decision they call DC-001, whose text is not in the approved intake. The timing words "near the end of Q2 or Q4" are therefore NOT landed here, and live L165 ("group independent ones near the end") is left as the only timing statement. If the supplemental item for DC-001 is approved (map §Q), its timing rule is added in its own row.
- **Named home that does not exist:** "the human-check template" (GAP-2026-12-24-03) — carried by this prose.
- **Minimal-form note:** attaches to the existing human-judgment paragraph.

## Row QAM-15 — §11: a failure is a finding; what a stop reply contains; a declined check

- **Contributing IDs:** IN-2026-12-24-008 (D-02), IN-2026-12-24-042 (QDB-02), IN-2026-12-24-069 (QDC-07)
- **Placement:** L182, under `## 11. Stops, findings and repairs` (heading L167)
- **Anchor (exact, end of L182):** "Resume from preserved state after resolution rather than silently repeating the campaign."
- **Operation:** INSERT-AFTER (three paragraphs)

<<<BEGIN
A product failure, of any severity, is a finding: record it, mark dependent checks BLOCKED with the finding ID, and continue all unaffected work. Only the eight stop types above stop work, and only the affected items unless isolation is impossible. A decision the Executor would otherwise ask the Lead for mid-run is taken conservatively inside the approved plan and logged as a Lead-review item for ratification. Example: an authority boundary — a fixture script that would touch real identities — blocks that item, not the run.

Explicit Director stop instructions and existing authority, safety, privacy, evidence and effects limits remain binding. If an unclassified situation creates uncertainty about authorized execution, stop the affected activity and escalate rather than assuming permission.

A stop record names one stop type and the one thing needed to resume. The QA Lead's reply resolves that and nothing else. Findings in a partial package are acknowledged as received, not classified.

A declined check is recorded as BLOCKED with the Executor's reason. The QA Lead may clarify once. After a second refusal the QA Lead plans other evidence or carries the question as an open risk, and does not reword the request to get it through.
END>>>

- **Span marking:** paragraph 1 sentences 1–3 `V` (D-02) with one translation; sentence 4 `V`-derived (D-02: "Add an example to QAM §11 showing that an authority boundary (for example, a fixture script that would touch Auth identities) blocks that item, not the run") — `E` for the recast. Paragraph 2 `V` (QDB-02). Paragraph 3 `V` (QDC-07) with one translation.
- **Translations flagged (K-07):** D-02 "Only the eight QAM §11 stop types (identity, contract, environment, auth, authority, instrument, evidence, privacy)" → "Only the eight stop types above" (the table is directly above); "Auth identities" → "real identities"; QDC-07 "she plans … She does not reword" → "the QA Lead plans … and does not reword" (the seat has no gender in doctrine).
- **Relation to live text — narrows a live clause:** live L161 says "An isolated product FAIL is recorded and unaffected checks continue unless the plan's stop conditions require otherwise." D-02 with Row QAM-01 (D-01) means a plan may apply the eight stop types but may not add others. L161 is not edited; the narrowing is stated here. Flagged for the Operator.
- **Named home that does not exist:** "the stop-record template" (GAP-2026-12-24-03).
- **Minimal-form note:** three short paragraphs after the stop table and its closing paragraph.

## Row QAM-16 — §11: when Q2 is complete (the one-shot guard)

- **Contributing IDs:** IN-2026-12-24-041 (QDB-01), IN-2026-12-24-064 (QDC-02)
- **Placement:** L186, under §11 — between the classification paragraph (L186) and the repair chain (L188)
- **Anchor (exact, end of L186):** "neither charge them to a new module nor waive a release-blocking issue without the governing disposition."
- **Operation:** INSERT-AFTER (one paragraph, a list, one paragraph)

<<<BEGIN
**When Q2 is complete.** A returned package is not a finished Q2. Q2 is complete only when no check is blocked or unrun for a reason that could be resolved without changing the product. Before any message that names the Engineer or a repair, the QA Lead answers in writing:

1. Is any check blocked or unrun for a reason that is not a product defect? Then resolve the stop and resume.
2. Is a planned human walkthrough still pending inside Q2? Then Q2 is open.
3. Would the repair unblock testing? That is still not a reason; find a way to keep testing first.

If it is not Q2 complete, the only instructions allowed are: keep testing; record the finding; mark a dependent test "blocked by" that finding; resolve a genuine stop. Dispositions are written once, for all findings together, after the complete package. No Engineer prompt exists before that, not as a draft and not "in parallel". One exception path exists: the Director may authorize an early, bounded repair in writing.
END>>>

- **Span marking:** lead-in `E`. "A returned package is not a finished Q2." `V` (ABM007 doctrine journal, short-list item 2). Sentence 3 and the three questions `V` (QDC-02). Final paragraph: sentences 1–3 `V` (QDB-01, with its opening clause "Before sending anything … the QA Lead checks the recorded state." absorbed by the lead paragraph); last sentence `V`-derived (QDC-02: "the Director may authorize an early, bounded repair in writing") — `E` for the lead-in "One exception path exists:".
- **Translations flagged:** none.
- **Supersession (K-08) — evidence:** the 007B journal says of QDB-01: "`QDC-02` adds three written questions and a Director-authorized exception path. Merge the two; keep the three questions." Both entries are marked RULED by the Director's enforcement; nothing is overridden — the texts are merged as their author asked.
- **Relation to live text:** agrees with live L23 ("Repair and retest are conditional, after findings") and L161.
- **Minimal-form note:** placed immediately before the repair chain it guards.

## Row QAM-17 — §11: after the repair chain — routing option, repair without touching QA's environment, standing authority, field note

- **Contributing IDs:** IN-2026-12-24-044 and -081 (QDB-04, QDC-19 — pointer), IN-2026-12-24-055, -056, -057 (QDB-15, -16, -17 — pointer), IN-2026-12-24-058 (QDB-18), IN-2026-12-24-043 (QDB-03)
- **Placement:** L188 and L190, under §11
- **Anchor A (exact, end of L188):** "Preserve all prior attempts."
- **Operation A:** INSERT-AFTER (two paragraphs)

<<<BEGIN
Where direct routing is active (§3), the QA Lead issues the bounded repair instruction in place of the Architect's. Either way, the instruction carries what `RRM_PLAYBOOK.md` §9 requires: allowed and forbidden areas, the sweep for the same defect, the stop-and-ask rule at the edge, and the required return. The Engineer proves a repair without writing to QA's environment. The Engineer delivers a migration ready to apply. The Executor applies it forward at retest entry and proves retained fixtures unchanged.

**Standing authority of the QA Executor.** Within an existing authorized QA campaign, the QA Executor may autonomously: retest accepted defects following repairs; run required regression suites; execute approved automated and manual checks; run approved browser tests, including Playwright where applicable; restart the isolated QA runtime; use approved QA credentials; and collect and organize QA evidence. Repeated Director authorization is unnecessary for these previously approved activities within their original scope and operating limits. No repeated Director release is required for previously authorized retest activities; `RELEASED FOR Q4` is a QA Lead dispatch and readiness state. Changed scope, new effects, new authority or explicit stop conditions require appropriate renewed authorization. Standing authority does not permit: application implementation changes; unauthorized application repository Git mutations; expansion of the approved test scope; production access; new external side effects; unapproved financial transactions; changes to Director or Engineer runtimes; bypassing credential or data restrictions; overriding explicit stop conditions; or self-certification or QA Lead adjudication. Standing authority expires with the campaign or earlier explicit revocation.
END>>>

- **Anchor B (exact, L190, whole paragraph):** "RRM-004 demonstrated no product repair round. This repair protocol carries forward the supplied governing doctrine; it is not a capability proved by that pilot."
- **Operation B:** INSERT-AFTER (one sentence, same paragraph)

<<<BEGIN
 Later modules did exercise it: repair and retest rounds ran under this protocol in November and December 2026, and the additions to this section come from those runs.
END>>>

- **Span marking (A):** paragraph 1 sentences 1–2 `E` (pointers; ruling K-04 and allocation rule 1). Sentence 3 `E` (compresses QDB-18's "What happened": "The Engineer proved repairs on a local database and at unit level, with no writes to the scratch database and no sandbox effects"). Sentences 4–5 `V` (QDB-18). Paragraph 2: lead-in `E`; body `R` — the Director's standing QA Executor authority (Gate 2 policy ruling 15), its two lists set as sentences, items verbatim. It replaces the wording of QDB-03.
- **Span marking (B):** `E` — a statement of fact about the field runs. It rests on the intake journals (CLAIM) and on the executed project records reviewed as supplemental evidence (see `REFERENCE_INDEX.md` Part B). Strike it to leave L190 exactly as it is.
- **Translations flagged (K-07):** none in the ruled text. The tool wording was settled by open reading 4 (see the amendments section at the end of this file).
- **High-risk note — resolved by ruling:** QDB-03 proposed a wider grant (fix QA-only hygiene problems; raise one sandbox effects limit once by up to half). The Director did not adopt that wording. The ruled text lets the Executor repeat already-approved activities without a new authorization and lists ten things it does not permit, including "Expansion of the approved test scope" and "New external side effects". What QDB-03 asked for beyond that is not landed.
- **Minimal-form note:** L188 itself is not edited.

## Row QAM-18 — §12: private materials live outside repositories — WITHDRAWN: REJECTED BY THE DIRECTOR (ruling K-13, 2026-12-24)

> **Ruling K-13:** "REJECT the proposed relocation of the established QA credential file outside the project. Retain the established .env.qa.local convention inside the local application project. … Preserve the existing locked doctrine accordingly." This row does not land. D-16's first rule is not adopted. Live `QAM_PLAYBOOK.md:198` and the locked SR-5 stand as written. The text below is kept only as the record of what was proposed.

> **Status of this row: NOT PROPOSED.** Recommended disposition for D-16's first rule: DEFERRED. The propagation search found the same in-repository rule in six template lines, one of them inside the locked standing requirements: `_templates/QAM/QAM_RISK_REQUIREMENTS.md:26` (SR-5, "file proved ignored AND untracked"), which by `QAM_RISK_REQUIREMENTS.md:18` changes only through "a new QA Lead adoption record with a new version". Changing the playbook alone would leave the Hub contradicting its own standing requirement. The text below is kept ready for the job that carries that adoption record. If the Operator rules otherwise at Gate 2, this row and the five conditional template spans in `C_QAM_TEMPLATES.md` §1.2 land together, and SR-5 is flagged as contradicted until the QA Lead re-adopts.

- **Contributing IDs:** IN-2026-12-24-022 (D-16, first rule)
- **Placement:** L198, under `## 12. Browser work and credentials` (heading L192)
- **Operation:** REPLACE two sentences inside L198; the rest of L198 is unchanged

Old sentence 2 of L198:
```
The Director creates the declared ignored QA credential file, normally `.env.qa.local`, with module-specific keys.
```
New:

<<<BEGIN
Private files never live in a repository, even ignored: QA credential files, inbox maps, login sheets. The Director creates the declared QA credential file in a private folder outside every repository, with module-specific keys.
END>>>

Old sentence 4 of L198:
```
Prove the file is ignored AND untracked, validate its schema without emitting values, and have only the authorized local helper read values into process memory.
```
New:

<<<BEGIN
Prove the file sits outside every repository, validate its schema without emitting values, and have only the authorized local helper read values into process memory.
END>>>

- **Span marking:** "Private files never live in a repository, even ignored: QA credential files, inbox maps, login sheets." `V` (D-16). The two rewritten sentences `E` (the smallest rewording of the live sentences that makes them agree with D-16).
- **Translations flagged:** none.
- **THIS ROW CHANGES A LIVE RULE — map §K, decision K-13.** Live QAM v1.0 says the credential file is an ignored file inside the repository ("normally `.env.qa.local`"; "Prove the file is ignored AND untracked"). D-16 says the opposite. They cannot both stand. D-16's status is "Standing; strengthens APBM-003 D-06"; its evidence line: "The credential file was first proposed inside the OwedBook repository" and corrected to a private folder. The same wording appears in the `QAM_PREFLIGHT.md` template and must move with it (template rows). If the Operator declines K-13, this row is struck and D-16's first rule becomes NO-CHANGE with the live text standing.
- **Minimal-form note:** two sentences replaced; three other sentences of L198 untouched.

## Row QAM-19 — §12: private debug artifacts; tools that read real settings files

- **Contributing IDs:** IN-2026-12-24-061 (QDB-21), IN-2026-12-24-083 (QDC-21)
- **Placement:** L202, under §12, end of section
- **Anchor (exact, end of L202):** "if unavoidable, declare its temporary path and cleanup before use."
- **Operation:** INSERT-AFTER (two paragraphs)

<<<BEGIN
QA sets a restrictive file mask before any browser or trace tool runs, keeps all diagnostics inside one private directory, and scans for private values before every export. QA credentials are always disposable and never shared with any other environment. They are dedicated QA credentials only; production credentials are never used as QA fixtures.

A tool that reads a real settings file — for example a migration tool that takes its connection settings from the local environment file — is run by the Director, or under a written, one-time exception. QA builds use their own settings files, with names only ever reported, never values.
END>>>

- **Span marking:** paragraph 1 `V` (QDB-21). Paragraph 2 sentence 1 `E` (QDC-21's rule is an instruction to the sync: "State in the QAM and deployment playbooks which tools read real settings files, and that those are run by the Director or under a written, one-time exception"; the example comes from its "What happened"). Sentence 2 `V` (QDC-21).
- **Translations flagged:** none.
- **Status note:** QDC-21 is "RULED for this campaign". Proposed as standing; a `DEPLOYMENT_PLAYBOOK.md` pointer is in that document's rows.
- **Minimal-form note:** two paragraphs at the end of the credentials section.

## Row QAM-20 — §13: QA Lead decision files enter the repository when issued

- **Contributing IDs:** IN-2026-12-24-054 (QDB-14), IN-2026-12-24-024 (D-18)
- **Placement:** L210, under `## 13. Automatic review packages` (heading L204)
- **Anchor (exact, end of L210):** "No reconstructing a missing letter from another seat's summary."
- **Operation:** INSERT-AFTER (one paragraph)

<<<BEGIN
Each QA Lead decision — an approval, an adjudication, a ruling, a binding, a certificate — is a file with a fingerprint. The Executor imports it into the module's QA handoff folder by fingerprint at the moment it is issued, and the record cites the file, not the chat. The repository record is then complete without the Lead having file access, and without a catch-up step at closeout.
END>>>

- **Span marking:** sentence 1 `V` (QDB-14) with the dash-enclosed list added — `E` (the kinds are taken from D-18: "adjudications, rulings and certificate"). Sentence 2 `V` (QDB-14). Sentence 3 `E` (joins D-18's stated purpose, "so the repository record is complete without the Lead having file access", to QDB-14's evidence, "Closeout needed a catch-up step").
- **Supersession (K-08) — evidence:** D-18 (007A) says the Executor "transcribes them verbatim … at the next run or at cleanup". QDB-14 (007B) replaces transcription with import of the issued file at issue. Evidence that transcription failed: 007B — "at the end could not transcribe the certificate, because it never had the file"; ABM007 campaign journal, mistake 7 — "The certificate in the repository is therefore a transcription that differs from the issued file in three glossary lines." D-18 is a QA Lead proposal ("Standing"), not a Director ruling, so no ruling is overridden. D-18's mechanism is not landed; its purpose is.
- **Relation to live text:** agrees with and strengthens L210 ("Include exact certification/approval text when someone is instructed to transcribe it").
- **Minimal-form note:** one paragraph.

## Row QAM-21 — §14: cleanup — sequence, run markers, preserved failed artifacts

- **Contributing IDs:** IN-2026-12-24-022 (D-16, cleanup sequence), IN-2026-12-24-060 (QDB-20), IN-2026-12-24-015 (D-09)
- **Placement:** L220, under `## 14. Cleanup, certification and closeout` (heading L214)
- **Anchor (exact, end of L220):** "Protected recovery/session files require their own authority."
- **Operation:** INSERT-AFTER (one paragraph, a list, two paragraphs)

<<<BEGIN
Cleanup runs after the verdict and before closeout, in this order:

1. Scan every retained file and ZIP for credential values, while the source still exists.
2. Delete the QA credential file.
3. Close owned browsers and processes.
4. Remove disposable debris; keep evidence, helpers and receipts.
5. Move review ZIPs to a private archive outside the repository, keeping receipts in the repository; from then on the receipt is the record.
6. List every retained fixture and provider object by ID.
7. Prove the cleanup changed only QA paths.

Verify successful archival before removing the repository copy. The private archive is Director-controlled storage outside the repository; its location is project-specific. Each receipt carries identifiers, checksums, the archive date and a retrieval reference. The Executor prepares the records commit kit for the Director (`ENGINEER_PLAYBOOK.md` §17). The cleanup report lists residue by object type with the reason. Every provider object QA created carries the run identifier from creation (§8), including secondary objects such as payment methods and simulated clocks. Ownership is never inferred from a general tag.

When a live journey leaves a real broken state, QA does not clean it up or repair it by hand. It is retained by ID. After the repair, the product's own operator recovery path is exercised on it, with read-only provenance checks first and an idempotent rerun after.
END>>>

- **Span marking:** lead-in sentence `V` (D-16: "Cleanup runs after the verdict and before closeout") with "in this order" — `E`. Items 1–7 `V` (D-16). Paragraph after the list: sentence 1 `V` (QDB-20); sentence 2 `V`-derived (QDB-20: "The Executor marks every provider object at creation, including payment methods and clocks, with the run identifier") — `E` for the recast; sentence 3 `V` (QDB-20). Last paragraph `V` (D-09) with one translation.
- **Translations flagged (K-07):** D-09 "(a paid owner with no store)" dropped; QDB-20 "clocks" → "simulated clocks". D-16's last sentence reads "The Executor prepares the records commit kit (D-07) for the Director"; "(D-07)" → "(`ENGINEER_PLAYBOOK.md` §17)", where the commit kit lands (Row ENG-01).
- **Relation to live text — item 5 modifies a live practice:** live L208 says the canonical destination of review packages is `QAM/HANDOFFS/…zip` and "the module copy remains canonical". Item 5 moves review ZIPs out of the repository at cleanup, leaving receipts. L208 is not edited (it governs the campaign); this row governs what remains after cleanup. Executed project records show review ZIPs committed to Git in an earlier module (supplemental evidence). Flagged for the Operator.
- **Minimal-form note:** attaches after the existing retention paragraph. Live L218 already covers items 1–2 in prose; the ordered list is added because the entry's evidence is an ordering failure.

## Row QAM-22 — §14: what a certificate separates

- **Contributing IDs:** IN-2026-12-24-059 (QDB-19), IN-2026-12-24-101 (PDC-18), IN-2026-12-24-078 (QDC-16, certificate part)
- **Placement:** L222, under §14
- **Anchor (exact, end of L222):** "Product Gate Q, pilot-process evaluation, cleanup acceptance and Gate D remain separate claims."
- **Operation:** INSERT-AFTER (one paragraph)

<<<BEGIN
The certificate separates three things: known risks that need the Director's acceptance, numbered; standing limitations that are not risks of this build; and backlog. Acceptance is recorded in the Director's own words with anything he excludes. The certificate states what it does not cover. Every number in a verdict's narrative is a number in one of its tables.
END>>>

- **Span marking:** sentences 1–2 `V` (QDB-19). Sentence 3 `V` (QDC-16, last sentence; also in Row QAM-08, repeated here because this is where a certificate is written — strike one if the Operator prefers a single statement). Sentence 4 `V` (PDC-18).
- **Translations flagged:** none.
- **Minimal-form note:** one paragraph after the verdict paragraph. The verdict vocabulary at L222 is not touched.

## Row QAM-23 — §14: after the certificate — product changes, and deploying the certified commits

- **Contributing IDs:** IN-2026-12-24-023 (D-17), IN-2026-12-24-075 (QDC-13)
- **Placement:** L224, under §14, end of section
- **Anchor (exact, end of L224):** "Gate D is separately scoped and authorized when required."
- **Operation:** INSERT-AFTER (two paragraphs)

<<<BEGIN
A certificate covers its exact candidate only. Do not represent an uncertified successor as the original QA-certified candidate. There is one narrow exception, for genuinely cosmetic, non-functional changes after QA certification — for example typographical corrections, purely presentational adjustments and non-functional documentation corrections. It requires all of these: the exact change is identified and recorded; an impact assessment confirms non-functional scope; appropriate targeted verification is completed; accessibility, usability and layout implications are considered where applicable; explicit written Director acceptance; the original certified candidate remains identifiable; and the subsequent candidate and the permitted difference are recorded accurately. The Engineer supplies the exact diff, the impact assessment and initial verification. The QA Lead reviews the classification and determines proportionate independent verification. The QA Executor performs targeted checks where applicable. The Director provides final written acceptance. Functional changes require appropriate QA retesting and an updated certification disposition. This includes changes affecting business logic, authentication and authorization, payments, data handling, database behavior, infrastructure, security, functional UI behavior, and configuration affecting runtime behavior. There is no broad Director waiver permitting arbitrary functional changes to bypass QA. A small cosmetic correction must not automatically trigger an entire new QA campaign: apply proportional verification.

Where deployment comes before closeout, two procedures are permitted. The existing procedure commits the durable records first and proves the documentation-only successor from the complete diff (`DEPLOYMENT_PLAYBOOK.md` §5). The alternative procedure deploys the exact certified commits before the permitted post-deployment records are completed. It is flexibility in record-completion timing, not permission to bypass QA, release controls, security requirements or Director authority. Its conditions are mandatory: the exact QA-certified deployment candidate; the required pre-deployment approvals; the Director's deployment authorization; the required pre-deployment checks; deployment identity and target established before deployment; traceability preserved throughout; outstanding deployment records completed immediately after deployment; and no release declared fully closed until its required records are complete. Under the alternative the records are committed once, behind a path guard that refuses any path outside the records folders, with a diff proving that no product file differs from the certified commit. The cosmetic exception above does not independently authorize deployment of an uncertified product under this procedure. The certificate's conditions say which procedure is used.
END>>>

- **Span marking:** paragraph 1: sentence 1 `V` (D-17) with "its exact pair only" → "its exact candidate only"; every other sentence `R` — the Director's post-certification change exception (Gate 2 policy ruling 16), its lists set as sentences, items verbatim; "for example" and "It requires all of these" are `E` connectives. Paragraph 2: sentences 1–2 `E` (framing; sentence 2 restates the live rule); sentence 3 `R` (ruling K-15: "deploy the exact certified commits before completing permitted post-deployment records"); sentence 4 `R` verbatim apart from the opening "It is"; sentence 5 `R` (the eight mandatory conditions, verbatim items); sentence 6 `V`-derived (QDC-13: "Records are committed once, after deployed verification, behind a path guard and a diff against the certified commit"); sentence 7 `E`.
- **How paragraph 2 came to this form (ruling K-15):** QDC-13 is marked RULED in its journal. The executed records showed that the amendment it cites was written by the proposing seat, while the live order rests on Director rulings RUL-03 and RUL-10. That was put to the Director as decision K-15. The Director approved both procedures and attached eight mandatory conditions to the alternative. The step-by-step reconciliation with RUL-03 and RUL-10 is in map §K.2.
- **Translations flagged (K-07):** "pair" (two repositories) → "candidate". D-17's "Engagement note: 007A used B for U-1 to U-3" is not landed.
- **What did not land from D-17:** its two routes, (A) merge the certified bytes and follow up separately, and (B) merge a named uncertified change under a written Director acceptance. Ruling 16 replaces them: only genuinely cosmetic, non-functional changes may follow a certificate without a retest, and "There is no broad Director waiver permitting arbitrary functional changes to bypass QA".
- **Relation to live text:** agrees with `RRM_PLAYBOOK.md` §10 (L113): "a product change found at cleanup returns through QA, never buried in cleanup or closeout." Live L224 ("Verify documentation-only successors before extending the recorded identity") is not edited; the cosmetic exception is the only non-documentation successor now allowed, and it must be recorded as a different candidate.
- **Minimal-form note:** two paragraphs at the end of the section.

## Row QAM-24 — §17: record the layer that found each defect

- **Contributing IDs:** IN-2026-12-24-062 (QDB-22)
- **Placement:** L247, under `## 17. Metrics and evidence limits` (heading L245)
- **Anchor (exact, end of L247):** "Zero interventions is a target, not a reason to suppress an access problem."
- **Operation:** INSERT-AFTER (one paragraph)

<<<BEGIN
The findings register records, for each product finding, the layer that found it: unit, local database, live provider events, browser on a named engine, or human observation. The module's metrics report the count per layer, with Director touches, stops by type and repair rounds.
END>>>

- **Span marking:** `V` (QDB-22).
- **Translations flagged:** none.
- **Minimal-form note:** one paragraph. The matching column lands in the `FINDINGS.md` template (template rows).

---

## Entries considered for this document and NOT given text here

| Entry | Why |
|---|---|
| D-06 (IN-…-012) — repairs stay on the QA branch | Already true in live text: L188 "Engineer repairs approved paths on the QA line"; `RRM_PLAYBOOK.md` §7 L87. The new part (read-only Executor, byte-copy proof) lands in `RRM_PLAYBOOK.md` §7. NO-CHANGE proposed for this document. |
| D-13 (IN-…-019) — decisions asked once | Primary home `QA_PLAYBOOK.md` §4. |
| D-10 (IN-…-016) — evidence layers | Primary home `QA_PLAYBOOK.md` §8. |
| QDC-05 (IN-…-067), D-05 (IN-…-011) | Primary home `ENGINEER_PLAYBOOK.md`; pointers in Row QAM-05. |
| QDC-09, -10, -11 (IN-…-071 … -073) | Primary home `DEPLOYMENT_PLAYBOOK.md`. |
| QDC-15 (IN-…-077) | Primary home `RRM_PLAYBOOK.md`. |
| QDC-20 (IN-…-082) | Primary homes `QA_PLAYBOOK.md` §29 and `AUTH_MANUAL.md`. |

## Existing live text checked against the incoming entries

| Path:line | Quote | Relation | Note |
|---|---|---|---|
| `QAM_PLAYBOOK.md:23` | "Repair and retest are conditional, after findings." | AGREES | Rows QAM-15, -16 |
| `QAM_PLAYBOOK.md:99` | "there must be no long custom kickoff prompt containing missing operating rules" | AGREES, guarded | Row QAM-04 last sentence of paragraph 1 |
| `QAM_PLAYBOOK.md:107` | "The QA Lead need not review every engineering packet before work begins." | AGREES | No entry lands a pre-build QA Lead review as a rule |
| `QAM_PLAYBOOK.md:139` | "Main-dev, scratch and replica are module-specific approvals; never choose one by habit." | AGREES | Drives the "approved QA target" translation in Rows QAM-07, -17 |
| `QAM_PLAYBOOK.md:161` | "unaffected checks continue unless the plan's stop conditions require otherwise" | NARROWED | Row QAM-15 |
| `QAM_PLAYBOOK.md:165` | "Declare required human checks beforehand and group independent ones near the end." | AGREES | Row QAM-14 |
| `QAM_PLAYBOOK.md:188` | "Lead disposition → Architect ruling/bounded repair instruction → Engineer repairs approved paths on the QA line" | PRESERVED | Ruling K-04; Rows QAM-02, -17 |
| `QAM_PLAYBOOK.md:190` | "RRM-004 demonstrated no product repair round." | STILL TRUE of RRM-004; overtaken as a statement about the Factory | Row QAM-17 operation B |
| `QAM_PLAYBOOK.md:198` | "The Director creates the declared ignored QA credential file, normally `.env.qa.local`" | CONFLICTS with D-16 | Row QAM-18; decision K-13 |
| `QAM_PLAYBOOK.md:208` | "the module copy remains canonical" | MODIFIED after cleanup | Row QAM-21 item 5 |
| `QAM_PLAYBOOK.md:224` | "durable records committed" before closeout | ORDER CHANGED in one case | Row QAM-23 |
| `QAM_PLAYBOOK.md:241` | "ABM, APBM … their methodology is not Factory DocSet doctrine" | BOUNDARY | Drives every K-11 translation |

---

## Revision log — after the Director's Gate 2 policy rulings (`GATE2_POLICY_RULINGS_2026-12-24.md`)

`R` = DIRECTOR-RULED wording (the Director's own words). Rows not listed here are unchanged from the map presented at 14:45.

| Row | What changed | Ruling |
|---|---|---|
| QAM-17, second paragraph | The journal's wording (QDB-03: a grant by the QA Lead; fix QA-only hygiene problems; raise one sandbox limit once by up to half; six hard lines) is REPLACED by the Director's standing authority: seven autonomous activities, ten things it does not permit, and its expiry. The limit-raising power is gone: "Expansion of the approved test scope" and "New external side effects" are on the not-permitted list. Marking: lead-in `E`; body `R`, recast from the ruling's two lists into sentences. "approved Playwright tests" is the Director's wording, kept verbatim. | §15 |
| QAM-23, first paragraph | D-17's two routes — including route (B), a named functional or UI change merging uncertified under Director acceptance — are REPLACED by the Director's narrow exception for genuinely cosmetic, non-functional changes, with seven requirements, the list of nine kinds of functional change that always need retesting, and "no broad Director waiver". Sentence 1 stays `V` (D-17). The rest `R`. | §16 |
| QAM-23, second paragraph | QDC-13 now lands as the Director-approved alternative procedure with its eight mandatory conditions, beside the existing procedure. Marking: `R` for the conditions and the "flexibility in record-completion timing" sentence; `E` for the framing; the path-guard sentence `V`-derived (QDC-13). Reconciliation with RUL-03 and RUL-10: map §K. | K-15 |
| QAM-18 | WITHDRAWN. Rejected by the Director. | K-13 |
| QAM-19, first paragraph | One sentence added: "They are dedicated QA credentials only; production credentials are never used as QA fixtures." Marking `R` (two of the ruling's six requirements; the other four are already live at `QAM_PLAYBOOK.md:198`: excluded from Git — "ignored AND untracked"; values never committed; never exposed in "commands, logs, exceptions, screenshots, traces, JSON and ZIPs"; the authorized local helper reads them for the Executor). | K-13 |
| QAM-21, item 5 and the intro to D-16 | Unchanged in text. Note: with K-13 rejected, D-16's cleanup sequence still lands; its item 2 ("Delete the QA credential file") agrees with live L218. Item 5 (review ZIPs leave the repository at cleanup) had no ruling and is in the Architect's sensitive-row review. | — |
| QAM-S1 (in `Q_SCOPE_AMENDMENT_01.md`) | APPROVED; now a proposed row with ID IN-2026-12-24-110; text extended with the Director's record requirements. | SA-1 |
| QAM-R1 … QAM-R6 (in `C_REGRESSION.md`) | NEW rows: the mandatory regression component. | SA-2 |
| QAM-00 (L8, the "Template set" header line) | Lands, because template set v0.4 was approved in principle. Exact replacement of the clause after the dash: "set v0.3 accepted by the QA Lead (ACCEPT WITH EXACT AMENDMENTS, 2026-10-14) with standing requirements QAM-SR v1.0; set v0.4 additions approved by the Director (2026-12-24) and not yet reviewed by the QA Lead; set version and review status recorded in its `README.md`." Marking `E`. | K-18 |

**Revised Version History row for this document** (replaces the one at the top of this file):

```
| 1.1 | <EXECUTION-DATE> | Field lessons from the first module runs on a production project (November–December 2026) and Director rulings of 2026-12-24, landed by DocSet Sync `SYNC_2026-12-24_cyber-pharma-field-learnings`. Additions, no renumbering; one live clause replaced (§10: an isolated FAIL yields only to a §11 stop type). §3 QA Lead reads governing text before instructing; optional direct QA Lead routing for one named module. §4 frozen files and append-only logs fingerprinted separately. §5 and §8 the mandatory regression component (`QAM/REGRESSION/`). §6 instructions after Q1 travel as files; facts name where they were read. §7 handback records a production-build journey walk, build proof and event-delivery coverage. §8 readiness closed in Q1; QA Executor owns the isolated QA runtime; real cast; route to `main`; the effects envelope; plan design rules. §9 issuer-unique series names; budget amendments; certify by content. §10 basics-first preflight; production builds and the labelled degraded pass; mandatory human Director walkthrough within Q2; the prepared Director session; Q2 executes the regression plan. §11 a failure is a finding; when Q2 is complete; stop answers; standing authority of the QA Executor; declined checks; migration and regression at retest. §12 private debug artifacts; dedicated QA credentials; tools that read real settings files. §13 QA Lead decision files enter the repository when issued. §14 preserved failed artifacts; cleanup sequence; run markers; certificate parts; regression before Gate Q; the narrow post-certification cosmetic exception; two permitted record-completion procedures around deployment. §17 the layer that found each defect. §18 a conforming pack carries the regression component and the walkthrough. Header: template set v0.4. [IN-2026-12-24-007 … -011, -014, -015, -017, -018, -020 … -025, -041 … -070, -074 … -076, -078 … -081, -083, -087, -091, -093, -101, -110, -111] |
```

---

## Amendments under the Director's Gate 2 conditional approval with the Architect's review reply, 2026-12-24 (`GATE2_CONDITIONAL_APPROVAL_2026-12-24.md`)

`A` below marks wording given in that approval (the Architect's reply as approved by the Director). `E` marks the Engineer's connecting or reconciling words, made under its instruction "Reconcile all corresponding wording."

| Row | Amendment | Marking |
|---|---|---|
| QAM-17, second paragraph | "run approved Playwright tests" → "run approved browser tests, including Playwright where applicable" (open reading 4). Two sentences added after "…operating limits." (open reading 1): "No repeated Director release is required for previously authorized retest activities; `RELEASED FOR Q4` is a QA Lead dispatch and readiness state. Changed scope, new effects, new authority or explicit stop conditions require appropriate renewed authorization." | `A`; the clause about `RELEASED FOR Q4` is `A` recast ("Preserve RELEASED FOR Q4 as a QA Lead dispatch and readiness state rather than a repeated Director approval requirement") |
| QAM-23, first paragraph | Four sentences added after the seven requirements (open reading 2): "The Engineer supplies the exact diff, the impact assessment and initial verification. The QA Lead reviews the classification and determines proportionate independent verification. The QA Executor performs targeted checks where applicable. The Director provides final written acceptance." | `A` verbatim apart from "the" before "impact assessment" |
| QAM-23, second paragraph | One sentence added: "The cosmetic exception above does not independently authorize deployment of an uncertified product under this procedure." | `A` recast ("The cosmetic merge exception does not independently authorize deployment of an uncertified product under the certified-commit deployment procedure") |
| QAM-21, item 5 | Replaced with the approved text: "Move review ZIPs to a private archive outside the repository, keeping receipts in the repository; from then on the receipt is the record." Three sentences added at the start of the paragraph after the list: "Verify successful archival before removing the repository copy. The private archive is Director-controlled storage outside the repository; its location is project-specific. Each receipt carries identifiers, checksums, the archive date and a retrieval reference." No workstation path is named. | `A`; sentences 2–3 `A` recast (open reading 3) |
| QAM-15 | CONFIRMED, option (a). One paragraph added after the first: "Explicit Director stop instructions and existing authority, safety, privacy, evidence and effects limits remain binding. If an unclassified situation creates uncertainty about authorized execution, stop the affected activity and escalate rather than assuming permission." | `A` verbatim |
| QAM-15b (new, below) | Reconciles the one live clause that Row QAM-15 narrowed. | `E` |
| All other QAM rows, QAM-R1 … R6, QAM-S1, QAM-02, QAM-00 | CONFIRMED without change. | — |

## Row QAM-15b — §10: the closing clause of line 161 (reconciliation with Row QAM-15)

- **Contributing IDs:** IN-2026-12-24-008 (D-02), IN-2026-12-24-007 (D-01)
- **Placement:** `03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md` L161, under `## 10. Shot 2 — Q2 continuous QA` (heading L155)
- **Anchor (exact, end of L161):** "An isolated product FAIL is recorded and unaffected checks continue unless the plan's stop conditions require otherwise."
- **Operation:** REPLACE the closing clause only — "unless the plan's stop conditions require otherwise." becomes the text below. Every other word of L161 is unchanged.

<<<BEGIN
unless a stop type in §11 applies.
END>>>

- **Result:** the sentence reads "An isolated product FAIL is recorded and unaffected checks continue unless a stop type in §11 applies."
- **Span marking:** `E`. Authority: the approval's "CONFIRM OPTION A with the template amendment … Reconcile all corresponding wording." Without this, L161 would still invite plan-specific stop conditions that Row QAM-15 and the amended template line no longer allow.
