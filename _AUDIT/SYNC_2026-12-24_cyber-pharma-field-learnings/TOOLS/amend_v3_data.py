"""AMENDED-v3 data: every file operation and every exact text change. Read by amend_v3.py.
Old text is matched against the pushed tip a42fe0614636fc36edca09069982bb07231cca38. No value here is applied to the repository by this file."""
TIP = "a42fe0614636fc36edca09069982bb07231cca38"
DATE = "2026-12-25"
BM, PA, CO = "03_BUILD_METHODOLOGY/", "02_PIPELINE_AGENTS/", "01_CONSTITUTION/"
TQ = BM + "_templates/QAM/"
RULE_E = "`ABM_PLAYBOOK.md` › Mandatory rule"
RULE_Q = "`QAM_PLAYBOOK.md` › Mandatory rule"

# ---------------------------------------------------------------- file operations
MOVES = [  # byte-identical moves
    ("10x Lab/ABM_PLAYBOOK_v1_0.md", "_ARCHIVE/ABM_PLAYBOOK_v1_0.md", "R1, R3", "Experimental original, preserved as received"),
    ("10x Lab/APBM_PLAYBOOK_v1_0.md", "_ARCHIVE/APBM_PLAYBOOK_v1_0.md", "R1, R3", "Experimental original, preserved as received"),
    (BM + "BIM_PLAYBOOK.md", "_ARCHIVE/BIM_PLAYBOOK_v1_1.md", "R2", "Final BIM playbook, retired from active doctrine"),
    (BM + "_workflows/BIM_WORKFLOW.md", "_ARCHIVE/BIM_WORKFLOW_v1_0.md", "R2", "Superseded workflow reference"),
    (BM + "_assets/workflows/BIM_WORKFLOW.svg", "_ARCHIVE/BIM_WORKFLOW_v1_0.svg", "R2", "Superseded diagram"),
]
ARCHIVE_COPIES = [  # outgoing versions of documents bumped for the first time in this run
    (BM + "FEAT_PLAYBOOK.md", "_ARCHIVE/FEAT_PLAYBOOK_v1_1.md"),
    (BM + "BUG_FIX_PLAYBOOK.md", "_ARCHIVE/BUG_FIX_PLAYBOOK_v1_1.md"),
    (BM + "FFM_PLAYBOOK.md", "_ARCHIVE/FFM_PLAYBOOK_v1_3.md"),
    (CO + "APP_FACTORY_BLUEPRINT.md", "_ARCHIVE/APP_FACTORY_BLUEPRINT_v2_2.md"),
    (PA + "RECON_QUESTIONNAIRE.md", "_ARCHIVE/RECON_QUESTIONNAIRE_v0_6.md"),
]
NEW_EMPTY = [("10x Lab/.gitkeep", "R3", "Keeps the empty experimental workspace in Git")]

# ---------------------------------------------------------------- shared text blocks
ONE_SHOT_ENGINEERING = """## Mandatory rule — one-shot engineering execution

> **Director ruling, 2026-12-25. Mandatory for every ABM and for every APBM phase (`APBM_PLAYBOOK.md`). The Architect states this rule in every module's entry files (§6, §17). This is the authoritative statement; other documents point here.**

**ONE-SHOT EXECUTION is a mandatory operating principle for ABM and APBM.** The lifecycle is:

~~~text
Fresh recon
→ Architect authors the complete module
→ Engineer Plan Mode and preflight
→ Prerequisites and ambiguities resolved
→ Required plan approval
→ ONE-SHOT ENGINEERING EXECUTION
→ Complete self-verification
→ Complete Engineering report and QAM handoff
~~~

For APBM, the execution unit is the approved phase. Separately authorized phases are never collapsed into one uncontrolled implementation.

**Before release.** Recon and Plan Mode identify and resolve every reasonably discoverable execution blocker before the one-shot implementation is released. This includes: repository and baseline identity; scope and acceptance criteria; architecture and data contracts; environment configuration; dependencies and tool availability; authentication and access; external service availability; test fixtures and test infrastructure; required permissions; build and runtime prerequisites; protected files and systems; and required Director decisions.

**After release.** The Engineer executes the entire approved implementation continuously. Internal stages, milestones and verification checkpoints are not permission-request checkpoints. The Engineer proceeds automatically between stages when their required conditions are satisfied. The Engineer does not stop merely to report that a stage passed, to ask permission to start the next approved stage, to present intermediate progress, to ask whether to run already-approved tests, to request approval for routine in-scope work, or to hand back an incomplete implementation report.

**What stays.** The authorized stop conditions of §9 are preserved: a genuine safety, authority, contract or technical blocker may require a stop. One-shot execution does not authorize unsafe work, scope expansion, weakened tests or fabricated results. Engineering completion includes the full factual QAM handoff (§10); no separate assignment is needed merely to prepare QA documentation.

**Independent QA** then runs in two shots, Q1 and Q2, each executed in one shot, on the one continuing QA branch: `QAM_PLAYBOOK.md` › Mandatory rule.
"""

ONE_SHOT_APBM = """## Mandatory rule — one-shot execution, one approved phase at a time

> **Director ruling, 2026-12-25. Mandatory for every APBM. The Architect states this rule in every phase module's entry files. The authoritative statement is `ABM_PLAYBOOK.md` › Mandatory rule; it applies here in full.**

**ONE-SHOT EXECUTION is a mandatory operating principle for APBM. The execution unit is the approved phase.** Separately authorized phases are never collapsed into one uncontrolled implementation. Recon (E1) and the Engineer's Plan Mode identify and resolve every reasonably discoverable execution blocker before the phase is released. Once the phase is released (E2), the Engineer executes the entire approved implementation continuously, through every internal stage, the complete self-verification and the factual QAM handoff, without stopping to report a passed stage or to ask permission for the next approved one. The authorized stop conditions of §9 are preserved. Independent QA then runs in two shots, Q1 and Q2, each executed in one shot, on the one continuing QA branch: `QAM_PLAYBOOK.md` › Mandatory rule.
"""

ONE_SHOT_QAM = """### Mandatory rule — two shots, each executed in one shot

> **Director ruling, 2026-12-25. Mandatory for every ABM and APBM execution unit, and the operating rule of every QAM. This is the authoritative statement; other documents and the templates point here. Sections 8 to 11 and 14 hold the detail.**

Every ABM and APBM execution unit contains a complete module-specific QAM package from authoring. QAM has two planned execution shots.

**Shot 1 — Q1: recon and test planning.** The QA Executor enters QAM and independently: reads the governing doctrine and the acceptance contract; verifies the candidate identity; reviews the Engineering handoff; performs the complete environment preflight; verifies build and runtime readiness; verifies authentication and the required QA identities; verifies authorized test credentials and roles; verifies browser and automation infrastructure; verifies required test data and fixtures; verifies permissions and permitted external effects; identifies contract contradictions; prepares the independent test plan; prepares the mandatory regression plan; identifies all necessary human checkpoints; and produces the complete Q1 report and review package. Q1 is where predictable operational problems are discovered and resolved. No known unresolved authentication, environment, tooling or access problem is carried into Q2. Q1 respects the recon write and permission boundaries of §8. The QA Lead reviews and approves the complete plan, and the required Director release is obtained under the existing authority rules (§9).

**Shot 2 — Q2: one-shot independent QA execution.** Once approved and released, the QA Executor performs the entire approved initial QA campaign continuously: independent build verification; acceptance criteria verification; automated tests; runtime verification; browser verification; positive and negative tests; security and authorization checks; the required regression coverage; the one grouped Director walkthrough (§10); evidence collection; the acceptance criteria evidence matrix; findings classification proposals; the complete execution report; and the indexed QA result package. Q2 is not a sequence of separate assignments. The QA Executor does not stop between test groups to ask for permission to continue. An ordinary failed acceptance criterion is a finding to record, not automatically a reason to end the remaining campaign: every remaining safe, independent check continues. Only the eight stop types of §11 interrupt execution, and no other stop category is invented. Required human judgment, safety boundaries, candidate integrity and evidence requirements are preserved. The first Q2 execution returns a complete QA report, not a succession of partial reports.

**The QA Lead confirms one-shot design.** When approving Q2, the QA Lead confirms, and records in `QAM_APPROVAL.md`, that the plan is designed for one-shot execution.

**Repair and retest are conditional.** After the complete initial Q2 report: the QA Executor submits evidence; the QA Lead adjudicates findings; an authorized repair instruction is issued; the Engineer repairs; the QA Executor retests; the required regression is verified; the QA Lead certifies. These are not additional mandatory stages when the initial campaign passes. The Architect and QA Lead authority boundaries stand, including the approved direct-routing arrangement (`RRM_PLAYBOOK.md` §9). The QA Executor never repairs product code. The Engineer never independently certifies the Engineer's own implementation.

**One continuing QA branch.** The QA branch is the continuing certification line, not disposable testing scaffolding. For normal application module execution: (1) Engineering completes the candidate; (2) the Director establishes the QA branch; (3) the QA Executor performs Q1 and Q2; (4) the Engineer and the QA Executor remain in the same application repository and on the same QA branch throughout repair and retest; (5) Engineering and QA work one after the other against controlled candidate identities; (6) there is no concurrent product mutation during QA testing; (7) all required regression checks pass; (8) the QA Lead certifies the final candidate; (9) required cleanup and closeout are completed; (10) the Director publishes and merges the certified QA branch into `main`. No unnecessary repair branches, disposable QA branches or competing certification lines are created. The commit-last alternative and its content-manifest identity requirements (§9) are preserved.

**Git authority.** In application repositories, AI agents never commit, push, merge or perform any other unauthorized Git mutation; the Director retains those operations. The Doctrine Hub synchronization has its own explicitly authorized exception (`DEPLOYMENT_PLAYBOOK.md` §3); the two environments are never confused, and the exception is never generalized."""

