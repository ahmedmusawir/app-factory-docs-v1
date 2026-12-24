# REFERENCE INDEX — external project execution packages (Part A: as-issued packs · Part B: executed records)

> **Run:** `SYNC_2026-12-24_cyber-pharma-field-learnings` · **Kept by:** Claudy (Sync Engineer) · **Review date:** 2026-12-24 (Asia/Dhaka)
> **Status:** Part A presented at Gate 1 (approved 2026-12-24). Part B (supplemental executed records) added after Gate 1. Becomes durable with the run. Run-state / planning write (D2).
> **Purpose:** traceability for eight packages that were read as supporting evidence and are deliberately NOT stored in Git.

## 1. Standing of this material

- **Source location (not in the repository):** `C:\_MY_PROJECTS\FACTORY_SYNC_REFERENCE`
- **Authority:** READ-ONLY supporting evidence. Not approved intake. Nothing in these packages lands in doctrine unless an approved intake item says the same thing.
- **Never committed:** the ZIPs, their extracted contents, and the helper notes taken from them.
- **Originals:** not modified, moved, renamed or deleted. SHA-256 of all eight re-computed after extraction — unchanged.
- **Embedded instructions and scripts:** the packages contain files written as instructions to AI agents (`CLAUDE.md`, `AGENTS.md`, launch prompts, command sheets) and four scripts. None was followed. None was run. Scripts were read as text only.

## 2. How the packages were inspected

| Step | Tool | Result |
|---|---|---|
| Inventory | directory listing | exactly 8 `.zip` files, nothing else |
| Checksum | `sha256sum` | recorded below |
| Integrity | `unzip -t` (decompresses every member and checks its CRC) | 8 of 8: "No errors detected" |
| Nested archives | `unzip -t` on the 4 ZIPs inside `APBM007B_BUILD_PACK_v1_0.zip` | 4 of 4: "No errors detected" |
| Listing | `unzip -l` | file counts and uncompressed sizes below |
| Extraction | `unzip` into one new empty folder per package, in session temporary storage outside the repository | 513 files + 259 nested |
| Content review | four read-only helper agents (one per package group), plus the Engineer's own listing, hashing and spot checks | see per-package rows |
| Internal indexes | each pack's own `FILE_INDEX.json` checked against disk by size and SHA-256 | all entries match (APBM-003 50/50, 007A 74/74, 007B 122/122, ABM007 106/106) |
| Governing copies | each bundled Factory playbook compared to the Hub's live file at `bdeaecf` by Git blob hash after line-ending normalization | 18 of 18 identical to live |

**Reading depth.** Pack-authored documents were read completely. By instruction to the helpers, three kinds of content were recorded by presence and header only: verbatim Factory playbook copies (already proven identical to the Hub), very large Cyber Pharma planning and recon documents (business content), and the 188 application source files inside one nested evidence ZIP (project code).

## 3. The eight packages

File modification times are as shown by the file system on the review machine (UTC+06:00). "Files" excludes directory entries.

### 3.1 `RRM-001-CYBER-PHARMA.zip`

| Field | Value |
|---|---|
| Original filename | `RRM-001-CYBER-PHARMA.zip` |
| File modification date | 2026-12-24 11:30:53 (archive re-created on the review day; members are dated 2026-09-20) |
| Review date | 2026-12-24 |
| File size | 22,370 bytes (37,487 uncompressed; 12 files) |
| SHA-256 | `35a6a128fcbe03303feee6512d3ac210782132ebac21157171cdee6165b6f02c` |
| Originating project | Cyber Pharma |
| Module type | RRM — Review Rework Module (the expansion comes from the Hub playbook; the pack never expands it) |
| Brief description | "Removal": a bounded repair that removes two leftover starter-kit features and proves existing sign-in paths unchanged. Brief, acceptance spec, authority pointer, Director action sheet, Engineer prompts, QA handoff, execution log template. |
| Relevance to the doctrine update | Baseline for how the repair-module pack evolved. The only RRM pack that names personas and hard-codes a baseline commit; later packs replace both. Background for intake cluster C-05 (repair protocol). |
| Inspection status | COMPLETE READ (all 12 files). Integrity PASS. |
| Limitations | As-issued, pre-execution: the execution log holds placeholders ("Candidate SHA: <...>"); `QA/GOVERNING/` is empty; `evidence/` holds only a README. Authority documents it points to (campaign map, disposition ledger, code reviews) are not in the package. No execution result for this module is in any package. |

### 3.2 `RRM-002-CYBER-PHARMA_pack_v1.0.zip`

