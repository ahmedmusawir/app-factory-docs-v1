# MAP ALLOCATION AND DRAFTING RULES — SYNC_2026-12-24_cyber-pharma-field-learnings

> **Status:** Planning record for the UPDATE MAP (run-state write, D2). Authored by Claudy. It fixes ONE primary home per intake entry and the rules every proposed wording follows. The UPDATE MAP §C rows are the authority once the map is approved; this file explains how they were derived.
> **BASE_SHA:** `bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a` · **Rulings:** `GATE1_APPROVAL_AND_RULINGS_2026-12-24.md` · **Entries (verbatim):** `INTAKE_ENTRIES.json` · **Ledger:** `PHASE1_LEDGER.md`

## 1. Allocation principle

1. **Say each rule once.** Each entry gets one PRIMARY home, where the rule is stated in full. Another document gets at most a one-sentence POINTER, and only where a reader of that document would otherwise act against the rule. (This is the intake's own lesson: PDC-09, "a rule is stated in one place and referred to elsewhere".)
2. **The journal's "Touches" list is a suggestion, not a placement.** Every named home is checked against the live document's real subject and structure (D13). A named home that is the wrong document, or does not exist, is recorded with the nearest real anchor.
3. **Overlap clusters land as one merged statement** (ledger Part 3). Supersession follows ruling K-08: a later entry replaces an earlier one only where evidence shows supersession; recency alone never overrides an explicit Director ruling.
4. **Minimal diff (D14).** Additions are placed inside the existing section that already owns the subject. No renumbering of existing sections. No reflow of surrounding text. A live sentence is replaced only where the approved intake cannot coexist with it; every such replacement is listed in map §K.
5. **Templates change only where an entry needs a field or a checklist line that prose cannot carry.** No new template files in this run (GAP-2026-12-24-03): content aimed at a template the Hub lacks is carried by playbook prose or by an existing template.

## 2. Placement corrections (journal-named home → real home)

| Journal-named home | Finding at BASE | Real home used |
|---|---|---|
| `HANDOFF_PACKAGE_PLAYBOOK.md` for the commit kit, prompt labelling, QA Lead decision files, closed-package rules (D-07, D-15, QDB-14, QDC-04, PDC-12, PDC-17) | That playbook's subject is the four-file design-to-engineering package of the conversion pipeline (§1 "What This Playbook Is", §5 "The Four Canonical Files"). It does not govern QA packages, commit handoffs or prototype packages. | `QAM_PLAYBOOK.md` §6 and §13 (instructions and review packages); `ENGINEER_PLAYBOOK.md` (commit kit); the new `PROTOTYPING_PLAYBOOK.md` (prototype packages). `HANDOFF_PACKAGE_PLAYBOOK.md` receives only PDC-08's general rule, which does apply to it: a package cites only what it contains. |
| "CYBERIZE PROMPT ENGINEERING MANUAL" / "the prompt engineering manual" (D-15, QDC-01, PDC-08) | Not a Hub document (GAP-2026-12-24-02). | `QAM_PLAYBOOK.md` §6. Manual parked as XB-2026-12-24-02. |
| "QA Lead standing requirements" (QDB-01, QDC-01, QDC-08) | No standalone document. The live phrase refers to `_templates/QAM/QAM_RISK_REQUIREMENTS.md` (QAM-SR). | `QAM_PLAYBOOK.md` §3 and §9 (rules about how the QA Lead works); not the template. |
| `SOFTWARE_FACTORY_PLAYBOOK.md` "lab conventions" (D-20) | No such section. | `SOFTWARE_FACTORY_PLAYBOOK.md` §2.5 (Module Identity & QA Handoff), as a new item. |
| `APBM_PLAYBOOK_v1_0.md`, "the ABM playbook", "ABM and APBM pack authoring" | 10x Lab, standalone (ruling K-11; live boundary `QAM_PLAYBOOK.md:241`). | Parked: XB-2026-12-24-01. |
| Templates that do not exist: test-identities, human-check, stop-record, bounded-repair instruction, acceptance-spec, pack manifest, manifest amendment, engineering commit-handoff | GAP-2026-12-24-03. | Carried by playbook prose; see rule 5 above. |
| `DEPLOYMENT_PLAYBOOK.md` "(local runtime)" for D-04 | That playbook governs deployment, promotion and Git/cloud authority; it has no local-runtime section. | `QAM_PLAYBOOK.md` §10 only. |
| `API_AND_SERVICES_MANUAL.md` as a group home for T-01…T-14 | The facts are provider-specific. | Stated once in the provider's own manual. `API_AND_SERVICES_MANUAL.md`: no change proposed. |

## 3. Primary homes

`P` = stated in full here. `p` = one-sentence pointer. Section numbers are live at BASE.

| Home | Entries (local IDs) |
|---|---|
| **`03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md`** | |
| §3 Authority and the five seats | P: D-01; QDB-04 + QDC-19 (direct routing option, ruling K-04) |
| §6 Reliable entry | P: QDC-04 + PDC-10 + D-15 (instructions as files; labelled; ruling K-05); QDC-01 + QDC-08 (state where each fact was read; re-read before reuse) |
| §7 Architect authoring and Engineer completion | p: D-05, QDC-05 (to ENGINEER_PLAYBOOK); P: QDB-13 (frozen files and logs fingerprinted separately — Hub part) |
| §8 Shot 1 — Q1 | P: D-12; QDB-05 (effects envelope sizing); QDB-06 (runtime ownership, ruling K-03); QDB-07 (real cast); QDC-03 (real sign-in check); QDC-12 (route to main); QDC-16 (group checks by dependency); QDC-17 + QDB-12 (where provider journeys run; delivery lane); QDB-10 (real-time case); QDB-11 + PDC-04 (independent expected values) |
| §9 Approval between the shots | P: D-14 (issuer-unique series names); QDB-05 items 2–4 (budget amendments); QDC-14 (certify by content) |
| §10 Shot 2 — Q2 | P: D-03 (preflight first); D-04 + QDC-06 (production builds; labelled degraded pass); D-08 + D-19 (one-time effects; effect accounting); D-11 + QDB-08 + QDB-09 + QDC-18 (Director session) and, if approved as a supplemental item, DC-001 |
| §11 Stops, findings and repairs | P: D-02 + QDB-01 + QDC-02 + QDB-02 (one-shot Q2; when Q2 is complete; a stop gets an answer, not an adjudication); QDB-03 (standing authority during a retest); QDC-07 (declined check); QDB-18 (migration at retest entry); p: QDB-15/-16/-17 (to RRM §9) |
| §12 Browser work and credentials | P: D-16 (private materials outside repositories — REPLACES live sentences, map §K); QDB-21; QDC-21 |
| §13 Automatic review packages | P: QDB-14 + D-18 (QA Lead decision files enter the repository when issued) |
| §14 Cleanup, certification and closeout | P: D-09; D-16 (cleanup sequence); D-17; QDB-19; QDB-20; QDC-13; PDC-18 |
| §17 Metrics and evidence limits | P: QDB-22 |
| **`03_BUILD_METHODOLOGY/RRM_PLAYBOOK.md`** | §7 P: D-06 (single writer; read-only Executor; byte-copy proof); p: QDC-12 · §9 P: QDB-15, QDB-16, QDB-17; p: QDB-18, K-04 option · §10 p: D-16, D-17 · new subsection P: QDC-15 (hold and bounded work order for customer feedback) |
| **`03_BUILD_METHODOLOGY/QA_PLAYBOOK.md`** | §4 Authority P: D-13 · §8 Evidence Discipline P: D-10 · §11 Verdict Model P: PDC-23; p: PDC-16 (prototype dispositions are a separate set) · §13 Gate D p: QDC-10 · §29 Security, Privacy P: QDC-20 (QA part); p: PDC-11 |
| **`03_BUILD_METHODOLOGY/DEPLOYMENT_PLAYBOOK.md`** | P: QDC-09, QDC-10, QDC-11; p: QDC-13, QDC-20, QDC-21 |
| **`03_BUILD_METHODOLOGY/TESTING_PLAYBOOK.md`** | p: D-10 (stand-in fidelity, at the Stripe mock section), QDC-05 (build proof), PDC-04 |
| **`02_PIPELINE_AGENTS/ENGINEER_PLAYBOOK.md`** | P: D-05, D-07, QDC-05; p: QDB-16, QDC-09, PDC-03, PDC-06 |
| **`02_PIPELINE_AGENTS/ARCHITECT_PLAYBOOK.md`** | p: D-13; p: PDC-01/-05/-21 (when to prototype → PROTOTYPING_PLAYBOOK) |
| **`02_PIPELINE_AGENTS/HANDOFF_PACKAGE_PLAYBOOK.md`** | P: PDC-08 (a package cites only what it contains) |
| **`01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md`** | P: D-20; p: PDC-01 (prototypes precede the phase that consumes them), PDC-23 |
| **`04_REFERENCE_MANUALS/STRIPE_SUBSCRIPTIONS_PLAYBOOK.md`** | P: T-01…T-07 (dated field notes, ruling K-06); testing notes from QDB-10, QDB-12, QDC-17 |
| **`04_REFERENCE_MANUALS/AUTH_MANUAL.md`** | P: T-09, T-10, T-11; QDC-20 (product part: secrets in addresses) |
| **`04_REFERENCE_MANUALS/DATABASE_MANUAL.md`** | P: T-08 |
| **Home to verify for T-12, T-13, T-14** | T-12 → `STATE_MANAGEMENT_MANUAL.md` (client state cleared before navigation); T-13, T-14 → `05_DESIGN_SYSTEM/UI_UX_BUILDING_MANUAL.md` (menu "current" state; password field toggle). To be confirmed against live structure. |
| **NEW `03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md`** | P: PDC-01…PDC-07, PDC-09, PDC-11…PDC-17, PDC-19…PDC-22 and both candidates (rulings K-01, K-02) |
| **QAM templates** (`03_BUILD_METHODOLOGY/_templates/QAM/`) | QAM_PREFLIGHT (D-03, QDC-03, QDB-06) · QAM_RISK_REQUIREMENTS (D-08, D-19) · QAM_TEST_PLAN (QDB-05, QDB-10, QDC-16) · QAM_APPROVAL (D-14, QDB-05) · FINDINGS (D-14, QDB-22) · AC_EVIDENCE_MATRIX (QDB-11) · QAM_CERTIFICATION (QDB-19) · QAM_CLEANUP_REPORT (QDB-20) · QAM_MANIFEST (QDC-05) · HANDOFFS/ENGINEERING_HANDOFF (D-05, QDB-12) |
| **No Hub change** | PDC-24, PDC-25, PDC-26 (project; XB-2026-12-24-03) |

## 4. Drafting rules for every proposed wording

1. **Verbatim first.** Where an entry's rule text can stand as written, use it exactly and mark the span `INTAKE-VERBATIM (<local ID>)`. Source text is the `rule` field in `INTAKE_ENTRIES.json`.
2. **Anything else is marked.** Any heading, lead-in, merge of two entries, shortening, reordering or rewording is marked `ENGINEER-PROPOSED`, with the contributing local IDs and one line saying why.
3. **Translations under ruling K-07 are flagged one by one:** persona names → seats (never "Friday", "Tony", "Cody", "Claudy", "JARVIS", "Coach", "Frank", "Heather"); Cyber Pharma product, pharmacy, price, vendor and store detail removed or reduced to a labelled example; commit SHAs, inbox names, ports and campaign-specific counts removed; "pharmacy-domain" → "business-domain"; the 007B list of thirteen budget limits is an example of such a list, never the list.
4. **Seat words:** use the word the target document already uses for that seat in the section being edited (`QAM_PLAYBOOK`, `RRM_PLAYBOOK`, `DEPLOYMENT_PLAYBOOK` say "Director"; parts of `QA_PLAYBOOK` say "Operator"). Do not rename a seat anywhere. Flag the choice.
5. **Hub law (D15):** canonical document names without version suffixes; never a versioned filename or "<DOC> v1.2" in running text (the VERSIONED-REFS lint fails it); cross-references by section number checked against the live document at BASE; no reference to a document the Hub does not hold; no reference from a tier document to a `10x Lab/` file.
6. **Module-neutral words.** Lessons learned on ABM / APBM runs are written for any module. Do not use "E1", "E2", "pack freeze", "APBM" as if they were Factory-wide stages. "Q1", "Q2", "Q4", "Q5" are live QAM terms and may be used.
7. **Provenance in the text is at most one short clause** naming the module and month (for example "field evidence: APBM-007B, November 2026"), never business detail. The fuller trail (intake IDs) goes in the Version History row.
8. **Technical facts (ruling K-06)** land as a dated field note: what was observed, "observed <month year> on <module>", and "verify against current provider documentation before relying on it".
9. **Placement is proven, not described.** Each row gives the file, the line number at BASE, the heading it sits under, the exact anchor text (a quoted sentence or its last words), and the operation: INSERT-AFTER, INSERT-BEFORE, APPEND-TO-LIST, APPEND-TABLE-ROW or REPLACE (with the full old text quoted).
10. **Header and history.** One version bump per document for the whole run. Follow the document's own bump pattern and its own Version History order. The Date is the date execution runs. The Version History row cites the intake IDs (`IN-2026-12-24-NNN`).
11. **Audio-friendly prose.** Short sentences. A table or list never carries a rule alone; a sentence states it first.
12. **No invention.** If an entry cannot be placed without adding a requirement its text does not contain, say so and propose NO-CHANGE or a question instead.