APPENDIX_A = """## Appendix A — Shared module mechanics carried from the retired BIM playbook

> **Director ruling, 2026-12-25: BIM is retired as an active Factory methodology.** `FEAT_PLAYBOOK.md`, `RRM_PLAYBOOK.md` and `DEPLOYMENT_PLAYBOOK.md` cited the BIM playbook for mechanics that every module type shares. Those rules are carried here unchanged, so that retiring BIM removes no approved doctrine. They apply to ABM and APBM, and by reference to FIX, FEAT and RRM. The last BIM playbook is preserved in `_ARCHIVE/`. Two of its rules are not carried, because the one-shot rule at the top of this playbook supersedes them: "Stop means stop" between stages, and the anti-pattern "Momentum through a stage gate".

### A.1 Backend integration work

Backend integration work is authored as an ABM, or as an APBM phase. It covers what the BIM method covered: mock-to-live service swaps, middleware replacement, native protocol ports, config-driven architecture (manifests), database-backed features (index tables, RLS), storage integrations, and cross-service wiring. Its success measure is unchanged: the swap behind an existing frontend seam is executed, and the promise that seam already makes is kept.

### A.2 The locked rules

1. **Just-in-time authoring.** Implementation-grade module docs are authored only after (a) the previous module's retrospective exists and (b) a fresh recon of the current repo state is in hand. Before that, a phase holds only a **Phase Seed Brief** (mission, why, dependencies, likely scope, open questions), explicitly non-executable.
2. **Contracts freeze at handoff.** Requirements and acceptance criteria remain immutable except through an attributable approved amendment. Declared lanes inside the module remain writable by their assigned owners for engineering handoff, recon, plans, evidence, findings and rulings. QA records live in the module's `QAM/` under `agent_docs/`. A test-plan edit cannot amend acceptance criteria.
3. **DRAFT until stamped.** Docs coexisting with a not-yet-run recon carry DRAFT — CLAIM STATUS until the post-recon verdict stamps them FINAL. After the stamp, requirements and acceptance criteria are frozen; changes require an attributable approved amendment. Declared engineering handoff and QA evidence lanes remain writable by their assigned owners.
4. **Placeholders from the first keystroke.** Real URLs, credentials, and infrastructure values NEVER enter documents — even as examples. Structural placeholders only; real values live in local env files, supplied by the Coordinator in-session.
5. **Lessons live at repo level** (`agent_docs/LESSONS/`, timestamped, one lesson per file, append-never-edit) — modules end; lessons compound.

### A.3 The manager file — one module, one manager

Every module folder carries one manager body and matching `CLAUDE.md` / `AGENTS.md` entry routing. Engineering routes to the implementation assignment; QA routes into `QAM/`, whose two entries assign QA Executor and point to `QAM_ENTRY.md`. Redirects may share one instruction body. In an ABM, `ABM_ENTRY.md` (§6) is that manager body. Required manager contents:

1. **Status line** — FINAL stamp date + launch condition (e.g., "only after the preceding module merges")
2. **Mission** — one sentence
3. **Verified ground** — facts from recon/prior closures the Engineer may build on WITHOUT re-verification (each with provenance)
4. **Rulings table** — decisions already made by Architect/Coordinator, numbered, with "flag disagreement, don't silently deviate"
5. **TO VERIFY FIRST** — the facts the Engineer's plan must open with, each demanding file:line evidence (the informed-state bridge for anything recon didn't pin)
6. **Scope** — in, and OUT said loud
7. **Forbidden zones** — hard stops, path-level
8. **Numbered hard gates** — measurable, each with its verification method (unit / manual / Coordinator ceremony)
9. **Launch procedure** — Plan Mode contents demanded of the Engineer's ONE plan message
10. **Definition of done** — gates + spec + retrospective + protocol docs + STOP
11. **The Operator launch line** — the single sentence the Coordinator types
12. When a module CLOSES, its manager flips from GO to CLOSED status — a tombstone with a map (status, deliverables, where everything went) so no future session mistakes history for orders.

For an ABM or an APBM phase, the manager also states the one-shot execution instruction (the mandatory rule at the top of this playbook).

### A.4 Standing Engineer doctrine (bake into every manager)

- **Git/cloud authority:** read-only Git inspection is allowed; the Director performs all Git mutations. The module Engineer does not deploy and supplies exact file lists and suggested commit messages.
- **Do not silently deviate:** a change outside the authorized writable surface, including diagnostic, test-runner or build configuration changes, requires explicit authorization before execution. Report the proposed change and its evidence; later ratification is not prior authorization.
- **Baseline-first regression:** full suite before the first change (entering red? repair-or-report before proceeding — a red baseline is a finding, possibly a prior module's defect), full board after the last. Pre-existing failures are proven pre-existing, never silently repaired or suppressed.
- **Failure policy is declared per module contract — degrade is not a universal law.** Degrade-with-console-error-and-safe-fallback applies only where the module contract explicitly declares that losing the dependency is safe (e.g., a convenience index, a receipt). Security, audit, financial, tenant-isolation, and data-integrity-critical dependencies may require **fail-closed** behavior — the contract says which, per dependency, before the Engineer builds.

### A.5 Contracts and seams

- Route-handler/API **external contracts freeze** across module boundaries; only internals are ported (field proof: a middleware was replaced under an unchanged seam with zero frontend diff — the entire point of designing the seam one module earlier).
- Contract changes ship as **numbered amendments** (A1, A2 …) that supersede specific sections and inherit the rest, keeping history honest.
- When replacing a system, **the old system is the oracle for its replacement**: equivalence gates + fixture batteries encode its observable behavior; the old system stays deployed and untouched until a Coordinator retirement ceremony AFTER all gates pass.
- Kill switches are designed in: env-flag fallbacks (mock mode), git-revert paths, and the not-yet-retired predecessor. A kill switch that has never been flipped is a prayer — test the flip as a gate.

### A.6 Anti-patterns (block these)

- **Pre-authoring against assumptions** — implementation docs written before recon (L1's origin: two defects authored into a module six days before evidence existed)
- **Mid-mandate contract mutation** — changing frozen requirements or acceptance criteria without an attributable approved amendment; declared owner-specific output lanes remain writable
- **Scope smuggling** — "while I'm here" fixes, passengers on risky modules; one variable per experiment
- **The Engineer grading his own paper** — acceptance spec drifting into a QA plan, or QA skipped because the board is green
- **Real values as examples** — a URL in a doc's example row is a URL in git history forever
- **Naked module IDs in new work** — provenance is doctrine now
- **Happy-path-only QA** — if nobody deliberately stressed the product, it wasn't QA

### A.7 Definition of Done (module level)

- [ ] All numbered gates green (unit + manual + ceremony as declared)
- [ ] Green board: build + typecheck + full suite, baseline and final
- [ ] `ACCEPTANCE_SPEC.md` finalized and handed to QA
- [ ] Coordinator commits landed per concern; QA-environment / Coordinator setup prerequisites required by `ACCEPTANCE_SPEC.md` executed and verified (genuinely deploy-dependent steps identified separately under Gate D)
- [ ] Independent QA engaged — Gate Q is mandatory for all code-bearing modules; only documentation-only / non-runtime changes may receive a recorded Operator QA waiver
- [ ] Gate D verified for deploy-requiring modules (or recorded N/A with reason)
- [ ] Findings adjudicated and routed
- [ ] `RETROSPECTIVE.md` written — what fought back, not just what worked; lesson candidates flagged for `LESSONS/`
- [ ] Manager flipped to CLOSED with deliverables map
- [ ] Changelog + session log per repo protocol

"""