| Field | Value |
|---|---|
| Original filename | `RRM-002-CYBER-PHARMA_pack_v1.0.zip` |
| File modification date | 2026-12-24 11:51:22 (archive re-created on the review day; members are dated 2026-09-23) |
| Review date | 2026-12-24 |
| File size | 26,409 bytes (44,903 uncompressed; 13 files) |
| SHA-256 | `6db925db500abd3cff4068bc916641ddaeb90533bf75fbe6f444bd5ce204bccf` |
| Originating project | Cyber Pharma |
| Module type | RRM — Review Rework Module |
| Brief description | "Ledger Truth": a small user-interface disclosure plus a report-then-rule audit of fixtures and wording. |
| Relevance to the doctrine update | Shows the step from personas to seats, "baseline by rule" instead of a literal commit, a rulings-to-disk step, and the first "no blanket add" staging rule — early forms of intake entries D-07 (commit kit) and D-14 (naming). |
| Inspection status | COMPLETE READ (all 13 files). Integrity PASS. **Special attention applied — see §4.** |
| Limitations | As-issued, pre-execution (placeholders such as "Baseline SHA recorded: <...>"). Same absent authority documents as RRM-001. The only pack whose root folder is named with the `_pack_v1.0` suffix. |

### 3.3 `RRM-003-CYBER-PHARMA_pack_v1.0.zip`

| Field | Value |
|---|---|
| Original filename | `RRM-003-CYBER-PHARMA_pack_v1.0.zip` |
| File modification date | 2026-09-28 15:17:10 |
| Review date | 2026-12-24 |
| File size | 31,485 bytes (57,127 uncompressed; 15 files) |
| SHA-256 | `7f113fb5d37ec9bf1fa8bbf8f1bfa88d18377513d73673fe01181d3837b39d84` |
| Originating project | Cyber Pharma |
| Module type | RRM — Review Rework Module |
| Brief description | "Access, Cache, Hygiene, Docs": four small repairs run as a controlled one-shot engineering pilot. Adds `ENVIRONMENT_PREFLIGHT.md` (a 17-row preflight run twice) and `DIRECTOR_CHECKPOINTS.md`. |
| Relevance to the doctrine update | Field origin of "preflight first" and of declared checkpoints with numbered stop conditions and a metrics block — the engineering-side counterpart of intake entries D-03 and D-02. |
| Inspection status | COMPLETE READ (all 15 files). Integrity PASS. |
| Limitations | As-issued, pre-execution (every checkpoint "pending", metrics table empty). Its outcome is known only second-hand, from a closeout summary quoted in RRM-004's first prompt. |

### 3.4 `RRM-004-CYBER-PHARMA_pack_v1.0.zip`

| Field | Value |
|---|---|
| Original filename | `RRM-004-CYBER-PHARMA_pack_v1.0.zip` |
| File modification date | 2026-09-30 11:07:07 |
| Review date | 2026-12-24 |
| File size | 60,680 bytes (119,493 uncompressed; 23 files) |
| SHA-256 | `c2a21b82ca4f6c1ec0e7d75dd5860ff2cf15c3a3615099c62272558db524ed2a` |
| Originating project | Cyber Pharma |
| Module type | RRM — Review Rework Module; also the first QAM pilot |
| Brief description | "Dependencies": a security dependency upgrade plus the first run of a packaged QA module (a ten-file `QA/` folder: charter, QA preflight, QA stops, manifest, test plan placeholder, evidence matrix). |
| Relevance to the doctrine update | The pilot the live `QAM_PLAYBOOK.md` cites (§11, §17). The live playbook says RRM-004 "demonstrated no product repair round"; the December intake supplies the repair-round experience that pilot lacked. |
| Inspection status | COMPLETE READ (all 23 files). Integrity PASS. |
| Limitations | As-issued, pre-execution (test plan is "Placeholder left by the Architect"; 41-row evidence matrix blank). Its QA law files are unratified v0.1 drafts whose folder and file names the Hub has since changed. Its outcome is recorded only in two sentences of the live QAM playbook. |

### 3.5 `APBM-003-CYBER-PHARMA_PACK_v1_0.zip`

| Field | Value |
|---|---|
| Original filename | `APBM-003-CYBER-PHARMA_PACK_v1_0.zip` |
| File modification date | 2026-11-05 18:18:03 |
| Review date | 2026-12-24 |
| File size | 114,501 bytes (217,477 uncompressed; 51 files) |
| SHA-256 | `faff1fadae464b185df771d0a94395313e4e407057edf7ffa38d9b5d502eaf1f` |
| Originating project | Cyber Pharma (Phase 3 of its phase plan) |
| Module type | APBM — Application Phase Build Module (10X track; expansion from `10x Lab/APBM_PLAYBOOK_v1_0.md`) |
| Brief description | A whole-phase build pack: brief, entry file, recon mission (E1), execution instructions (E2), four contracts, rulings, state, a missing-inputs register, provenance, and a full embedded QAM folder. |
| Relevance to the doctrine update | The predecessor of the first APBM run in the intake. Its own doctrine journal (entries D-01…D-11) is NOT in the intake, yet four intake entries "strengthen" or "confirm" it (ledger GAP-2026-12-24-04). |
| Inspection status | COMPLETE READ. Integrity PASS. Internal index 50/50 by size and SHA-256. |
| Limitations | As-issued, pre-execution (state "READY FOR E1"; all 44 evidence rows "NOT RUN"; no certificate). Governing playbooks are pointed to, not bundled. Two section citations inside it point at the ABM playbook while naming the APBM playbook. Who held the QA seats when it actually ran cannot be reconstructed from the pack. |

