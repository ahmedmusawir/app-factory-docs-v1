## 6. Protected boundaries that need the Director's explicit authorization

The approved map protects these places. The rulings of 2026-12-25 require changing them. Approving this amendment authorizes each one; declining any one leaves that place as it is.

| # | Protected by | What it protects | What this amendment does | Why it is needed |
|---|---|---|---|---|
| 1 | Map section L row 4; ruling K-11, "10x Lab remains standalone" | The `10x Lab` folder byte-identical; no tier document names a 10x Lab file | Moves both files out, adds `.gitkeep`, and names ABM and APBM in tier documents | Rulings 1 and 3 supersede K-11 in terms |
| 2 | Map section L row 2; ruling K-14 | `DEPLOYMENT_PLAYBOOK.md` lines 31 and 32, and `BIM_PLAYBOOK.md` §6 and §7, byte-identical | Rows DEP-4, DEP-5 and DEP-6 change the module list and the cited source in those two lines. The authority rule itself is unchanged: agents inspect Git read-only, and the Director performs every Git mutation. The BIM playbook moves to `_ARCHIVE/` whole; its §7 rules are carried in `ABM_PLAYBOOK.md` Appendix A.4 | The two lines cite a playbook that Ruling 2 retires |
| 3 | Map section L row 3; ruling K-04 | The four workflow references and their four diagrams byte-identical | One of the four, the BIM workflow, is renamed and edited (section 3). The other three, and the direct-routing lines the same row protects, are not touched | Rulings 1, 2 and 8 name the workflow documents and diagrams |
| 4 | Map section L row 8; `QAM_RISK_REQUIREMENTS.md` line 18 | The standing requirements QAM-SR v1.0 are locked: "Changes to them require a new QA Lead adoption record with a new version" | Row TPL-13 changes one cell of SR-7, "Applies to", from "BIM / FEAT / FIX touching backends" to "ABM / APBM / FEAT / FIX touching backends" | It is the one active mention of BIM inside the locked section. **This needs the QA Lead's adoption record, or the Director's ruling that the one-cell change stands without one.** If neither is given, row TPL-13 is dropped and that cell keeps the word BIM as a known leftover |
| 5 | Map section L row 6, no section renumbered | Section numbers of touched documents | No number changes. Two heading titles change: `SOFTWARE_FACTORY_PLAYBOOK.md` §2.5 (the words in its parenthesis) and `QA_PLAYBOOK.md` §24 | Both titles name BIM as an active module type |
| 6 | Skill rule D22, one version bump per document per run | Version numbers | Eight documents already bumped in this run are changed again at the same version, with a new date and one added Version History row | The earlier versions of this run were pushed but never merged |

**Not changed, on the Director's instruction:** the governing sync skill, the lints and the CI workflow. The skill's own text still describes BIM and the 10x Lab as they were; that is recorded as a parked item for the next skill revision. The frozen map, its wording files, AMENDED-v1 and AMENDED-v2 are not edited.

**For the QA Lead's updated acceptance scope.** These checks of the approved specification will read differently after this amendment: the forbidden-name list (it holds `ABM_PLAYBOOK`, `APBM_PLAYBOOK` and `10x Lab`); "37 live docs" from the lints, which becomes 38; the MANIFEST count, 35 to 36; "No image or asset added" (one diagram is renamed and relabelled); archive count; and the preserved passages of rows 1 to 4 above.

## 7. Choices in this draft, for the Director to confirm or change