ABM_HEADER = """# ABM PLAYBOOK
## Application Build Modules — One Bounded Outcome, One-Shot Engineering, Two-Shot QAM

> **Version:** 1.1 · **Date:** 2026-12-25 · **Status:** Active
> **Tier:** 3 — Build Methodology · **Pairs with:** `SOFTWARE_FACTORY_PLAYBOOK.md` › Module Identity & QA Handoff (Factory-level shared doctrine), `APBM_PLAYBOOK.md`, `QAM_PLAYBOOK.md`, `QA_PLAYBOOK.md`, `RRM_PLAYBOOK.md`, `BUG_FIX_PLAYBOOK.md`, `FEAT_PLAYBOOK.md`, `FFM_PLAYBOOK.md`, `ARCHITECT_PLAYBOOK.md`, `ENGINEER_PLAYBOOK.md`, `RECON_QUESTIONNAIRE.md`, `DEPLOYMENT_PLAYBOOK.md`, `TESTING_PLAYBOOK.md`, `APP_FACTORY_SKILLS_PLAYBOOK.md`
> **Owner:** Stark Industries App Factory
> **Provenance:** Adopted into the mainstream App Factory by Director ruling of 2026-12-25. Source: the ABM playbook v1.0 of 2026-10-17 (authoring seat: Architect), written on the experimental 10x track and preserved as received in `_ARCHIVE/`. Pilot evidence at authoring: the Web Factory scraper — scoped Gate Q PASS, cleanup accepted and integrated into main; the Director ride and final product acceptance were pending at that date. Audience: module-writing Architects, Engineers, QA Leads and QA Executors. The source text is kept, except for the integration substitutions listed in the Version History.

---

""" + ONE_SHOT_ENGINEERING + "\n"

APBM_HEADER = """# APBM PLAYBOOK
## Application Phase Build Modules — One Approved Phase, Executed in One Shot

> **Version:** 1.1 · **Date:** 2026-12-25 · **Status:** Active
> **Tier:** 3 — Build Methodology · **Pairs with:** `SOFTWARE_FACTORY_PLAYBOOK.md` › Module Identity & QA Handoff (Factory-level shared doctrine), `ABM_PLAYBOOK.md`, `QAM_PLAYBOOK.md`, `QA_PLAYBOOK.md`, `RRM_PLAYBOOK.md`, `BUG_FIX_PLAYBOOK.md`, `FEAT_PLAYBOOK.md`, `ARCHITECT_PLAYBOOK.md`, `ENGINEER_PLAYBOOK.md`, `RECON_QUESTIONNAIRE.md`, `DEPLOYMENT_PLAYBOOK.md`
> **Owner:** Stark Industries App Factory
> **Provenance:** Adopted into the mainstream App Factory by Director ruling of 2026-12-25. Source: the APBM playbook v1.0 of 18 October 2026 (authoring seat: Architect), written on the experimental 10x track and preserved as received in `_ARCHIVE/`. It is supported by the APBM000/001 pilot experience; its limits are stated in §14. The source text is kept, except for the integration substitutions listed in the Version History.

---

""" + ONE_SHOT_APBM + "\n"

# ---------------------------------------------------------------- new canonical documents, built from the experimental originals
# (id, kind, old, new, note). kind: head = replace everything before the first line that starts with `old`;
# all = replace every occurrence; one = exactly one occurrence; before = insert `new` before the one line starting with `old`;
# versioned = drop ".md" from versioned source filenames (the versioned-references lint forbids them in live documents).
ABM_SUBS = [
    ("ABM-S1", "head", "## 1. The operating promise", ABM_HEADER, "Hub header, provenance and the mandatory one-shot rule (R1, R4, R8)"),
    ("ABM-S2", "one", "**QAM_PLAYBOOK_v1_0.md owns the independent QA process.**", "**`QAM_PLAYBOOK.md` owns the independent QA process.**", "Canonical name"),
    ("ABM-S3", "one", "| Backend-only outcome | Mark UI/design requirements not applicable with rationale; do not manufacture an FFM |",
     "| Backend-only outcome | Mark UI/design requirements not applicable with rationale; do not manufacture an FFM |\n| Backend integration behind an existing frontend seam (the work the retired BIM method carried) | ABM, or an APBM phase; shared mechanics in Appendix A |", "Routing after the retirement of BIM (R2)"),
    ("ABM-S4", "one", "Cody may be Engineer and Opy/Claudy QA, as in the scraper pilot.", "One agent may hold the Engineer seat and another the QA seats, as in the scraper pilot.", "Seats, not persona names"),
    ("ABM-S5", "one", "| ABM_ENTRY.md | Read order, engineering/resume dispatch, limits and next-action rules |",
     "| ABM_ENTRY.md | Read order, engineering/resume dispatch, limits and next-action rules; **states the one-shot execution instruction** (the mandatory rule at the top of this playbook) |", "The Architect writes the instruction into every module (R8)"),
    ("ABM-S6", "one", "| QAM/GOVERNING/ | Versioned governing sources and provenance |",
     "| QAM/REGRESSION/ | The mandatory regression plan, coverage matrix and results (`QAM_PLAYBOOK.md` §8) |\n| QAM/GOVERNING/ | Versioned governing sources and provenance |", "The regression component of template set v0.4"),
    ("ABM-S7", "one", "Do not automatically append Astra → GLM → another final review to every small tool.", "Do not automatically append a fixed chain of specialist reviews to every small tool.", "Seats, not persona names"),
    ("ABM-S8", "one", "Author one complete ABM for the agreed bounded outcome using ABM_PLAYBOOK_v1_0.md.", "Author one complete ABM for the agreed bounded outcome using ABM_PLAYBOOK.md.", "Canonical name"),
    ("ABM-S9", "one", "completion duties. Make one released engineering assignment cover the full\nbuild, self-verification and factual QAM handoff.",
     "completion duties. Make one released engineering assignment cover the full\nbuild, self-verification and factual QAM handoff. State the one-shot\nexecution instruction in ABM_ENTRY.md and in both entry files: continue\nthrough all approved stages without intermediate approval requests.", "The Architect writes the instruction into every module (R8)"),
    ("ABM-S10", "one", "| Automatic Astra/GLM/final-review chain |", "| Automatic specialist final-review chain |", "Seats, not persona names"),
    ("ABM-S11", "one", "This edition consolidates the three September ABM drafts into one operating playbook with folder requirements and templates.",
     "Historical note: this section records the position at v1.0 (2026-10-17). The Factory adopted ABM on 2026-12-25, and DocSet Sync `SYNC_2026-12-24_cyber-pharma-field-learnings` made the reconciliation this section asks for.\n\nThis edition consolidates the three September ABM drafts into one operating playbook with folder requirements and templates.", "Marks the adoption notes as history (R1)"),
    ("ABM-S12", "before", "## 21. Source and authority ledger", APPENDIX_A, "Shared mechanics carried from the retired BIM playbook (R2)"),
    ("ABM-S13", "one", "| 1.0 | 2026-10-17 | Consolidated bounded ABM method; mandatory existing QAM; continuous engineering; conditional repair; usable templates; separate candidate/record/integration identities; certification versus Director acceptance; scraper evidence and limitations |",
     "| 1.0 | 2026-10-17 | Consolidated bounded ABM method; mandatory existing QAM; continuous engineering; conditional repair; usable templates; separate candidate/record/integration identities; certification versus Director acceptance; scraper evidence and limitations |\n| 1.1 | 2026-12-25 | New doc entering Hub: adopted into the mainstream App Factory by Director ruling of 2026-12-25 (DocSet Sync `SYNC_2026-12-24_cyber-pharma-field-learnings`, AMENDED-v3). The v1.0 text is kept, with these integration substitutions: S1 Hub header and provenance, and the new section \"Mandatory rule — one-shot engineering execution\" (Director ruling); S2 canonical document names in place of versioned file names, and versioned source file names in §21 written without their file suffix; S3 the Director and seats named in place of persona and model names; S4 one routing row for backend integration work and the new Appendix A, which carries the shared module mechanics of the retired BIM playbook unchanged, less two rules the one-shot rule supersedes; S5 the one-shot instruction named in the `ABM_ENTRY.md` row of §6 and in the Architect prompt of §17; S6 a `QAM/REGRESSION/` row in §6; S7 a historical note at the head of §20 and on the publication checkpoint below. No section renumbered. The v1.0 original is preserved in `_ARCHIVE/`. |", "Version History row"),
    ("ABM-S14", "one", "**Current publication checkpoint:**", "**Publication checkpoint at v1.0 (2026-10-17, historical):**", "Marks the v1.0 checkpoint as history"),
    ("ABM-S15", "all", "Tony's", "the Director's", "Seats, not persona names"),
    ("ABM-S16", "all", "Tony", "the Director", "Seats, not persona names"),
    ("ABM-S17", "versioned", "", "", "Versioned source file names lose their file suffix (lint rule)"),
]