### 3.6 `APBM-007A-CYBER-PHARMA_PACK_v0_2_R1.zip`

| Field | Value |
|---|---|
| Original filename | `APBM-007A-CYBER-PHARMA_PACK_v0_2_R1.zip` |
| File modification date | 2026-11-11 15:46:56 |
| Review date | 2026-12-24 |
| File size | 304,378 bytes (719,777 uncompressed; 75 files) |
| SHA-256 | `d9c73a97e8a558812ec819a47052828ea5c811e3b2bdf6de829a60fa3519ed10` |
| Originating project | Cyber Pharma (Phase 7, first of two modules) |
| Module type | APBM — Application Phase Build Module |
| Brief description | Plan-approved pack for a cross-application payment and sign-in integration. "v0.2" = the first draft with eleven review amendments applied; "R1" = a documentation-only revision recording four Director decisions; v1.0 was reserved for the freeze after recon. Adds a preflight ledger, Director prep sheet, recon release request, amendment ledger, separate staging release and up-front closeout instructions. |
| Relevance to the doctrine update | Direct background for intake unit U1 (the 007A doctrine journal, 34 entries) and its campaign journal. Its `GOVERNING/` folder holds the only available copies of the APBM-003 closeout campaign journal and doctrine journal. |
| Inspection status | PACK-AUTHORED FILES COMPLETE READ; bundled playbooks and five large project planning documents by header and headings only. Integrity PASS. Internal index 74/74. Seven bundled playbooks identical to live Hub. |
| Limitations | NOT the frozen v1.0 pack the campaign executed against — it is the earlier plan-approved revision (status "E1: NOT RELEASED; NOT RUN"). Its QAM folder is a terse draft. Contains no RRM playbook snapshot (the intake journal notes this version gap itself). |

### 3.7 `APBM007B_BUILD_PACK_v1_0.zip`

| Field | Value |
|---|---|
| Original filename | `APBM007B_BUILD_PACK_v1_0.zip` |
| File modification date | 2026-11-16 21:52:48 |
| Review date | 2026-12-24 |
| File size | 1,262,466 bytes (1,759,657 uncompressed; 123 files, plus 259 files in four nested ZIPs) |
| SHA-256 | `08d5448b60d2410d08f25c5addfc73c842971db4a0bac9242c4a7d8d6ac31f01` |
| Originating project | Cyber Pharma (Phase 7, second of two modules) |
| Module type | APBM — Application Phase Build Module |
| Brief description | Build contract v1.0 for the second half of a subscription and account-lifecycle phase (31 acceptance criteria). Bundles real recon evidence receipts, the pre-build review record (seven review documents, 29 numbered amendments, written in one day), the predecessor's closing records, a QAM instantiated from the Hub template set with a reconciliation map, baseline binding, allowed paths and a decision register. |
| Relevance to the doctrine update | Direct background for intake unit U2 (the 007B QA doctrine journal, 22 entries). Contains the "QA Lead process reset" record that intake entries D-01 and D-02 cite. Shows the pre-build pack review loop that the intake journal credits with catching five contract defects. |
| Inspection status | PACK-AUTHORED FILES COMPLETE READ; nested evidence ZIPs listed, indexed and sampled; bundled playbooks by header only. Integrity PASS (outer and all four nested). Internal indexes: root 122/122, contract manifest 12/12, governing index 53/53, template hashes 25/25. Six bundled playbooks and the 25-file QAM template snapshot identical to live Hub. |
| Limitations | Pre-execution for the build and for QA (state "E2 release / product build / independent QA: NOT RECORDED / NOT RUN / NOT RUN"; all 31 evidence rows "NOT RUN"). **It is an amended successor, not the archive its reviewer verified:** the review inside it binds to a ZIP of 118 files with SHA-256 `a454…99e0`; this file has 123 files and a different hash, and its own root note says the reviewer's diff confirmation was still pending. Director rulings appear only as transcriptions of chat. One nested ZIP holds 188 copies of application source (project code, not reviewed line by line). Nested ZIP hashes: capability check `919d2156…`, check-2 ledger receipt `ce4297a7…`, recon review `785f23d4…`, source receipt `32973b25…`. |

### 3.8 `ABM007_FINAL.zip`