1. **Appendix A in `ABM_PLAYBOOK.md`.** `FEAT_PLAYBOOK.md`, `RRM_PLAYBOOK.md` and `DEPLOYMENT_PLAYBOOK.md` cite the BIM playbook for rules every module type shares: the manager file, the locked rules, the standing Engineer doctrine, contracts and seams, anti-patterns and the Definition of Done. Retiring BIM without a new home for them would drop approved doctrine. The draft carries them unchanged into Appendix A and repoints the citations. Two BIM rules are **not** carried, because Ruling 4 supersedes them: "Stop means stop … the next stage begins only on the Coordinator's plain words", and the anti-pattern "Momentum through a stage gate".
2. **Versions of the two adopted playbooks.** They enter as version 1.1. The experimental originals keep their own names and move, byte for byte, from the 10x Lab to `_ARCHIVE/`.
3. **Documents already bumped in this run** keep their version and gain a second Version History row with the same version number (section 5).
4. **APBM companion files.** The APBM original points to a recon template, a folder specification and two `REFERENCES/` snapshots that are not in the Hub. The draft replaces those pointers with `ABM_PLAYBOOK.md` §6, §16 and §17 and the canonical QAM and QA playbooks. An APBM phase therefore uses the ABM module package.
5. **APBM Git wording.** The original allows an "authorized Git owner" and a "delegated local commit". Ruling 7 says agents never commit in application repositories. The draft names the Director in each of those places.
6. **The fourth workflow reference** is renamed `ABM_APBM_WORKFLOW.md`, with its diagram relabelled. Version 1.0 of both is kept in `_ARCHIVE/`.
7. **Example module ID.** `SOFTWARE_FACTORY_PLAYBOOK.md` §2.5 showed `BIM-006-ADK-HARNESS` as an example of the ID format. The draft shows `ABM-001-EXAMPLE-APP`, which is plainly illustrative and names no real module.
8. **The Director walkthrough in Q2.** Ruling 5 lists "One grouped Director walkthrough where required". The approved QAM text already makes that walkthrough part of every QAM (ruling SA-1). To avoid two statements of different strength, the new QAM rule says "the one grouped Director walkthrough (§10)" and points to the existing rule.
9. **Left alone, outside the rulings' scope.** `FFM_PLAYBOOK.md` line 914 says the Engineer "stops at each" approval gate of an FFM. Ruling 4 covers ABM and APBM, so the FFM gates are not changed. `APP_FACTORY_SKILLS_PLAYBOOK.md` keeps "await approval" for operator-driven skills, as the ABM playbook itself says in §7.
10. **Parked items stay parked.** XB-2026-12-24-01 parked the 10x Lab parts of two intake entries. Their target is now in the Hub, but the entries are not reopened here; they go to the next sync.
11. **Template set.** It stays set v0.4, with its labels and its "not reviewed by the QA Lead" status unchanged.

<!--SPLIT-->
## 10. How it lands, after approval only, in one shot

1. One records commit: the approval in this file, its one entry in map section O, the rulings record and the tools.
2. The file moves of section 2, byte for byte, with the archive copies.
3. One commit per document, each after the lints pass, in this order: `ABM_PLAYBOOK`, `APBM_PLAYBOOK`, the retirement of `BIM_PLAYBOOK`, `QAM_PLAYBOOK`, `SOFTWARE_FACTORY_PLAYBOOK`, `APP_FACTORY_BLUEPRINT`, `ARCHITECT_PLAYBOOK`, `ENGINEER_PLAYBOOK`, `RECON_QUESTIONNAIRE`, `RRM_PLAYBOOK`, `DEPLOYMENT_PLAYBOOK`, `QA_PLAYBOOK`, `TESTING_PLAYBOOK`, `FEAT_PLAYBOOK`, `BUG_FIX_PLAYBOOK`, `FFM_PLAYBOOK`; then the template set, then the workflow reference and its diagram. Each carries its MANIFEST row and its CHANGELOG row.
4. One commit that regenerates the MANIFEST's derived fields. It is the new content identity, recorded in `SYNC_HANDOFF.md` section 7 as cycle 2.
5. Verification on the committed tree: the four lints; every committed file equal to the text built from this amendment; archives equal to their originals by Git object; the checks listed in the Director's instruction.
6. One records commit for the handoff, then one push of the same branch. No pull request, no merge.

Commit subjects follow the forms the QA Lead's checker accepts; the QA Lead states them with the updated acceptance scope.

## 11. Entry for map section O, to be written only after approval

It goes directly below the AMENDED-v2 entry. Nothing else in the map changes.

~~~~
- `AMENDED-v3 — <date/time> — Director rulings 1 to 8 of 2026-12-25: ABM, APBM and QAM adopted into the mainstream Factory; BIM retired and archived, its shared mechanics carried into ABM_PLAYBOOK Appendix A; the 10x Lab reset; mandatory one-shot engineering and two-shot QAM stated in their owning playbooks and at the entry points; one continuing QA branch; ruling K-11 and the section L protections named in section 6 superseded to that extent. Exact text: UPDATE_MAP_AMENDED-v3.md — re-approved at Gate 2`
~~~~