APBM_VH = """
## Version History

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-10-18 | Final authored v1.0 on the experimental 10x track: phase map, seats, E1 recon, the implementation-ready phase, E2 continuous execution, embedded QAM, effects and stop rules, repair, returns, closeout. Supported by the APBM000/001 pilot. |
| 1.1 | 2026-12-25 | New doc entering Hub: adopted into the mainstream App Factory by Director ruling of 2026-12-25 (DocSet Sync `SYNC_2026-12-24_cyber-pharma-field-learnings`, AMENDED-v3). The v1.0 text is kept, with these integration substitutions: S1 Hub header and provenance, and the new section "Mandatory rule — one-shot execution, one approved phase at a time" (Director ruling); S2 canonical document names in place of the package's `REFERENCES/` snapshots; S3 the Director named in place of a persona name; S4 Git mutations in application repositories are the Director's alone, in place of "authorized Git owner" and delegated commits (Director ruling); S5 FEAT named in place of the retired BIM in §2; S6 the companion templates and folder specification of the v1.0 package, which were not brought into the Hub, replaced by pointers to `ABM_PLAYBOOK.md` §6, §16 and §17; S7 the closing adoption sentence of §14 restated as done; this Version History added. No section renumbered. The v1.0 original is preserved in `_ARCHIVE/`. |
"""

APBM_SUBS = [
    ("APBM-S1", "head", "## 1. The operating promise", APBM_HEADER, "Hub header, provenance and the mandatory one-shot rule (R1, R4, R8)"),
    ("APBM-S2", "one", "Architect accepts engineering readiness; authorized Git owner commits the candidate; checkout ownership transfers explicitly", "Architect accepts engineering readiness; the Director commits the candidate; checkout ownership transfers explicitly", "Git mutations are the Director's (R7)"),
    ("APBM-S3", "one", "usually FIX/BIM/RRM according to the actual scope", "usually FIX/FEAT/RRM according to the actual scope", "BIM retired (R2)"),
    ("APBM-S4", "one", "release and Git authority; may explicitly delegate bounded operations |", "release and all Git mutations; may explicitly delegate bounded operations that are not Git mutations |", "Git mutations are the Director's (R7)"),
    ("APBM-S5", "one", "explicitly accepts ownership in `QAM/HANDOFFS/QA_HANDOFF.md`.", "explicitly accepts ownership in the module's `QAM/HANDOFFS/` lane.", "The named file is not in the QAM template set"),
    ("APBM-S6", "one", "Mutating Git operations follow current authorization. A delegated local commit does not imply permission for push, merge, branch deletion or history rewriting.",
     "Mutating Git operations are the Director's: in application repositories, agents never commit, push, merge or perform any other Git mutation (`DEPLOYMENT_PLAYBOOK.md` §3).", "Git mutations are the Director's (R7)"),
    ("APBM-S7", "one", "Use `TEMPLATES/RECON_ASSIGNMENT.md`. Cover these areas as applicable:", "Write the recon assignment as one document. Cover these areas as applicable:", "Companion template not in the Hub"),
    ("APBM-S8", "one", "See the companion folder specification and the unchanged governing QAM reference.", "Use the module package of `ABM_PLAYBOOK.md` §6, one per phase, and the QAM of `QAM_PLAYBOOK.md`.", "Companion specification not in the Hub"),
    ("APBM-S9", "one", "general session records go under `agent_docs/SESSIONS/` in Tony's convention.", "general session records go under `agent_docs/SESSIONS/` in the Director's convention.", "Seats, not persona names"),
    ("APBM-S10", "one", "After the authorized Git owner commits, use an external receipt", "After the Director commits, use an external receipt", "Git mutations are the Director's (R7)"),
    ("APBM-S11", "one", "`REFERENCES/QAM_PLAYBOOK_v1_0.md` governs packaging and the two-shot QA process; `REFERENCES/QA_PLAYBOOK_v1_1.md` supplies the referenced QA doctrine. They are preserved source snapshots, not new revisions authored here. Use the applicable adopted versions in each real repository and resolve material conflicts before execution.",
     "`QAM_PLAYBOOK.md` governs packaging and the two-shot QA process; `QA_PLAYBOOK.md` supplies the QA doctrine it refers to. Use the versions adopted in each real repository and resolve material conflicts before execution.", "Canonical names"),
    ("APBM-S12", "one", "the Engineer implements them; the authorized Git owner commits; independent QA retests", "the Engineer implements them; the Director commits; independent QA retests", "Git mutations are the Director's (R7)"),
    ("APBM-S13", "one", "4. Director or authorized delegate commits approved records and resolves unrelated changes.", "4. The Director commits approved records and resolves unrelated changes.", "Git mutations are the Director's (R7)"),
    ("APBM-S14", "one", "6. Authorized Git owner integrates the exact branch,", "6. The Director integrates the exact branch,", "Git mutations are the Director's (R7)"),
    ("APBM-S15", "one", "descriptive `--no-ff` merge commits under Tony's convention.", "descriptive `--no-ff` merge commits under the Director's convention.", "Seats, not persona names"),
    ("APBM-S16", "one", "Use the companion templates to author the next module. The Factory Doc Sync Architect installs this package through the existing sync process, reconciles conflicting active instructions and links the canonical QAM version. No new installable agent skill is created by this documentation package.",
     "Use the templates of `ABM_PLAYBOOK.md` §16 and §17 to author the next module. This playbook was installed in the Factory DocSet on 2026-12-25 through the governed sync process. No new installable agent skill is created by it.", "Companion templates not in the Hub; adoption done (R1)"),
    ("APBM-S17", "tail", "", APBM_VH, "Version History section added"),
]

WF = BM + "_workflows/"
WORKFLOW_SUBS = [
    ("WF-S1", "one", "# BIM lifecycle and Engine 2 system review", "# ABM / APBM lifecycle and Engine 2 system review", "BIM retired (R2)"),
    ("WF-S2", "one", "> **Version:** 1.0 · **Date:** 2026-10-18 · **Status:** Active reference", "> **Version:** 1.1 · **Date:** 2026-12-25 · **Status:** Active reference", "Version"),
    ("WF-S3", "one", "> **Governed by:** `BIM_PLAYBOOK.md`, `SOFTWARE_FACTORY_PLAYBOOK.md` §2,", "> **Governed by:** `ABM_PLAYBOOK.md`, `APBM_PLAYBOOK.md`, `SOFTWARE_FACTORY_PLAYBOOK.md` §2,", "Governing playbooks (R1, R2)"),
    ("WF-S4", "one", "This derivative follows RUL-01…15 and Tony’s explicit workflow/diagram correction assignment of 2026-10-16.", "This derivative follows RUL-01…15 and the Director’s explicit workflow/diagram correction assignment of 2026-10-16. Version 1.1 (2026-12-25) names ABM and APBM in place of the retired BIM and marks the one-shot steps; the v1.0 reference and diagram are in `_ARCHIVE/`.", "Seats; what v1.1 changed"),
    ("WF-S5", "one", "![Revised stick-actor workflow](../_assets/workflows/BIM_WORKFLOW.svg)", "![Revised stick-actor workflow](../_assets/workflows/ABM_APBM_WORKFLOW.svg)", "Diagram file name"),
    ("WF-S6", "one", "2. **Architect:** Author BIM just in time; prepare contract and QAM.", "2. **Architect:** Author the ABM or APBM phase just in time; prepare contract and QAM; state the one-shot instruction.", "BIM retired; one-shot (R2, R8)"),
    ("WF-S7", "one", "4. **Engineer:** Implement, verify and complete factual handoff.", "4. **Engineer:** Implement, verify and complete factual handoff, in one shot.", "One-shot (R4)"),
    ("WF-S8", "one", "6. **QA Executor:** Q1 recon and independent plan.", "6. **QA Executor:** Q1 recon and independent plan, in one shot.", "One-shot (R5)"),
    ("WF-S9", "one", "9. **QA Executor:** Q2 tests and findings.", "9. **QA Executor:** Q2 tests and findings, in one shot.", "One-shot (R5)"),
    ("WF-S10", "one", "Read-only Git inspection and declared reporting writes are permitted; Tony performs all Git mutations.", "Once released, Engineering and each QA shot continue through all approved stages without intermediate approval requests (`ABM_PLAYBOOK.md` › Mandatory rule; `QAM_PLAYBOOK.md` › Mandatory rule). Read-only Git inspection and declared reporting writes are permitted; the Director performs all Git mutations.", "One-shot at the entry point (R8); seats"),
    ("WF-S11", "one", "| 1.0 | 2026-10-18 | Revised workflow and stick diagram; original retained; review checkpoints and seat boundaries reconciled | MC-06; W01–W23; RUL-01–RUL-15; Tony 2026-10-16 correction assignment |",
     "| 1.0 | 2026-10-18 | Revised workflow and stick diagram; original retained; review checkpoints and seat boundaries reconciled | MC-06; W01–W23; RUL-01–RUL-15; Director 2026-10-16 correction assignment |\n| 1.1 | 2026-12-25 | Renamed from the BIM workflow reference: ABM and APBM named in place of the retired BIM; steps 2, 4, 6 and 9 and the entry paragraph state one-shot execution; diagram relabelled to match. The v1.0 reference and diagram are preserved in `_ARCHIVE/` | Director rulings of 2026-12-25; AMENDED-v3 |", "Version History row; seats"),
]
SVG_SUBS = [
    ("SVG-S1", "all", "BIM lifecycle and Engine 2 system review", "ABM / APBM lifecycle and Engine 2 system review", "Title and heading"),
    ("SVG-S2", "one", "v1.0 · revised workflow reference · RUL-01–15", "v1.1 · revised workflow reference · RUL-01–15", "Version label"),
    ("SVG-S3", "one", ">2. Author BIM just in<", ">2. Author ABM or APBM<", "Step 2, line 1"),
    ("SVG-S4", "one", ">time; prepare contract<", ">phase just in time;<", "Step 2, line 2"),
    ("SVG-S5", "one", ">and QAM<", ">contract and QAM<", "Step 2, line 3"),
    ("SVG-S6", "one", ">complete factual handoff<", ">hand off, in one shot<", "Step 4, line 2"),
    ("SVG-S7", "one", ">independent plan<", ">plan, in one shot<", "Step 6, line 2"),
    ("SVG-S8", "one", ">9. Q2 tests and findings<", ">9. Q2 in one shot; findings<", "Step 9"),
]
BUILT = [
    ("_ARCHIVE/ABM_PLAYBOOK_v1_0.md", BM + "ABM_PLAYBOOK.md", ABM_SUBS, "R1, R4, R8", "New canonical document, version 1.1"),
    ("_ARCHIVE/APBM_PLAYBOOK_v1_0.md", BM + "APBM_PLAYBOOK.md", APBM_SUBS, "R1, R4, R7, R8", "New canonical document, version 1.1"),
    ("_ARCHIVE/BIM_WORKFLOW_v1_0.md", WF + "ABM_APBM_WORKFLOW.md", WORKFLOW_SUBS, "R1, R2, R8", "Workflow reference, version 1.1"),
    ("_ARCHIVE/BIM_WORKFLOW_v1_0.svg", BM + "_assets/workflows/ABM_APBM_WORKFLOW.svg", SVG_SUBS, "R1, R2, R8", "Diagram, relabelled"),
]