| Field | Value |
|---|---|
| Original filename | `ABM007_FINAL.zip` |
| File modification date | 2026-11-24 11:06:06 |
| Review date | 2026-12-24 |
| File size | 12,210,831 bytes (13,255,445 uncompressed; 107 files — most bytes are 13 page renders and fonts) |
| SHA-256 | `d1c81e955761e9105e8ccc4c319e6322da950770f5e0c20a9b1da9c3fe727750` |
| Originating project | Cyber Pharma (the finishing module of Phase 7, across two applications) |
| Module type | ABM — Application Build Module (one bounded outcome; 10X track). "FINAL" is part of the module's name, not a status. |
| Brief description | Authoring-review candidate for a brand and interface finishing module: eight contracts (brand, help content, email, logo, no-break and protected paths, backlog dispositions), a design-reference set (token file, style tile, six sample pages, thirteen renders, render checks, colour verification with controls that must fail), a branding conflict register with Architect positions and a Director ruling, and a QAM folder. |
| Relevance to the doctrine update | Direct background for intake unit U3 (the ABM007_FINAL QA doctrine journal, 21 entries). Its `SOURCES/` folder holds an Architect-side 007B campaign doctrine journal (version 0.3, entries CJ-001…CJ-031) that is not in the intake. |
| Inspection status | TEXT COMPLETE READ; four large source documents sampled; three renders opened and confirmed to be real page renders; scripts read as text, not run. Integrity PASS. Internal index 106/106. Five bundled playbooks identical to live Hub. |
| Limitations | Pre-execution ("Not frozen, not released, not installed"; execution plan "NOT YET AUTHORED"; all 36 evidence rows "NOT RUN"). The pack's own index names it `ABM007_FINAL_AUTHORING_REVIEW_02.zip`; the supplied filename differs and the author's receipt is absent, so identity with the author's original archive is unconfirmed. Dated 23 November — one day before the "DC-001" ruling the intake cites, which it therefore does not contain. A 27-page tester guide PDF is structurally valid but was not read. Tester email addresses are present in `SOURCES/`; none was copied. |

## 4. RRM-002 — the "unusually small" archive

**Finding: complete and internally consistent for what it claims to be (a version 1.0 as-issued pack).**

| Check | Result |
|---|---|
| Archive integrity | 13 files + 4 folder entries; CRC clean; extracted bytes 44,903, equal to the listing |
| Size in context | RRM archives are 22, 26, 31 and 61 KB. RRM-002 is larger than RRM-001. It looks small only beside the APBM and ABM archives, which bundle playbook copies, evidence ZIPs and images. |
| Nothing it names is missing | Every file in its README and read order is present; IDs, criterion ranges, branch names and evidence filenames agree across files |
| Files it lacks | `ENVIRONMENT_PREFLIGHT.md`, `DIRECTOR_CHECKPOINTS.md` (introduced in RRM-003) and the QAM files (RRM-004). RRM-002 never references them. |
| Empty-looking parts | `evidence/` holds only a README and `EXECUTION_LOG.md` is a template — the same in all four RRM packs, because all four are pre-execution |
| Oddity | Root folder named `RRM-002-CYBER-PHARMA_pack_v1.0`; the other three use `RRM-00N-CYBER-PHARMA`. No internal reference is broken by it. |
| Cannot be told from the archive | Whether a later revision exists; what the executed records held |

## 5. What this evidence can and cannot support

**Can support:** how the Factory method was packaged and how the packaging changed from September to November 2026 (personas → seats; preflight; declared checkpoints; an embedded QAM; missing-inputs and amendment ledgers; a governing-snapshot folder; pre-build pack review; design references as a visual gate); that the campaigns were governed by the Hub's current doctrine text.

**Cannot support:** what happened when the modules ran. Every package is the pack as issued. Findings, stops, repair rounds, verdicts and timings in the intake journals are the journal authors' account and are not independently corroborated here.

**Predecessor material found only here, not in the intake** (see ledger GAP-2026-12-24-01 and -04):

| Document | Inside | Status |
|---|---|---|
| APBM-003 doctrine journal (D-01…D-11) and closeout campaign journal, 9 Nov 2026 | APBM-007A `GOVERNING/` | Not approved intake. Four intake entries refer to it. |
| Architect-side 007B campaign doctrine journal v0.3 (CJ-001…CJ-031) | ABM007_FINAL `SOURCES/` | Not approved intake. Its own text says its corrections are not yet validated. |
| QA recipe rework record | ABM007_FINAL `SOURCES/` | Not approved intake. Targets a future QA testing playbook that is not a Hub document. |
| "DC-001" / "DC-002" | nowhere in the eight packages (searched) | GAP |

**Candidate lessons visible in the packages that no intake journal proposes** — listed so they are not lost; NOT promoted by this run:

- An engineering-side preflight file and a Director checkpoint sheet as pack artifacts (RRM-003, RRM-004).
- Selective staging with a "nothing else moved" check (RRM packs) — partly carried by intake entry D-07.
- A pre-build review of the frozen pack bound to an archive hash, with confirm-by-diff; no limit on review rounds (APBM-007B).
- Regenerating state lines and indexes when an amended successor pack is issued (APBM-007B).
- A missing-inputs register and a build-readiness ledger (APBM-003, APBM-007A).
- Exact colour verification with controls that must fail; a visual approval bound to the exact artifact; a brand conflict register; a no-break and protected-paths contract (ABM007_FINAL). One of these conflicts with live Designer doctrine (references as targets versus "the literal build reference").