# ---------------------------------------------------------------- edits to existing documents
# (row, file, kind, old, new, rulings). kind: replace = the one occurrence of `old`; after = new paragraph below the one line
# containing `old`; row = new line directly below the one line containing `old`; delete = remove the one line containing `old`.
LINK_OLD_1 = "[BIM and Engine 2](../03_BUILD_METHODOLOGY/_workflows/BIM_WORKFLOW.md)"
LINK_NEW_1 = "[ABM/APBM and Engine 2](../03_BUILD_METHODOLOGY/_workflows/ABM_APBM_WORKFLOW.md)"
LINK_OLD_2 = "[BIM through Engine 2](_workflows/BIM_WORKFLOW.md)"
LINK_NEW_2 = "[ABM/APBM through Engine 2](_workflows/ABM_APBM_WORKFLOW.md)"
PAIRS_NEW = "`ABM_PLAYBOOK.md`, `APBM_PLAYBOOK.md`"
EDITS = [
    # --- constitution
    ("SFP-1", CO + "SOFTWARE_FACTORY_PLAYBOOK.md", "replace", LINK_OLD_1, LINK_NEW_1, "R2"),
    ("SFP-2", CO + "SOFTWARE_FACTORY_PLAYBOOK.md", "replace", "*(Factory-wide — governs BIM, FIX, FEAT, and all future module types)*", "*(Factory-wide — governs ABM, APBM, FIX, FEAT, RRM and all future module types)*", "R1, R2"),
    ("SFP-3", CO + "SOFTWARE_FACTORY_PLAYBOOK.md", "replace", "e.g., `BIM-006-ADK-HARNESS`, `FIX-004-CYBER-PHARMA`, `FEAT-002-ADK-HARNESS`.", "e.g., `ABM-001-EXAMPLE-APP`, `FIX-004-CYBER-PHARMA`, `FEAT-002-ADK-HARNESS`.", "R2"),
    ("SFP-4", CO + "SOFTWARE_FACTORY_PLAYBOOK.md", "after", "`QAM_PLAYBOOK.md` owns this packaging and sequence. Existing modules already in flight retain their recorded sequence until an attributable amendment.",
     "**Module types (Director rulings of 2026-12-25).** ABM (Application Build Module: one bounded application or tool outcome, `ABM_PLAYBOOK.md`), APBM (Application Phase Build Module: one bounded phase of a planned application campaign, `APBM_PLAYBOOK.md`) and QAM (`QAM_PLAYBOOK.md`) are adopted components of the mainstream App Factory, not experimental methods. The defined module types are ABM, APBM, FFM, FIX, FEAT and RRM. BIM is retired as an active methodology: backend integration work is authored as an ABM, or as an APBM phase, or as another approved module type where one fits. Closed BIM modules, their evidence, their records and their names stand as history (item 5 above), and the last BIM playbook is preserved in `_ARCHIVE/`. The 10x Lab is reserved for new experimental methodologies and research.\n\n**One-shot execution is mandatory (Director ruling of 2026-12-25).** Engineering of an ABM or of an APBM phase is released once and executed continuously, through all approved stages, the self-verification and the factual QAM handoff. Independent QA is two shots, Q1 and Q2, each executed in one shot. A stop is made only for an authorized stop condition. The authoritative rules are " + RULE_E + " and " + RULE_Q + ". Every Architect who authors an ABM or an APBM states the one-shot instruction in the module's entry files, and every QA Lead who approves Q2 confirms that the plan is designed for one-shot execution.", "R1, R2, R3, R4, R5, R8"),
    ("BLU-1", CO + "APP_FACTORY_BLUEPRINT.md", "replace", LINK_OLD_1, LINK_NEW_1, "R2"),
    ("BLU-2", CO + "APP_FACTORY_BLUEPRINT.md", "after", "@2:Engine and review vocabulary: `SOFTWARE_FACTORY_PLAYBOOK.md` §2,",
     "**One-shot execution is mandatory.** In Phase 4 the Engineer executes the released ABM, or the released APBM phase, in one shot, and QA runs in two shots, Q1 and Q2, each in one shot: " + RULE_E + " and " + RULE_Q + ". Module types, the adoption of ABM, APBM and QAM, and the retirement of BIM: `SOFTWARE_FACTORY_PLAYBOOK.md` §2.5.", "R1, R2, R8"),
    # --- pipeline agents
    ("ARC-1", PA + "ARCHITECT_PLAYBOOK.md", "after", "A module contract names the existing functionality that must be preserved, so the module's regression plan can map it (`QAM_PLAYBOOK.md` §8).",
     "**One-shot execution is written into every module.** An Architect who authors an ABM or an APBM phase states the one-shot execution instruction in the module's entry files, sees that recon and the Engineer's plan resolve the reasonably discoverable blockers before release, and prepares the QAM for two shots, each run in one shot (" + RULE_E + "; `APBM_PLAYBOOK.md`; " + RULE_Q + "). Backend integration work is authored as an ABM or an APBM phase; BIM is retired (`SOFTWARE_FACTORY_PLAYBOOK.md` §2.5).", "R2, R8"),
    ("ENG-1", PA + "ENGINEER_PLAYBOOK.md", "after", "When code is complete and self-verified, the Engineer hands the candidate and factual QAM engineering handoff to independent QA on the Director-created QA branch;",
     "**One-shot execution.** For an ABM or an APBM phase, once the plan is approved and the work is released, the Engineer executes the whole approved implementation continuously: every internal stage, the complete self-verification and the factual QAM handoff. The Engineer does not stop to report that a stage passed or to ask permission for the next approved stage. A stop is made only for an authorized stop condition (" + RULE_E + " and §9). In application repositories the Engineer never commits, pushes or merges; the Director does.", "R4, R7, R8"),
    ("REC-1", PA + "RECON_QUESTIONNAIRE.md", "row", "- **One pass.** The questionnaire is answered in one shot and handed back.",
     "- **Recon feeds one-shot execution.** For an ABM or an APBM phase, recon and the Engineer's Plan Mode must surface every reasonably discoverable execution blocker before the work is released, because the released work is then executed in one shot. The list of what to settle is in " + RULE_E + ".", "R4, R8"),
    # --- build methodology
    ("QAM-1", BM + "QAM_PLAYBOOK.md", "replace", "`RRM_PLAYBOOK.md`, `BIM_PLAYBOOK.md`, `FFM_PLAYBOOK.md`,", "`RRM_PLAYBOOK.md`, " + PAIRS_NEW + ", `FFM_PLAYBOOK.md`,", "R1, R2"),
    ("QAM-2", BM + "QAM_PLAYBOOK.md", "replace", "This applies to RRM, FFM, BIM, TRM, FIX, FEAT, ABM, APBM and future module types.", "This applies to ABM, APBM, RRM, FFM, TRM, FIX, FEAT and future module types.", "R1, R2"),
    ("QAM-3", BM + "QAM_PLAYBOOK.md", "after", "The practical Director experience is: place one complete module pack,", ONE_SHOT_QAM, "R5, R6, R7, R8"),
    ("QAM-4", BM + "QAM_PLAYBOOK.md", "delete", "| BIM | Actual service/schema/API contracts, environment parity, auth/RLS/tenant negatives, data fixtures, allowed writes, rollback and regression |", "", "R2"),
    ("QAM-5", BM + "QAM_PLAYBOOK.md", "replace", "| ABM, APBM (module types defined on the separate 10X track) | Instantiate QAM under their own track's rules; their methodology is not Factory DocSet doctrine (Director boundary, 2026-10-14) |",
     "| ABM, APBM | The frozen acceptance contract and protected boundaries of `ABM_PLAYBOOK.md` and `APBM_PLAYBOOK.md`. For backend integration work: actual service/schema/API contracts, environment parity, auth/RLS/tenant negatives, data fixtures, allowed writes, rollback and regression. For an APBM phase: the phase boundary, the seams to earlier phases and their regression |", "R1, R2"),
    ("QAM-6", BM + "QAM_PLAYBOOK.md", "replace", "RRM-004 alone does not validate every BIM, TRM, ABM/APBM, runtime,", "RRM-004 alone does not validate every TRM, ABM/APBM, runtime,", "R2"),
    ("RRM-1", BM + "RRM_PLAYBOOK.md", "replace", "`QA_PLAYBOOK.md`, `BIM_PLAYBOOK.md` (module mechanics reference),", "`QA_PLAYBOOK.md`, `ABM_PLAYBOOK.md` (module mechanics reference), `APBM_PLAYBOOK.md`,", "R1, R2"),
    ("RRM-2", BM + "RRM_PLAYBOOK.md", "replace", "It does not consume the identity of the next BIM, FIX or FEAT", "It does not consume the identity of the next ABM, APBM, FIX or FEAT", "R2"),
    ("RRM-3", BM + "RRM_PLAYBOOK.md", "replace", "are documented in `BIM_PLAYBOOK.md` §4–§12 and apply by reference.", "are documented in `ABM_PLAYBOOK.md` (§4–§15 and Appendix A) and apply by reference.", "R2"),
    ("RRM-4", BM + "RRM_PLAYBOOK.md", "replace", LINK_OLD_2, LINK_NEW_2, "R2"),
    ("RRM-5", BM + "RRM_PLAYBOOK.md", "replace", "(the module manager, `BIM_PLAYBOOK.md` §5)", "(the module manager, `ABM_PLAYBOOK.md` Appendix A)", "R2"),
    ("RRM-6", BM + "RRM_PLAYBOOK.md", "after", "## 12. Continuous Execution Within a Released Assignment",
     "The Factory-wide rule is one-shot execution: released engineering runs continuously, and QA runs in two shots, each in one shot, on the one continuing QA branch (" + RULE_E + "; " + RULE_Q + "). This section applies that rule to an RRM.", "R8"),
    ("DEP-1", BM + "DEPLOYMENT_PLAYBOOK.md", "replace", "`SOFTWARE_FACTORY_PLAYBOOK.md`, `BIM_PLAYBOOK.md`, `FFM_PLAYBOOK.md`,", "`SOFTWARE_FACTORY_PLAYBOOK.md`, " + PAIRS_NEW + ", `FFM_PLAYBOOK.md`,", "R1, R2"),
    ("DEP-2", BM + "DEPLOYMENT_PLAYBOOK.md", "replace", "`BUG_FIX_PLAYBOOK.md` §12–§13, `BIM_PLAYBOOK.md` §6–§7 and the Blueprint's Phase 5", "`BUG_FIX_PLAYBOOK.md` §12–§13, the BIM playbook (since retired) §6–§7 and the Blueprint's Phase 5", "R2"),
    ("DEP-3", BM + "DEPLOYMENT_PLAYBOOK.md", "replace", "Existing BIM cloud-zero restrictions remain in force in their declared context.", "The rule that the module Engineer does not deploy (`ABM_PLAYBOOK.md` §9 and Appendix A) remains in force.", "R2"),
    ("DEP-4", BM + "DEPLOYMENT_PLAYBOOK.md", "replace", "| Project module engineering (FFM, BIM, FIX, FEAT, RRM) |", "| Project module engineering (ABM, APBM, FFM, FIX, FEAT, RRM) |", "R1, R2 — protected line, see section 4"),
    ("DEP-5", BM + "DEPLOYMENT_PLAYBOOK.md", "replace", "| RULED (`BIM_PLAYBOOK.md` §7) |", "| RULED (`ABM_PLAYBOOK.md` §9 and Appendix A; Director ruling of 2026-12-25) |", "R2, R7 — protected line, see section 4"),
    ("DEP-6", BM + "DEPLOYMENT_PLAYBOOK.md", "replace", "| RULED (`BIM_PLAYBOOK.md` §6) |", "| RULED (`ABM_PLAYBOOK.md` §10; Director ruling of 2026-12-25) |", "R2, R7 — protected line, see section 4"),
    ("QA-1", BM + "QA_PLAYBOOK.md", "replace", "independently verifies BIM, FIX, FEAT, FFM, prototype,", "independently verifies ABM, APBM, FIX, FEAT, FFM, prototype,", "R1, R2"),
    ("QA-2", BM + "QA_PLAYBOOK.md", "replace", "Every BIM, FIX, FEAT, FFM, prototype promotion, or release should hand QA a completion package.", "Every ABM, APBM, FIX, FEAT, FFM, prototype promotion, or release should hand QA a completion package.", "R1, R2"),
    ("QA-3", BM + "QA_PLAYBOOK.md", "replace", "Every meaningful BIM, FIX, FEAT, or release should produce or reference:", "Every meaningful ABM, APBM, FIX, FEAT, or release should produce or reference:", "R1, R2"),
    ("QA-4", BM + "QA_PLAYBOOK.md", "replace", "# 24. BIM / FEAT Verification Protocol", "# 24. ABM / APBM / FEAT Verification Protocol", "R2 — section title only, number kept"),
    ("QA-5", BM + "QA_PLAYBOOK.md", "replace", "For BIM and FEAT work:", "For ABM, APBM and FEAT work:", "R2"),
    ("QA-6", BM + "QA_PLAYBOOK.md", "after", "Every module's QAM carries a dedicated regression component — a plan, a coverage matrix and results (`QAM_PLAYBOOK.md` §8).",
     "**Two shots, each in one shot.** A module's QA runs as Q1 (recon and test planning) and Q2 (execution), each executed continuously. A failed criterion is a finding to record while every remaining safe check continues; only the eight stop types interrupt; and the QA Lead who approves Q2 confirms that the plan is designed for one-shot execution (" + RULE_Q + ").", "R5, R8"),
    ("TST-1", BM + "TESTING_PLAYBOOK.md", "after", "**Regression across modules.** The application owns its durable automated tests;",
     "**One-shot execution.** Tests that an approved plan already covers are run without asking again: the engineering self-verification inside the one-shot engineering execution, and QA's tests inside Q2 (" + RULE_E + "; " + RULE_Q + ").", "R4, R5, R8"),
    ("FEA-1", BM + "FEAT_PLAYBOOK.md", "replace", "`BIM_PLAYBOOK.md` (module mechanics reference — this playbook only states deltas),", "`ABM_PLAYBOOK.md` (module mechanics reference — this playbook only states deltas), `APBM_PLAYBOOK.md`,", "R1, R2"),
    ("FEA-2", BM + "FEAT_PLAYBOOK.md", "replace", "no backend seam changes hands (that's a BIM)", "no backend seam changes hands (that's an ABM or an APBM phase)", "R2"),
    ("FEA-3", BM + "FEAT_PLAYBOOK.md", "replace", "it's a BIM wearing a costume — reclassify it.", "it's backend integration work wearing a costume — reclassify it as an ABM or an APBM phase.", "R2"),
    ("FEA-4", BM + "FEAT_PLAYBOOK.md", "replace", "FEAT inherits these from the Factory level — never from BIM. Module *mechanics* shared with BIM (one-folder package, one CLAUDE.md manager, stage-gate lifecycle, freeze rule, Plan Mode, verify-first, read-only Git inspection with Director-only mutations and the existing BIM cloud restrictions, baseline-first regression, per-module failure policy, anti-patterns, Definition of Done) are documented in `BIM_PLAYBOOK.md` §4–§12 and apply to FEATs by reference.",
     "FEAT inherits these from the Factory level — never from another module type. Module *mechanics* shared with ABM (one-folder package, one CLAUDE.md manager, the lifecycle, freeze rule, Plan Mode, verify-first, read-only Git inspection with Director-only mutations and the rule that the module Engineer does not deploy, baseline-first regression, per-module failure policy, anti-patterns, Definition of Done) are documented in `ABM_PLAYBOOK.md` (§4–§15 and Appendix A) and apply to FEATs by reference.", "R2"),
    ("FEA-5", BM + "FEAT_PLAYBOOK.md", "replace", "is a misclassified BIM.", "is misclassified backend integration work (an ABM or an APBM phase).", "R2"),
    ("FEA-6", BM + "FEAT_PLAYBOOK.md", "replace", "BIM_PLAYBOOK §12 applies, plus:", "The Definition of Done in ABM_PLAYBOOK Appendix A applies, plus:", "R2"),
    ("FIX-1", BM + "BUG_FIX_PLAYBOOK.md", "replace", "any defect discovered during an FFM, BIM, FEAT, deployment,", "any defect discovered during an FFM, ABM, APBM, FEAT, deployment,", "R1, R2"),
    ("FIX-2", BM + "BUG_FIX_PLAYBOOK.md", "replace", "inherited from the Factory, never from BIM)", "inherited from the Factory, never from another module type)", "R2"),
    ("FFM-1", BM + "FFM_PLAYBOOK.md", "replace", LINK_OLD_2, LINK_NEW_2, "R2"),
    # --- QAM template set v0.4
    ("TPL-1", TQ + "CLAUDE.md", "after", "Being pointed at this folder authorizes **Q1 only**",
     "**One-shot rule (mandatory).** Q1 and Q2 are each executed in one shot. Once a shot is authorized, continue through every approved step without asking for permission between steps or test groups. A failed check is a finding to record; every remaining safe, independent check continues. Only the eight stop types of `QAM_PLAYBOOK.md` §11 interrupt execution. Return one complete package for the shot.", "R5, R8"),
    ("TPL-2", TQ + "AGENTS.md", "after", "Being pointed at this folder authorizes **Q1 only**",
     "**One-shot rule (mandatory).** Q1 and Q2 are each executed in one shot. Once a shot is authorized, continue through every approved step without asking for permission between steps or test groups. A failed check is a finding to record; every remaining safe, independent check continues. Only the eight stop types of `QAM_PLAYBOOK.md` §11 interrupt execution. Return one complete package for the shot.", "R5, R8"),
    ("TPL-3", TQ + "QAM_ENTRY.md", "replace", "`<<MODULE_TYPE: RRM · FFM · BIM · FIX · FEAT · other defined type>>`", "`<<MODULE_TYPE: ABM · APBM · RRM · FFM · FIX · FEAT · other defined type>>`", "R1, R2"),
    ("TPL-4", TQ + "QAM_ENTRY.md", "after", "Authority rule (playbook §6): being pointed at this folder and asked to start authorizes **Q1 only**",
     "One-shot rule (mandatory; playbook §1, Mandatory rule): Q1 and Q2 are each executed in one shot. Within an authorized shot, continue through every approved step without asking for permission between steps or test groups. A failed acceptance criterion is a finding to record, and every remaining safe, independent check continues. Only the eight stop types interrupt execution. Each shot returns one complete package, not partial reports.", "R5, R8"),
    ("TPL-5", TQ + "QAM_PREFLIGHT.md", "after", "Q1 is read-only toward product and live business data; writes go only to the declared QA lane and approved transient setup.",
     "Q1 is where predictable operational problems are found and resolved: authentication and QA identities, test credentials and roles, the environment, the build and runtime, browser and automation tooling, test data, permissions and permitted effects. Do not knowingly carry an unresolved authentication, environment, tooling or access problem into Q2 (playbook §1, Mandatory rule).", "R5, R8"),
    ("TPL-6", TQ + "QAM_TEST_PLAN.md", "row", "| Amendment record | §8 (exact edits the QA Lead supplied; diff preserved) |",
     "| One-shot design (mandatory) | This plan is written so that Q2 runs in one shot: every prerequisite is settled in Q1, the tests are in an order that needs no permission between groups, and a failed check is recorded while the remaining safe checks continue. The QA Lead confirms this in `QAM_APPROVAL.md` §2 |", "R5, R8"),
    ("TPL-7", TQ + "QAM_APPROVAL.md", "row", "| Regression plan identity: `REGRESSION/REGRESSION_PLAN.md` SHA-256 after amendments | NOT RECORDED |",
     "| Plan designed for one-shot Q2 execution, confirmed by the QA Lead (playbook §1, Mandatory rule) | NOT RECORDED |", "R8"),
    ("TPL-8", TQ + "PARENT_ENTRY_ROUTING.md", "replace", "Completing `QAM/QAM_MANIFEST.md` and `QAM/HANDOFFS/ENGINEERING_HANDOFF.md` is part of this assignment.",
     "Completing `QAM/QAM_MANIFEST.md` and `QAM/HANDOFFS/ENGINEERING_HANDOFF.md` is part of this assignment. For an ABM or an APBM phase, execute the released assignment in one shot: continue through all approved stages, the self-verification and the handoff without intermediate approval requests; stop only for an authorized stop condition.", "R4, R8"),
    ("TPL-9", TQ + "GOVERNING/README.md", "replace", "`<<BIM / FFM / FIX / FEAT / RRM>>_PLAYBOOK`", "`<<ABM / APBM / FFM / FIX / FEAT / RRM>>_PLAYBOOK`", "R1, R2"),
    ("TPL-10", TQ + "README.md", "replace", "(RRM, FFM, BIM, FIX/FEAT; TRM only once the Factory defines it)", "(ABM/APBM, RRM, FFM, FIX/FEAT; TRM only once the Factory defines it)", "R1, R2"),
    ("TPL-11", TQ + "QAM_RISK_REQUIREMENTS.md", "delete", "| BIM | actual service/schema/API contracts; environment parity; auth/RLS/tenant negatives; data fixtures; allowed writes; rollback; regression |", "", "R2"),
    ("TPL-12", TQ + "QAM_RISK_REQUIREMENTS.md", "replace", "| other tracks (ABM / APBM) | instantiate QAM under their own track's rules; their methodology is not Factory DocSet doctrine |",
     "| ABM / APBM | the frozen acceptance contract and protected boundaries; for backend integration work: actual service/schema/API contracts; environment parity; auth/RLS/tenant negatives; data fixtures; allowed writes; rollback; regression; for an APBM phase: the phase boundary, the seams to earlier phases and their regression |", "R1, R2"),
    ("TPL-13", TQ + "QAM_RISK_REQUIREMENTS.md", "replace", "| BIM / FEAT / FIX touching backends |", "| ABM / APBM / FEAT / FIX touching backends |", "R2 — locked standing requirement SR-7, see section 4"),
]

# ---------------------------------------------------------------- versions
# Documents first bumped by this amendment: (file, old version, old date, new version, Version History text)
BUMPS = [
    (BM + "FEAT_PLAYBOOK.md", "1.1", "2026-10-18", "1.2", "Director rulings of 2026-12-25 (DocSet Sync `SYNC_2026-12-24_cyber-pharma-field-learnings`, AMENDED-v3): BIM is retired. The module mechanics reference is now ABM_PLAYBOOK (§4–§15 and Appendix A); backend integration work is named as an ABM or an APBM phase in §1 and §6; the Definition of Done pointer in §8 follows. No FEAT rule changed. Historical BIM module names are kept."),
    (BM + "BUG_FIX_PLAYBOOK.md", "1.1", "2026-10-18", "1.2", "Director rulings of 2026-12-25 (DocSet Sync `SYNC_2026-12-24_cyber-pharma-field-learnings`, AMENDED-v3): BIM is retired. ABM and APBM named in the scope sentence; the identity rule says \"never from another module type\". No FIX rule changed. Historical BIM module names are kept."),
    (BM + "FFM_PLAYBOOK.md", "1.3", "2026-10-18", "1.4", "Director rulings of 2026-12-25 (DocSet Sync `SYNC_2026-12-24_cyber-pharma-field-learnings`, AMENDED-v3): the fourth workflow reference is renamed for ABM and APBM, because BIM is retired. One link changed; no FFM rule changed."),
    (CO + "APP_FACTORY_BLUEPRINT.md", "2.2", "2026-10-18", "2.3", "Director rulings of 2026-12-25 (DocSet Sync `SYNC_2026-12-24_cyber-pharma-field-learnings`, AMENDED-v3): one pointer paragraph below the full workflow — one-shot execution is mandatory, with the owning rules in ABM_PLAYBOOK and QAM_PLAYBOOK; the fourth workflow reference is renamed for ABM and APBM, because BIM is retired."),
    (PA + "RECON_QUESTIONNAIRE.md", "0.6", "2026-10-18", "0.7", "Director rulings of 2026-12-25 (DocSet Sync `SYNC_2026-12-24_cyber-pharma-field-learnings`, AMENDED-v3): one bullet in \"How To Use This\" — recon feeds one-shot execution, with the list of blockers to settle owned by ABM_PLAYBOOK."),
]
# Documents already bumped in this run: same version (one bump per run), new date, one added Version History row.
AMENDS = [
    (CO + "SOFTWARE_FACTORY_PLAYBOOK.md", "1.5", "§2.5: module types stated (ABM, APBM and QAM adopted into the mainstream Factory; BIM retired; the 10x Lab reserved for new research) and one-shot execution stated as mandatory, with pointers to the owning rules; the §2.5 heading and its example ID no longer name BIM; the fourth workflow reference renamed."),
    (PA + "ARCHITECT_PLAYBOOK.md", "2.4", "§1 Core Responsibilities: one pointer paragraph — the Architect writes the one-shot execution instruction into every ABM and APBM module; backend integration work is authored as an ABM or an APBM phase."),
    (PA + "ENGINEER_PLAYBOOK.md", "1.4", "§17: one paragraph — one-shot execution of a released ABM or APBM phase, and no Git mutation by the Engineer in application repositories; pointer to the owning rule."),
    (BM + "QAM_PLAYBOOK.md", "1.1", "§1: new subsection \"Mandatory rule — two shots, each executed in one shot\" (what Q1 settles, Q2 in one shot, the QA Lead's one-shot confirmation, conditional repair and retest, the one continuing QA branch, Git authority); ABM and APBM named as mainstream module types in §1 and §16, where the BIM row is folded into the ABM/APBM row; Pairs-with updated. BIM is retired."),
    (BM + "RRM_PLAYBOOK.md", "1.1", "The module mechanics reference is now ABM_PLAYBOOK (§4–§15 and Appendix A) in the header, §1 and §6; §12 gains one pointer sentence to the Factory-wide one-shot rule; the fourth workflow reference renamed. BIM is retired."),
    (BM + "DEPLOYMENT_PLAYBOOK.md", "1.1", "§3 authority table: the project-module engineering rows name ABM and APBM and cite ABM_PLAYBOOK and the Director ruling of 2026-12-25 in place of the retired BIM playbook; the rule itself is unchanged (read-only Git inspection for agents, all Git mutations by the Director). §1 and §2 wording follows; Pairs-with updated."),
    (BM + "QA_PLAYBOOK.md", "1.3", "ABM and APBM named in place of the retired BIM in the Purpose line, §5, §19 and the title and first line of §24 (number unchanged); §19 gains one pointer paragraph on two-shot QA executed in one shot."),
    (BM + "TESTING_PLAYBOOK.md", "2.3", "§3.2: one pointer sentence — tests an approved plan already covers are run without asking again, inside one-shot engineering execution and inside Q2."),
]
AMEND_PREFIX = "Amended before merge, same version (one bump per run), under AMENDED-v3 and the Director rulings of 2026-12-25: "
MANIFEST_NEW_ROWS = {
    "ABM_PLAYBOOK": "Application Build Module doctrine: one bounded outcome, frozen contract, mandatory one-shot engineering execution, module package and entry files, factual QAM handoff; shared module mechanics carried from the retired BIM playbook (Appendix A)",
    "APBM_PLAYBOOK": "Application Phase Build Module doctrine: phase map, E1 recon, one-shot execution of each approved phase, effects and stop rules, closeout in one pass",
}
MANIFEST_PURPOSE_EDITS = [("FEAT_PLAYBOOK", "(deltas over BIM mechanics)", "(deltas over ABM mechanics)")]
CHANGELOG_ANCHOR = "| 2026-12-24 | QAM template set v0.4 |"
IDS = "Director rulings 1 to 8 of 2026-12-25; AMENDED-v3"
CHANGELOG_ROWS = [
    ("ABM_PLAYBOOK v1.1", "New doc entering Hub: adopted into the mainstream App Factory from the experimental 10x track. Mandatory one-shot engineering execution stated as the owning rule; Appendix A carries the shared module mechanics of the retired BIM playbook; persona names and versioned file names replaced. The v1.0 original moved to `_ARCHIVE/`"),
    ("APBM_PLAYBOOK v1.1", "New doc entering Hub: adopted into the mainstream App Factory from the experimental 10x track. One-shot execution per approved phase; Git mutations in application repositories are the Director's alone; companion templates replaced by pointers to ABM_PLAYBOOK. The v1.0 original moved to `_ARCHIVE/`"),
    ("BIM_PLAYBOOK retired", "Removed from active doctrine by Director ruling. The final version, 1.1, is preserved at `_ARCHIVE/BIM_PLAYBOOK_v1_1.md`. Backend integration work is authored as an ABM or an APBM phase. Historical BIM campaigns, records and module names are unchanged"),
    ("QAM_PLAYBOOK v1.1 (amended)", "§1 new subsection: two shots, each executed in one shot — what Q1 settles, Q2 in one shot, the QA Lead's one-shot confirmation, conditional repair and retest, the one continuing QA branch, Git authority. ABM and APBM named as mainstream module types; the BIM row folded into theirs. No version change"),
    ("SOFTWARE_FACTORY_PLAYBOOK v1.5 (amended)", "§2.5: module types stated — ABM, APBM and QAM adopted, BIM retired, the 10x Lab reserved for new research; one-shot execution stated as mandatory, with pointers. No version change"),
    ("APP_FACTORY_BLUEPRINT v2.3", "One pointer paragraph on mandatory one-shot execution below the full workflow; fourth workflow reference renamed (previous version archived)"),
    ("ARCHITECT_PLAYBOOK v2.4 (amended)", "§1: the Architect writes the one-shot instruction into every ABM and APBM module; backend integration work is an ABM or an APBM phase. No version change"),
    ("ENGINEER_PLAYBOOK v1.4 (amended)", "§17: one-shot execution of a released ABM or APBM phase; no Git mutation by the Engineer in application repositories. No version change"),
    ("RECON_QUESTIONNAIRE v0.7", "One bullet: recon feeds one-shot execution (previous version archived)"),
    ("RRM_PLAYBOOK v1.1 (amended)", "Module mechanics reference is now ABM_PLAYBOOK; §12 pointer to the Factory-wide one-shot rule; workflow reference renamed. No version change"),
    ("DEPLOYMENT_PLAYBOOK v1.1 (amended)", "§3 project-module engineering rows name ABM and APBM and cite ABM_PLAYBOOK and the Director ruling in place of the retired BIM playbook; the authority rule is unchanged. No version change"),
    ("QA_PLAYBOOK v1.3 (amended)", "ABM and APBM named in place of the retired BIM, including the title of §24; §19 pointer on two-shot QA in one shot. No version change"),
    ("TESTING_PLAYBOOK v2.3 (amended)", "§3.2 one pointer sentence on approved tests inside one-shot execution. No version change"),
    ("FEAT_PLAYBOOK v1.2", "Module mechanics reference is now ABM_PLAYBOOK; backend integration work named as ABM or APBM. No FEAT rule changed (previous version archived)"),
    ("BUG_FIX_PLAYBOOK v1.2", "ABM and APBM named in the scope sentence; identity rule wording. No FIX rule changed (previous version archived)"),
    ("FFM_PLAYBOOK v1.4", "One workflow link renamed. No FFM rule changed (previous version archived)"),
    ("QAM template set v0.4 (amended)", "One-shot rule in both QA entry files, `QAM_ENTRY.md`, `QAM_PREFLIGHT.md`, `QAM_TEST_PLAN.md` and `PARENT_ENTRY_ROUTING.md`; a one-shot confirmation field for the QA Lead in `QAM_APPROVAL.md`; ABM and APBM in place of BIM in the module-type lists. Set version unchanged; QA Lead review pending"),
    ("ABM_APBM_WORKFLOW workflow v1.1", "Renamed from the BIM workflow reference; ABM and APBM named; one-shot steps marked; diagram relabelled. The v1.0 reference and diagram moved to `_ARCHIVE/`"),
    ("10x Lab reset", "Emptied except `.gitkeep`: the two graduated playbooks moved to `_ARCHIVE/` as received, and their canonical versions live in `03_BUILD_METHODOLOGY/`. Reserved for new experimental methodologies and research"),
]