Several of these concern ABM / APBM pack method, which live doctrine places outside the Factory DocSet (`QAM_PLAYBOOK.md` §16, "Director boundary, 2026-10-14").

## 6. Temporary storage and disposal

| Item | Location | Disposal |
|---|---|---|
| Extracted packages | session temporary folder outside the repository (`…\Temp\claude\s\012227630440\scratchpad\ref\`) | Removed at closeout sweep, or earlier on the Operator's word |
| Helper notes (four Markdown files, about 210 KB) | same temporary folder, `notes\` | Removed at closeout sweep. Everything the run relies on from them is restated in this index. |
| Original ZIPs | `C:\_MY_PROJECTS\FACTORY_SYNC_REFERENCE` | Operator's. Untouched. |

---

# PART B — Supplemental reference: executed project records (added after Gate 1)

> **Added:** 2026-12-24, on the Operator's Gate 1 instruction ("Two additional reference packages are now available … Inspect both packages comprehensively").
> **Standing:** the same as Part A — READ-ONLY supporting evidence; not approved intake; never committed. Any policy proposal found here is presented for approval in the UPDATE MAP §Q and is not adopted by this index.

## B1. Inventory and integrity

Location: `C:\_MY_PROJECTS\FACTORY_SYNC_REFERENCE\EXECUTED_MODULES\`. Found: exactly two ZIP files.

| Field | `CYPH_OWEDBOOK_ACTIONS.zip` | `CYPH_PAYMENT_PORTAL_ACTIONS.zip` |
|---|---|---|
| File modification date | 2026-12-24 13:54:46 | 2026-12-24 13:58:37 |
| Review date | 2026-12-24 | 2026-12-24 |
| File size | 37,386,004 bytes | 234,191,176 bytes |
| Uncompressed | 84,153,529 bytes | 409,520,261 bytes |
| Files | 2,734 | 12,354 |
| SHA-256 | `33f3043b9dfb2fe63dfe68abd31fa30d760a203678c8710304c7d67757980a9e` | `cbe5cac334a5744997100e510c6156b4557b38192ac1e15c024450ce122147e9` |
| Integrity (`unzip -t`, full CRC) | No errors detected | No errors detected |
| Unsafe paths (absolute or parent references) | 0 | 0 |
| Originating project | Cyber Pharma — the OwedBook application repository, `agent_docs/ACTIONS/` | Cyber Pharma — the Payment Portal (Account & Billing) repository, `agent_docs/ACTIONS/` |
| What it is | Post-execution module records: 15 module folders | Post-execution module records: 4 module folders and one pointer file |
| Originals after extraction | hash unchanged | hash unchanged |

Extraction: one new empty folder per ZIP in session temporary storage outside the repository. No embedded script was run. No embedded instruction was followed. Nested ZIPs (18 and 42) were listed and hashed by the helpers, not extracted.

**How it was inspected.** Seven read-only helper agents, one per module group, each instructed to separate completed execution evidence from as-issued scaffolding and blank templates, to compare prescribed method with actual execution, and to check the submitted journals entry by entry. The Engineer made direct checks of the points the map relies on (the DC-001 text and its authority lines; the search for missing records). The records are large: Markdown and text records were read; machine evidence (about 9,800 JSON files, logs, images) was classified by lane and sampled. Each helper recorded exactly what it sampled.

## B2. Module folders

| Folder (repository) | Module type | Files | Completed evidence versus scaffolding | Outcome recorded | Relevance to this sync |
|---|---|---|---|---|---|
| `RRM-001…004` (OwedBook) | Review Rework Module | 548 | 501 completed records and evidence; 27 unchanged scaffolding; 1 blank template | Gate Q PASS ×4 (22 Sep – 2 Oct 2026); zero product repair rounds; all merged | Executed counterparts of Part A §3.1–§3.4. Corroborate every statement live doctrine makes about them. Hold the pilot doctrine journal that the live QAM playbook calls "not supplied". |
| `BIM-000…003`, `FIX-001` (OwedBook) | Backend Integration / Fix | 247 | 233 evidence; 14 scaffolding | Gate Q PASS ×5, zero rework | Ran under older doctrine (before the QAM playbook). Source of the older "One-Walk" and "PRE-Q" practices the intake cites but the Hub never held. |
| `PROTO06` (OwedBook) | Prototype (August 2026 isolation rig) | 5 | 3 evidence; 2 scaffolding; raw evidence absent | "R1–R5 green"; no independent check | NOT the December campaign's prototype 6. Shows a prototype number reused across two programmes. |
| `APBM-003` (OwedBook) | Application Phase Build Module | 1,023 | about 973 new execution files; 16 unchanged scaffolding; 4 blank | "CERTIFIED WITH LIMITATIONS", 9 Nov 2026; one repair round; never reaches CLOSED | Executed counterpart of Part A §3.5. Settles what its journal entry D-04 rested on. |
| `APBM-007A` (OwedBook; pointer in Portal) | Application Phase Build Module | 840 | 355 evidence; QAM 13 filled files; `GOVERNING/HISTORY/v0_2_R1/` identical to Part A §3.6 | "GATE Q: PASS WITH KNOWN RISK", 16 Nov 2026; repairs r02–r06 | Direct check of intake journal U1 (D-01…D-20, T-01…T-14). |
| `APBM-007B` (Portal; evidence in OwedBook) | Application Phase Build Module | about 1,290 | evidence dominates; 15 QAM files filled, 9 unchanged | "GATE Q: PASS WITH KNOWN RISK", 18 Nov 2026; then a post-certification manual walkthrough reopened it; ends "NOT certified… retest pending" | Direct check of intake journal U2 (QDB-01…22). |
| `ABM007_FINAL` (Portal; pointer in OwedBook) | Application Build Module | about 9,100 | evidence dominates (8,194 machine evidence files) | Gate Q "PASS WITH KNOWN RISK", 28 Nov 2026; its own Gate D never held | Direct check of intake journal U3 (QDC-01…21). **Holds the Architect's campaign journal with DC-001 and DC-002.** |
| `CUSTOMER_FEEDBACK_RWO_01` (both) | Bounded work order | 111 | executed | Gate Q PASS WITH KNOWN RISK (4 Dec); Gate D "PASS WITH FOLLOW-UP" (5 Dec, revision 2) | Check of QDC-09…QDC-16. |
| `cyph_subscription_portal_phase1_ffm_abm` (Portal) | Frontend-first module run in ABM style | 1,891 | 1,500+ evidence; scaffolding 359; none wholly blank | Gate Q PASS on a tested snapshot, 30 Oct 2026, after six repair rounds; not deployed | No journal was submitted for it. Earliest recorded use of direct QA Lead routing and of certify-by-content. |

## B3. Journal claim check — what the executed records say about the submitted entries

Counts are of whole entries, as returned by the helpers and spot-checked by the Engineer.

| Journal | Entries checked | Corroborated | Partly | Not evidenced | Wholly contradicted |
|---|---|---|---|---|---|
| APBM-007A, D-01…D-20 | 20 | 11 | 7 | 2 (D-13, D-15) | 0 |
| APBM-007B, QDB-01…QDB-22 | 22 | 16 | 6 | 0 | 0 |
| ABM007_FINAL, QDC-01…QDC-21 | 21 | 7 | 13 | 1 (QDC-08) | 0 |
| Prototypes, PDC-01…PDC-26 | not checkable | — | — | — | — |

The prototype campaign's own records (`LABS/PROTOTYPES/`) are not in either package, so the 26 prototype entries and the "(Ruled.)" marks in the new playbook rest on the QA Lead's journal alone (CLAIM).

**No entry is wholly contradicted.** Most "partly" results mean the rule is supported but a document the journal cites is not in the records. The points below changed proposed wording or need a ruling:

| Entry | What the records show | Effect on the map |
|---|---|---|
| QDB-13 item 3 (frozen-file headers belong to the pack owner, not the Engineer) | CONTRADICTED by a recorded Director ruling of 17 November ordering "Update stale status headers" | Item 3 NOT landed (Row QAM-03) |
| QDC-13 (deploy the certified commits; records afterwards), marked RULED | Its ruling is an amendment written by the proposing seat; it departs from RUL-03 and RUL-10 | Landed only as a second recorded way beside the live rule; decision K-15 (Row QAM-23) |
| QDB-04, QDC-19 (QA Lead instructs both seats after Q1) | The 17 November ruling file is not in the records. The recorded form (ABM007 ruling AM-20) is narrower: one module, after Q2 adjudication, Architect copied. The next 007B repair round was routed differently. | Row QAM-02 narrowed to the recorded form |
| QDB-06 (runtime ownership), marked CONFLICT | A Director-approved runtime ownership ruling IS recorded (17 November): QA owns the runtime | Supports ruling K-03 |
| D-04 evidence line (a defect "invisible in dev-mode testing") | The repair record says the code path is the same in both modes and no development-mode comparison was run | Rule kept (two restarts without rebuilds are recorded); the unsupported evidence line is not carried into doctrine |
| D-16 (credential file outside repositories) | The frozen pack and live doctrine both allowed an ignored in-repository file; the journal attributes the correction to the Executor's mistake | Decision K-13 (Row QAM-18 and template rows) |
| D-06 / APBM-003 D-04 (QA branch) | APBM-003 repaired on the QA branch but never merged it, on a relayed instruction with no ruling ID, while its own files said the opposite. In 007A the Architect "instructed repairs to return to engineering branches… Tony corrected it." | Live rule (RUL-02) stands on a recorded Director ruling; supersession of APBM-003 D-04 recorded (Row RRM-01) |
| QDC-12 statement "Nobody had read the rules" | A handoff of 28 November records the protected-branch route a week earlier | Rule kept; the statement is not carried |
| QDC-15 (work order reuses the module's QAM) | The work order used a thinner record set with no Executor Q1 | Rule landed as the journal proposes; discrepancy flagged (Row RRM-04) |
| QDC-20 (secret "appeared in the hosting platform's request log") | The record says truncated, retention unverified | Wording corrected (AUTH row) |
| T-02, T-06, T-07, T-10, T-11, T-13, T-14 | Mixed evidence strength (documentation-derived, single observation, preventive, engineering proof only) | Each field note now says so (STRIPE, AUTH, UI_UX rows) |

**What the journals leave out** (bearing on doctrine):

1. **APBM-007B did not end at Gate Q.** The day after the certificate, a Director-and-Architect manual walkthrough found fifteen findings, including a real payment defect that had escaped QA because "Every proof fixture set a customer default explicitly, which masked this." The Director recorded a "Mandatory process lesson": a Director-led end-to-end manual walkthrough before release approval. The submitted 007B journals do not mention it. This is the origin of DC-001.
2. **Six of eight QA Lead decision files were never imported** into the 007B module — direct support for intake entry QDB-14.
3. **Deployment identity for the one deployed release is recorded as "Unverified"** throughout (revision names, digests, times, rollback targets), against the existing rule in `QA_PLAYBOOK.md` §13 Step D1 — support for QDC-11.
4. **ABM007_FINAL's own Gate D was never held**, and neither ABM007_FINAL nor the work order reaches a CLOSED state.
5. **Verdict words outside the Factory vocabulary were issued** in three modules ("CERTIFIED WITH LIMITATIONS"; "PASS for the identified tested snapshot…"; "PASS WITH FOLLOW-UP" at Gate D). Live doctrine already fixes the vocabulary; no new rule is proposed.
6. **Cleanup acceptance and credential-file deletion are unrecorded or not done** in three modules; review ZIPs were committed to Git in two.

## B4. Previously missing records — found, and not found

| Record (Gate 1 gap) | Result | Where | Standing |
|---|---|---|---|
| **DC-001** — human walkthrough inside Q2 (GAP-01) | **FOUND** | Portal `ABM007_FINAL/EVIDENCE/QAM_AMENDMENT_01_INSTALL/sources/CYPH_ABM007_FINAL_CAMPAIGN_JOURNAL.md` — Architect's journal, version 0.5, opened 24 Nov 2026; SHA-256 `377186b4405f7b9036aac6183d6b5606adb6d10bdee4e14e1b502aa0535996e0`. Module ruling AM-17 in `ABM_RULINGS.md`. | Status in the journal: "Director-approved operating requirement"; "Approved requirement; proposed text prepared; central playbooks/templates not edited or synchronized." Scope: "all future newly authored QAMs". The rule paragraph is the Architect's proposed wording. |
| **DC-002** — regression strategy; REG-001 (GAP-01) | **FOUND** | same journal; QA Lead recommendation of 24 Nov 2026 (revision 3) in the same `sources/` folder | Adopted by the Director as that product's strategy; not implemented (REG-001 "Not started"); no maintained regression pack exists |
| APBM-003 doctrine journal, D-01…D-11 (GAP-04) | FOUND (identical to the Part A copy) | OwedBook `APBM-007A/GOVERNING/` | Not approved intake |
| Architect-side 007B journal v0.3, CJ-001…CJ-031 (GAP-04) | FOUND; no later version | Portal `ABM007_FINAL/SOURCES/` | Not approved intake; says its corrections are not validated |
| Architect doctrine candidates DC-01…DC-12 (new) | FOUND | OwedBook `APBM-007A/GOVERNING/CAMPAIGN_JOURNAL_E1_CHECKPOINT_HISTORICAL.md` (12 Nov) | Unsubmitted; different series from DC-001/002 |
| Earliest QA process journal, PJ-001…PJ-041 (new) | FOUND | OwedBook `BIM-000/QA/BIM-000_QA_PROCESS_JOURNAL.md` (August) | Unsubmitted |
| Pilot doctrine journal v0.3, `WEB_FACTORY_P1_DOCTRINE_JOURNAL.md` (new) | FOUND, four identical copies | OwedBook `RRM-00N/…/GOVERNING/` | Live `QAM_PLAYBOOK.md:51` says it "was not supplied for this sync" — true of the October sync |
| The 17 November ruling file "QA Lead routes repairs" | NOT FOUND (searched by name and content, including nested ZIP member lists) | — | Cited by the 007B certificate only |
| Candidate B's `templates/CONTRACT.md`, `templates/CLOSURE.md`, `templates/REGISTER.csv`, `WORKED_EXAMPLE.md` (GAP-05) | NOT FOUND | — | Stays a gap |
| Prototype campaign records (`LABS/PROTOTYPES/`) | NOT FOUND | — | Prototype entries rest on the journal |
| A prompt-engineering manual (GAP-02) | NOT FOUND | — | Stays parked |
| Closure records for ABM007_FINAL and the work order; the deployment bundle; the walk-stack build sheets | NOT FOUND | — | Cited by the journals; absent from the export |

## B5. Candidate lessons in the executed records that no intake journal proposes

The helpers listed about 190 such lessons across the seven groups, and about forty points they flagged as needing a Director decision. **None is adopted.** Two are brought forward in the UPDATE MAP §Q because approved intake entries depend on them (DC-001) or name them as owed (DC-002). The rest are recorded here by theme so that a future journal can propose them properly:

- A formal pre-certification state and a final-SHA integrity check; attestation instead of exposure for secrets; a QA intake checklist (older BIM records).
- Dry-run every criterion's instrument at plan time; criteria about past transient states cannot be graded later; cleanup patterns that collide with evidence file names (RRM records).
- A verdict word for "pass with an accepted limitation", and a matrix status to match (APBM-003).
- Amending a pack nobody can see by one governing file plus append-only blocks with hashes; a current-status pointer above append-only QA files; "only a certified `qa/` branch may merge to `main`"; recovery steps that never reset a branch (ABM007_FINAL).
- Content-manifest details: file modes, link handling, named exclusions, a negative control, re-pinning per repair round (ABM007_FINAL, Portal phase 1).
- Fixtures that set a default explicitly can mask a defect in the default path (APBM-007B).
- Measured design gates; independent oracles; real browser zoom versus emulation (Portal phase 1).

## B6. Limits of Part B

- Sampling: machine evidence was classified and sampled, not read. Several long plans, matrices and reports were read in part. Each helper's notes list what.
- The Engineer verified directly: both archive hashes and integrity; the DC-001 text, status lines and source hash; the AM-17 and AM-20 ruling rows; the absence of DC-001/DC-002 outside `ABM007_FINAL`; the absence of Candidate B's companion files. Everything else in B2–B5 is helper-reported.
- Personal data: real e-mail addresses, host names and disposable database identifiers are present in some records. None was copied into any note or into this index.

## B7. Temporary storage (supplemental)

| Item | Location | Disposal |
|---|---|---|
| Extracted supplemental packages (15,088 files, about 510 MB) | session temporary folder outside the repository, `…\scratchpad\exec\` | Removed at closeout sweep, or earlier on the Operator's word |
| Helper notes (seven Markdown files) | `…\scratchpad\notes\EXEC_*.md` | Removed at closeout sweep; everything the run relies on is restated here or in the map |
| Original ZIPs | `C:\_MY_PROJECTS\FACTORY_SYNC_REFERENCE\EXECUTED_MODULES\` | Operator's. Untouched. |

## B8. Status after the Director's Gate 2 policy rulings (2026-12-24)

No external package was opened again for this revision, and none was changed. This section records how the evidence in Parts A and B was used by the rulings.

| Evidence | Recorded above as | Status now |
|---|---|---|
| DC-001 — a human walkthrough in every QAM (Architect's wording, final module's campaign journal; file hash in B4) | Candidate lesson, proposed in Scope Amendment 01 | ADMITTED by Director ruling SA-1 as IN-2026-12-24-110. Lands as Row QAM-S1 and template Rows TPL-11a, TPL-11b. |
| DC-002 — regression in every QAM (same source) | Candidate lesson, recommended for deferral | ADMITTED by Director override SA-2 as IN-2026-12-24-111. Lands as the regression rows and three new templates. Reconciled line by line in `UPDATE_MAP_WORDING/C_REGRESSION.md` §0. |
| QDC-13 — its "ruled" status rests on an amendment written by the proposing seat | Decision K-15 | RULED: both procedures permitted; eight mandatory conditions on the alternative. Reconciliation with RUL-03 and RUL-10 in map §K.2. |
| D-16 — credential file outside repositories | Decision K-13 | REJECTED by the Director. The established convention stays. |
| D-17 — the first module merged three interface changes under Director acceptance, not QA-certified | Evidence for Row QAM-23 | The journal's two routes are replaced by the Director's narrow cosmetic exception (ruling 16). |
| QA Lead's regression strategy of 24 November (tiers, target register, timing goals) | Product strategy; its estimates are called "not measured results" by the source | NOT landed (ruling K-07 stands). |

**Delivered review package.** `FACTORY_DOC_SYNC_GATE2_JARVIS_REVIEW_20261224.zip`, written to the Director's Downloads folder on 2026-12-24. It contains run-folder documents only. It contains no external reference package, no extracted reference file, no intake snapshot and no credential. Its own inventory and SHA-256 checksums are inside it (`PACKAGE_INVENTORY.md`).
