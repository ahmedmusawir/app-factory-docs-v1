#!/usr/bin/env python3
"""gate_q_check.py - read-only Gate Q checker for SYNC_2026-12-24_cyber-pharma-field-learnings.

Version 3 (2026-12-25). Written by the QA Lead from the frozen UPDATE MAP (revision 3) and the
approved AMENDED-v1. Version 1 was written before implementation; version 2 adds the eight
amendment rows, which are copied from the approved amendment file, not from any candidate. Version 3 adds the
four AMENDED-v2 rows (Gate Q cycle 1 repair), copied from the Director-approved draft.
It takes nothing from the implementation: the expected text is built by applying the approved
rows to the BASE documents, and the candidate is compared with that.

It reads Git objects only. It never writes to the repository, the index or the working tree,
and never touches the network. Python 3.9+, standard library only.

  python -B gate_q_check.py --repo <clone> --cand <QA_START_SHA> --content <CONTENT_SHA>

Result words:  PASS  proven by this program
               FAIL  contradicts the frozen map; the lines printed under it are the evidence
               READ  a person must read the lines printed under it and grade them
Exit code: 0 no FAIL, 1 at least one FAIL, 2 the check could not run (BLOCKED).
A PASS here is evidence for the acceptance criteria named beside it. It is not a verdict.
"""
import argparse, csv, hashlib, io, json, re, subprocess, sys

RUN = '_AUDIT/SYNC_2026-12-24_cyber-pharma-field-learnings/'
BASE = 'bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a'
TIERS = ('01_CONSTITUTION/', '02_PIPELINE_AGENTS/', '03_BUILD_METHODOLOGY/', '04_REFERENCE_MANUALS/', '05_DESIGN_SYSTEM/')
BM = '03_BUILD_METHODOLOGY/'
T = BM + '_templates/QAM/'
NEW = BM + 'PROTOTYPING_PLAYBOOK.md'
DOCS = [  # map section C order: path, old version, new version, history table newest first
 ('04_REFERENCE_MANUALS/STRIPE_SUBSCRIPTIONS_PLAYBOOK.md', '1.2', '1.3', False),
 (BM + 'DEPLOYMENT_PLAYBOOK.md', '1.0', '1.1', False),
 (BM + 'RRM_PLAYBOOK.md', '1.0', '1.1', False),
 (BM + 'QAM_PLAYBOOK.md', '1.0', '1.1', False),
 ('04_REFERENCE_MANUALS/DATABASE_MANUAL.md', '1.2', '1.3', False),
 ('04_REFERENCE_MANUALS/STATE_MANAGEMENT_MANUAL.md', '1.3', '1.4', False),
 ('05_DESIGN_SYSTEM/UI_UX_BUILDING_MANUAL.md', '1.5', '1.6', True),
 ('04_REFERENCE_MANUALS/AUTH_MANUAL.md', '1.5', '1.6', False),
 (BM + 'QA_PLAYBOOK.md', '1.2', '1.3', False),
 ('02_PIPELINE_AGENTS/ARCHITECT_PLAYBOOK.md', '2.3', '2.4', True),
 ('02_PIPELINE_AGENTS/ENGINEER_PLAYBOOK.md', '1.3', '1.4', True),
 ('01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md', '1.4', '1.5', True),
 (BM + 'TESTING_PLAYBOOK.md', '2.2', '2.3', False)]
NOTE_ORDER = ['QAM_ENTRY.md', 'QAM_STATE.md', 'QAM_PREFLIGHT.md', 'QAM_RISK_REQUIREMENTS.md', 'QAM_TEST_PLAN.md', 'QAM_APPROVAL.md',
 'FINDINGS.md', 'QAM_CERTIFICATION.md', 'QAM_CLEANUP_REPORT.md', 'QAM_MANIFEST.md', 'QAM_EXECUTION_REPORT.md', 'QAM_PACKAGING.md', 'HANDOFFS/ENGINEERING_HANDOFF.md']
NEWTPL = [T + 'REGRESSION/REGRESSION_%s.md' % x for x in ('PLAN', 'MATRIX', 'RESULTS')]
SESSIONS = ['session_2026-07-07.md', 'session_2026-07-08.md', 'session_2026-07-12.md', 'session_2026-08-05.md', 'session_2026-08-10.md', 'session_2026-09-26.md']
OLD_LABEL = 'TEMPLATE SET v0.3 — QA LEAD ACCEPTED WITH EXACT AMENDMENTS (Fable, 2026-10-14); AMENDMENTS ARCHITECT-VERIFIED; INSTALLATION REQUIRES THE APPROVED DOCSET SYNC.'
MAN_ROW = '| PROTOTYPING_PLAYBOOK | 1.0 | %s | Active | Prototypes: one question answered with evidence before a module is built — contract, independent expectations, data release gate, dispositions, carry-forward | ARCHITECT_PLAYBOOK, ENGINEER_PLAYBOOK, QA_PLAYBOOK, QAM_PLAYBOOK, SOFTWARE_FACTORY_PLAYBOOK, TESTING_PLAYBOOK |'
MAN_PURPOSE = 'Mandatory module QAM with its regression component; the _templates/QAM set (v0.4)'
# AMENDED-v1, approved by the Director on 2026-12-24: row, file, operation, old text, new text.
AMENDED = [('AM1-a1',
  '03_BUILD_METHODOLOGY/_templates/QAM/QAM_ENTRY.md',
  'replace',
  "`FILE_INDEX.json`, the receipts table). **Executor-recorded parts of other seats' files:**",
  '`FILE_INDEX.json`, the receipts table), the drafts of `REGRESSION/REGRESSION_PLAN.md` and `REGRESSION/REGRESSION_MATRIX.md`, the Status and Evidence reference cells of '
  "`REGRESSION/REGRESSION_MATRIX.md`, `REGRESSION/REGRESSION_RESULTS.md` §1–§9. **Executor-recorded parts of other seats' files:**"),
 ('AM1-a2',
  '03_BUILD_METHODOLOGY/_templates/QAM/QAM_ENTRY.md',
  'replace',
  '`QAM_CERTIFICATION.md`, §1 of `QAM_RISK_REQUIREMENTS.md`',
  '`QAM_CERTIFICATION.md`, amendments and approval of `REGRESSION/REGRESSION_PLAN.md`, the Disposition cells of `REGRESSION/REGRESSION_MATRIX.md`, `REGRESSION/REGRESSION_RESULTS.md` §10, §1 of '
  '`QAM_RISK_REQUIREMENTS.md`'),
 ('AM1-b1',
  '03_BUILD_METHODOLOGY/_templates/QAM/QAM_ENTRY.md',
  'replace',
  'release references in `QAM_APPROVAL.md` §3/§4;',
  'the Q2 release reference in `QAM_APPROVAL.md` §3; the commit receipt for the repaired candidate in `QAM_APPROVAL.md` §4;'),
 ('AM1-b2',
  '03_BUILD_METHODOLOGY/_templates/QAM/QAM_ENTRY.md',
  'replace',
  '`QAM_APPROVAL.md` decisions, dispositions in `FINDINGS.md` §2,',
  '`QAM_APPROVAL.md` decisions, including the Q4 dispatch in §4, dispositions in `FINDINGS.md` §2,'),
 ('AM1-b3',
  '03_BUILD_METHODOLOGY/_templates/QAM/QAM_APPROVAL.md',
  'replace',
  '**Owners: §1, §2 and the QA Lead columns of §4 — QA Lead only (the decision); §3 and the Director columns of §4 — Director (release references).**',
  '**Owners: §1, §2 and the QA Lead columns of §4, including the Q4 dispatch — QA Lead only (the decision); §3 — Director (the Q2 release reference); the repaired-candidate column of §4 — Director '
  '(the commit receipt).**'),
 ('AM1-b4',
  '03_BUILD_METHODOLOGY/_templates/QAM/QAM_APPROVAL.md',
  'replace',
  'the decision belongs to the QA Lead and the release to the Director.',
  'the decision belongs to the QA Lead and the Q2 release to the Director.'),
 ('AM1-c',
  '03_BUILD_METHODOLOGY/_templates/QAM/QAM_APPROVAL.md',
  'insert',
  '| Plan identity: `QAM_TEST_PLAN.md` SHA-256 after amendments | NOT RECORDED |',
  '| Regression plan identity: `REGRESSION/REGRESSION_PLAN.md` SHA-256 after amendments | NOT RECORDED |'),
 ('AM1-d',
  '03_BUILD_METHODOLOGY/QA_PLAYBOOK.md',
  'replace',
  'IDs: IN-2026-12-24-016, -019, -072, -082, -094, -099, -106, -111 |',
  'IDs: IN-2026-12-24-016, -017, -019, -048, -072, -082, -084, -094, -099, -106, -111 |')]
AM_ENTRY = "- `AMENDED-v1 — "
# AMENDED-v2, the Gate Q cycle 1 repair: row, file, old text, new text. Each replaces its old text once.
AMENDED2 = [('AM2-F01', '03_BUILD_METHODOLOGY/_templates/QAM/QAM_TEST_PLAN.md', 'in `<<one session / n sessions>>`, planned for', 'in one grouped session, planned for'),
 ('AM2-F02a',
  '03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md',
  'If a privacy scan is required, authorize that limited read separately.',
  'If a privacy scan is required, authorize that limited read separately. That authorization is written by the Director and bound to the file by SHA-256, and the scan program checks it and the '
  "file's hash before it reads, and refuses otherwise."),
 ('AM2-F02b',
  '03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md',
  'The refusal is demonstrated on stand-ins.',
  'The refusal is demonstrated on stand-ins. The scan in step 3 is the one exception: it runs before the release exists and checks its own authorization instead.'),
 ('AM2-F03',
  '03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md',
  'Certification still waits for the commit and the check.',
  'Certification still waits for the commit and the check. Under such a ruling, until the commit exists, "bound candidate", "bound commit" and "bound commits" in this playbook and its templates mean '
  'the content manifest, and a check against them is a check that the files match the manifest.')]
AM2_ENTRY = "- `AMENDED-v2 — "
FROZEN = {'GATE1_APPROVAL_AND_RULINGS_2026-12-24.md': '02bd26ceb036b064d3c361b59b4b02acf3044b63a16edcb24aeed1244bad70d0',
 'GATE2_CONDITIONAL_APPROVAL_2026-12-24.md': '8999f8320c3b378dec5323bcc7f77122807953b5c4c16bc1af08afdf47b13997',
 'GATE2_FINAL_APPROVAL_2026-12-24.md': '9a2d896789e83baec51354e657eb4f40909404785f987b1b66d3783d53841067',
 'GATE2_FINAL_MAP_IDENTITY.md': '90c852fe6e142fd0056a64ec7077f2661010d3257347a884527712b8b51c9722',
 'GATE2_POLICY_RULINGS_2026-12-24.md': '82fac4f586420dd6efe61486d1718a66b2e32b6b934d8e24f56a264f4219943a',
 'INTAKE_ENTRIES.json': '58fdc2fc5a628568f7d4ba53763e9682873b0dfe65ca4e73ec508a5f79871c63',
 'INTAKE_SNAPSHOT/CAMPAIGN_JOURNAL_APBM007A_QA_LAB_2026-12-24.md': '3e81bd1de749c4989868638e04b47d5a143d3a8a6e37d7f01b2cebe4eda3c9da',
 'INTAKE_SNAPSHOT/CYBER_PHARMA_P7_APBM007A_DOCTRINE_JOURNAL.md': '1f7369ed406be7c931b656940423f130ebd0361d678b2deae116ee49cbde69f8',
 'INTAKE_SNAPSHOT/CYPH_ABM007_FINAL_QA_DOCTRINE_JOURNAL.md': '9cd01ae5c270024edf45d523f52672384bcac15e584e1b60cc34dc82e1915550',
 'INTAKE_SNAPSHOT/CYPH_APBM007B_QA_DOCTRINE_JOURNAL.md': '26f1af4651c332a99c22e5e2b75370a53f35103325895465d85390f9bad8369c',
 'INTAKE_SNAPSHOT/CYPH_P7_PROTOTYPES_QA_DOCTRINE_JOURNAL.md': '8e22b7b1bf1b9d9415cd24bb8c8808f700c398ab85640cc9cc89b3a128160ceb',
 'INTAKE_SNAPSHOT/PROTOTYPING_PLAYBOOK (1).md': 'e3cfea6495c0f2e230ffb9378e7724702dc1f7417fe8986b04ac9d44fb3e327e',
 'INTAKE_SNAPSHOT/PROTOTYPING_PLAYBOOK.md': '56e21ae2a502627943e9f11e9f3f77dee2e4a3606a09710d7ac2b7bf5d22b07b',
 'INTAKE_SNAPSHOT/QA_CAMPAIGN_JOURNAL_ABM007_FINAL.md': '4aa14f2684437f126ad769d3c682ccef5ecac5ae14b8f95efc772d6cb203507d',
 'INTAKE_SNAPSHOT/QA_CAMPAIGN_JOURNAL_APBM007B.md': 'fd7f644da682d4a398ac2f5da21fae7319401cbf204f24bc1fe0f7646a55e350',
 'INTAKE_SNAPSHOT/QA_CAMPAIGN_JOURNAL_PROTOTYPES_P7.md': 'e43e3a62cf2ea5f88c33efd7c32b04e60c3ddc5e7f17be4a2a21e5f15be1802a',
 'PROPAGATION.tsv': '41e6d19ea8ca42b8036e1b30794a36ddc43a994bf5514856703043103a3370d9',
 'PROPOSED_CONTENT/03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md': '4ca1218977721f4e73441393e521b0c6abed9b3b6a4a7ddc42f9d3901245f09f',
 'PROPOSED_CONTENT/03_BUILD_METHODOLOGY/_templates/QAM/REGRESSION/REGRESSION_MATRIX.md': '439ec7801d844b59e910b3b7e1addc5efb22baaeee663c55f45919dee331fde1',
 'PROPOSED_CONTENT/03_BUILD_METHODOLOGY/_templates/QAM/REGRESSION/REGRESSION_PLAN.md': '2911736bf5eadb54221d0e801d9bf2497691c4d13eed0b9bc4ff802a22142ff2',
 'PROPOSED_CONTENT/03_BUILD_METHODOLOGY/_templates/QAM/REGRESSION/REGRESSION_RESULTS.md': '0618aa58b4e0fee67c5724ef9eaa62973bf7bca0113879502a3c2b676efd11e1',
 'SEARCH_QUERIES.json': '21d8bf1cc0f51b0004933eccdafcff3ed32e86b72be04b0fd6e0785838690dd3',
 'UPDATE_MAP.md': 'df340d6840acc09aa7e35da7497037c03b84aed2cefd6faa3691d5cad2f2f991',
 'UPDATE_MAP_WORDING/ALT_NOT_PROPOSED_HANDOFF_PACKAGE_PLAYBOOK.md': '6d04dc76cdd16b1e868f2fc12312ceb20e4f531ccf0e92286a35e90d38b5ca8a',
 'UPDATE_MAP_WORDING/C_ARCHITECT_PLAYBOOK.md': 'fada5c9ce5b0207567dcc0b7d5b8ca4ef3f77de3fd42bde61f43e462ca80b277',
 'UPDATE_MAP_WORDING/C_AUTH_MANUAL.md': '0339ea12d4feca6258b37a87e779cfe5baefc038d512601806c19e4714c3666b',
 'UPDATE_MAP_WORDING/C_DATABASE_MANUAL.md': 'e929bf0812f377eb587dba7c6eba61b055e21e4d280bd24c8d746caac29648af',
 'UPDATE_MAP_WORDING/C_DEPLOYMENT_PLAYBOOK.md': '9a7f88809edf12a24aa2ba097a045c7acfa40542c1c4e800e678f3808e6d8a47',
 'UPDATE_MAP_WORDING/C_ENGINEER_PLAYBOOK.md': '8b290532ec3d27bd80cf63e01ddcbdad0a81ae678ae1b09eec1f14acda95b747',
 'UPDATE_MAP_WORDING/C_QAM_PLAYBOOK.md': 'a24fe6e14884b41106d5b817388f650dc7af963f671e0d1d26e40003d04c7f76',
 'UPDATE_MAP_WORDING/C_QAM_TEMPLATES.md': '88fbbe15247a39e8bc598399cfdfcd117f0eb6a7dbbfedc7eba65d7e7a368a4b',
 'UPDATE_MAP_WORDING/C_QA_PLAYBOOK.md': '37673bf9949072eea55ed95bcc4b1e06dd56e349a5fab953672732b3b763a02d',
 'UPDATE_MAP_WORDING/C_REGRESSION.md': 'a85431bda89fe93f4e26fcf9a4ed0523bc816c1992b3c53943f0584d7c3ff6e1',
 'UPDATE_MAP_WORDING/C_RRM_PLAYBOOK.md': '4cb2f6d14c140f914eb03fa2b4affdf313bdfffd31ff0280a0733dc0b2c23b38',
 'UPDATE_MAP_WORDING/C_SOFTWARE_FACTORY_PLAYBOOK.md': '640bfa1363a982617a30ffc27955bab89b7826dffb111fda87600d59f27a1abb',
 'UPDATE_MAP_WORDING/C_STATE_MANAGEMENT_MANUAL.md': '140a4ebd93101bf418bc843e1b6923d391325df4f90f79e383a08f847aa1e76f',
 'UPDATE_MAP_WORDING/C_STRIPE_SUBSCRIPTIONS_PLAYBOOK.md': '2cd843de764e0f08ba9f7ed6451750e21a3139236e3f95c52176e0140620e300',
 'UPDATE_MAP_WORDING/C_TESTING_PLAYBOOK.md': '33899e71badd5e535b81da5401d1bb88b891dc3167afd87085b5380c7b50a98d',
 'UPDATE_MAP_WORDING/C_UI_UX_BUILDING_MANUAL.md': '0d0a06699551ad92e4a6958106578eba334eeebbba5d809ce50c101aeb892d07',
 'UPDATE_MAP_WORDING/D_PROTOTYPING_PLAYBOOK.md': 'ab9cf0e111650025a400a2e315facede827253962a94f84fba33242a44478e7b',
 'UPDATE_MAP_WORDING/D_PROTOTYPING_PLAYBOOK_SOURCES_GENERATED.md': '7e7f74e590fe70841e10a6407e2ef4fab2ff7a4986c87d2a2b10309c19fad4f7',
 'UPDATE_MAP_WORDING/Q_SCOPE_AMENDMENT_01.md': 'd950fb064b65d9f7db751a09f4d08df22be8dce4a0100faef881628784963186'}
# (path, [(line at BASE, operation, [rows], text that line must contain)]) - read from the approved wording files.
PLACE = [('03_BUILD_METHODOLOGY/QAM_PLAYBOOK.md',
  [(47, 'after', ['QAM-01', 'QAM-02'], 'ought to become after building it.'),
   (57, 'after', ['QAM-03'], 'Plan amendments alone cannot modify a contract.'),
   (76, 'row', ['QAM-R1'], 'AC_EVIDENCE_MATRIX.md'),
   (99, 'after', ['QAM-04'], 'containing missing operating rules.'),
   (118, 'repl', ['QAM-05'], 'clearly labeled as a claim for independent QA.'),
   (139, 'after', ['QAM-06', 'QAM-07'], 'never choose one by habit.'),
   (141, 'after', ['QAM-08', 'QAM-09', 'QAM-R2'], 'Identify what cannot yet be tested.'),
   (151, 'after', ['QAM-10'], 'separate Architect/Director authority.'),
   (153, 'after', ['QAM-11'], 'evidence/closeout commit.'),
   (157, 'after', ['QAM-12'], 'for every future module.'),
   (159, 'after', ['QAM-13'], 'from passing vacuously.'),
   (161, 'sub', ['QAM-15b'], "unless the plan's stop conditions require otherwise."),
   (163, 'after', ['QAM-R3'], 'No self-certification.'),
   (165, 'after', ['QAM-S1', 'QAM-14'], 'Count those touches accurately.'),
   (182, 'after', ['QAM-15'], 'silently repeating the campaign.'),
   (186, 'after', ['QAM-16'], 'without the governing disposition.'),
   (188, 'after', ['QAM-17', 'QAM-R4'], 'Preserve all prior attempts.'),
   (190, 'app', ['QAM-17#1'], 'proved by that pilot.'),
   (202, 'after', ['QAM-19'], 'cleanup before use.'),
   (210, 'after', ['QAM-20'], "another seat's summary."),
   (220, 'after', ['QAM-21'], 'require their own authority.'),
   (222, 'after', ['QAM-22', 'QAM-R5'], 'remain separate claims.'),
   (224, 'after', ['QAM-23'], 'authorized when required.'),
   (247, 'after', ['QAM-24'], 'suppress an access problem.'),
   (255, 'app', ['QAM-R6'], 'ad hoc QA package.')]),
 ('03_BUILD_METHODOLOGY/DEPLOYMENT_PLAYBOOK.md', [(38, 'repl', ['DEP-02'], 'Doctrine Hub synchronization'), (63, 'after', ['DEP-01'], 'its operator and its evidence.')]),
 ('03_BUILD_METHODOLOGY/RRM_PLAYBOOK.md',
  [(87, 'after', ['RRM-01'], 'preserved separately.'),
   (97, 'app', ['RRM-06'], 'resuming the same model instance.'),
   (105, 'after', ['RRM-02'], 'the QA Lead authorizes it.'),
   (107, 'app', ['RRM-03'], 'proved by that pilot.'),
   (107, 'after', ['RRM-04'], ''),
   (113, 'app', ['RRM-05'], 'buried in cleanup or closeout.')]),
 ('03_BUILD_METHODOLOGY/QA_PLAYBOOK.md',
  [(229, 'after', ['QA-01'], 'owns the release decision'),
   (357, 'after', ['QA-02'], 'only proves a symptom'),
   (663, 'after', ['QA-03'], 'are unavailable.'),
   (769, 'after', ['QA-04'], 'actual deployed revision'),
   (972, 'after', ['QA-05'], 'evidence quality.'),
   (1166, 'after', ['QA-07'], 'Not merely larger.'),
   (1488, 'after', ['QA-06'], 'until disproven.')]),
 ('03_BUILD_METHODOLOGY/TESTING_PLAYBOOK.md', [(621, 'after', ['TEST-01', 'TEST-02'], 'weak by design')]),
 ('02_PIPELINE_AGENTS/ENGINEER_PLAYBOOK.md', [(1385, 'after', ['ENG-01', 'ENG-02', 'ENG-03'], 'DEPLOYMENT_PLAYBOOK §3).')]),
 ('02_PIPELINE_AGENTS/ARCHITECT_PLAYBOOK.md', [(56, 'after', ['ARCH-01', 'ARCH-02', 'ARCH-03'], '**Handoff Prep**')]),
 ('01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md',
  [(185, 'after', ['SFP-02'], 'Recon precedes everything'), (208, 'after', ['SFP-03'], 'Gate Q is mandatory'), (212, 'after', ['SFP-01'], 'closeout identities separately')]),
 ('04_REFERENCE_MANUALS/STRIPE_SUBSCRIPTIONS_PLAYBOOK.md', [(429, 'after', ['STRIPE-01'], 'always-on infrastructure'), (435, 'after', ['STRIPE-02R'], 'subscription and API manuals refer to it.')]),
 ('04_REFERENCE_MANUALS/DATABASE_MANUAL.md', [(936, 'after', ['DB-01'], '```')]),
 ('04_REFERENCE_MANUALS/STATE_MANAGEMENT_MANUAL.md', [(1090, 'after', ['STATE-01'], '```')]),
 ('04_REFERENCE_MANUALS/AUTH_MANUAL.md', [(1166, 'after', ['AUTH-01'], 'CSRF tokens')]),
 ('05_DESIGN_SYSTEM/UI_UX_BUILDING_MANUAL.md', [(1800, 'before', ['UIUX-01'], '**End of Manual**')]),
 ('03_BUILD_METHODOLOGY/_templates/QAM/README.md',
  [(4, 'sub', ['TPL-R1'], 'Template set **v0.3**. Governing playbook: **QAM_PLAYBOOK v1.0**. QA behavior was accepted'),
   (5, 'row', ['TPL-R2'], 'installation verification.'),
   (41, 'row', ['TPL-12a'], 'QAM_EXECUTION_REPORT.md'),
   (95, 'sub', ['TPL-14c'], 'approves the retest scope → Director releases (RELEASED FOR Q4)')]),
 ('03_BUILD_METHODOLOGY/_templates/QAM/QAM_ENTRY.md',
  [(72, 'sub', ['TPL-14a'], "| Director | Report that the QA Lead's Q4 scope approval exists (`QAM_APPROVAL.md` §4) and the Director's release is missing. Do not start Q4. |"),
   (73, 'sub', ['TPL-14b'], "; the Director's release reference.")]),
 ('03_BUILD_METHODOLOGY/_templates/QAM/QAM_STATE.md',
  [(51, 'sub', ['TPL-14i'], '| | Director | → `RETEST SCOPE APPROVED — NOT RELEASED` → `RELEASED FOR Q4` | repaired candidate `<<…>>`; Q4 scope approval + release |')]),
 ('03_BUILD_METHODOLOGY/_templates/QAM/QAM_PREFLIGHT.md', [(5, 'after0', ['TPL-01c'], 'Results file'), (9, 'before0', ['TPL-01a+TPL-01b'], '## Section 1')]),
 ('03_BUILD_METHODOLOGY/_templates/QAM/QAM_RISK_REQUIREMENTS.md', [(71, 'after0', ['TPL-02a', 'TPL-02b'], 'Cost-bearing calls')]),
 ('03_BUILD_METHODOLOGY/_templates/QAM/QAM_TEST_PLAN.md',
  [(26, 'after0', ['TPL-03b', 'TPL-03c', 'TPL-03d'], 'T-01'), (33, 'after0', ['TPL-12b'], 'Regression suite'), (47, 'repl', ['TPL-13'], 'STOP-*'), (65, 'after0', ['TPL-03a', 'TPL-11a'], '| none')]),
 ('03_BUILD_METHODOLOGY/_templates/QAM/QAM_APPROVAL.md',
  [(16, 'after0', ['TPL-04a'], 'Transcribed by'),
   (42, 'sub', ['TPL-14d'], '| Director release for Q4 (reference, date) |'),
   (46, 'sub', ['TPL-14e'], "the QA Lead's retest-scope approval and the Director's release (`QAM_ENTRY.md` §5)."),
   (46, 'after0', ['TPL-04b'], '')]),
 ('03_BUILD_METHODOLOGY/_templates/QAM/FINDINGS.md',
  [(7, 'three', ['TPL-05b'], '| ID |'),
   (11, 'after0', ['TPL-05c'], 'STOP-CONTRACT'),
   (19, 'subs', ['TPL-05a'], 'F-01'),
   (42, 'sub', ['TPL-14h'], '| Q4 release — state `RELEASED FOR Q4` | Director |')]),
 ('03_BUILD_METHODOLOGY/_templates/QAM/QAM_CERTIFICATION.md', [(33, 'after0', ['TPL-06'], 'Known risk accepted'), (33, 'after0', ['TPL-12d'], '')]),
 ('03_BUILD_METHODOLOGY/_templates/QAM/QAM_CLEANUP_REPORT.md', [(43, 'row', ['TPL-07a', 'TPL-07b'], 'Disposable generated debris')]),
 ('03_BUILD_METHODOLOGY/_templates/QAM/QAM_MANIFEST.md', [(41, 'row', ['TPL-08'], 'CLAIM')]),
 ('03_BUILD_METHODOLOGY/_templates/QAM/QAM_EXECUTION_REPORT.md',
  [(15, 'sub', ['TPL-14f'], '| Director release present (`QAM_APPROVAL.md` §3; for Q4: §4) |'),
   (17, 'sub', ['TPL-14g'], '; Director Q4 release present |'),
   (47, 'after0', ['TPL-11b'], 'sign-in counts'),
   (76, 'row', ['TPL-10a', 'TPL-10b', 'TPL-12c'], 'Director touches by purpose')]),
 ('03_BUILD_METHODOLOGY/_templates/QAM/QAM_PACKAGING.md', [(30, 'row', ['TPL-12f'], 'AC_EVIDENCE_MATRIX.md')]),
 ('03_BUILD_METHODOLOGY/_templates/QAM/HANDOFFS/ENGINEERING_HANDOFF.md',
  [(13, 'after0', ['TPL-09a'], 'Every AC in the frozen contract'), (19, 'after0', ['TPL-12e'], '```'), (31, 'after0', ['TPL-09b'], 'Architect / QA Lead / Director')])]
PRESERVE = [  # map section L: path, lines at BASE
 (BM + 'QAM_PLAYBOOK.md', [188, 198, 222] + list(range(173, 181))),
 (BM + 'DEPLOYMENT_PLAYBOOK.md', list(range(31, 38)) + [63]),
 (BM + 'RRM_PLAYBOOK.md', [53, 85, 87, 103, 113]),
 (BM + 'QA_PLAYBOOK.md', list(range(626, 664))),
 ('02_PIPELINE_AGENTS/ENGINEER_PLAYBOOK.md', [116]),
 ('01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md', [207]),
 (T + 'QAM_RISK_REQUIREMENTS.md', [26]), (T + 'QAM_PREFLIGHT.md', [49]), (T + 'QAM_ENTRY.md', [37, 52]),
 (T + 'README.md', [57]), (T + 'AUTOMATION/README.md', [7]), (T + 'FINDINGS.md', [38])]
FORBID = r'APBM_PLAYBOOK|ABM_PLAYBOOK|10x Lab|PROMPT ENGINEERING MANUAL|One-Walk'
PERSONA = r'\b(Friday|Tony|Cody|Claudy|Jarvis|Coach|Frank|Heather)\b'

out, fails = [], 0
def rep(word, acs, title, lines=()):
    global fails
    fails += word == 'FAIL'
    print('[%s] %s  %s' % (word, title, acs))
    lines = list(lines)
    for x in lines[:80]: print('        ' + str(x)[:900])
    if len(lines) > 80: print('        ... %d more' % (len(lines) - 80))
def check(acs, title, bad, good=''):
    rep('FAIL' if bad else 'PASS', acs, title, bad or ([good] if good else []))
def blocked(msg):
    print('[BLOCKED] ' + msg); sys.exit(2)

class Repo:
    def __init__(s, path):
        s.p = path
        s.c = subprocess.Popen(['git', '-C', path, 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    def git(s, *a):
        r = subprocess.run(['git', '-C', s.p, '-c', 'core.quotepath=false', '--no-optional-locks'] + list(a), capture_output=True)
        if r.returncode: raise RuntimeError(r.stderr.decode('utf-8', 'replace').strip())
        return r.stdout.decode('utf-8')
    def raw(s, ref, path):
        s.c.stdin.write(('%s:%s\n' % (ref, path)).encode('utf-8')); s.c.stdin.flush()
        h = s.c.stdout.readline().split()
        if h[-1] == b'missing': return None
        d = s.c.stdout.read(int(h[-1])); s.c.stdout.read(1)
        return d
    def text(s, ref, path):
        d = s.raw(ref, path)
        return None if d is None else d.decode('utf-8', 'replace').replace('\r\n', '\n')
    def tree(s, ref):
        r = {}
        for l in s.git('ls-tree', '-r', '--full-tree', ref).split('\n'):
            if l:
                a, p = l.split('\t', 1); r[p] = a.split()[2]
        return r

def blocks(run_text):
    b = {}
    for f in sorted(x for x in FROZEN if x.startswith('UPDATE_MAP_WORDING/') and 'ALT_NOT' not in x):
        cur = buf = None
        for ln in run_text(f).split('\n'):
            h = re.match(r'^#{2,4} Row ([A-Z]+-[A-Z0-9]+[a-z]?)\b', ln)
            if h and buf is None: cur = h.group(1)
            elif re.match(r'^#{1,3} ', ln) and buf is None and not h:
                cur = 'STRIPE-02R' if ln.startswith('## Engineer review') and 'STRIPE' in f else None
            if ln == '<<<BEGIN': buf = []; continue
            if ln == 'END>>>': b.setdefault(cur, []).append('\n'.join(buf)); buf = None; continue
            if buf is not None: buf.append(ln)
    return b

def build(base, B, run_text, date):
    """Expected candidate text for every approved document and template, from BASE plus the approved rows."""
    E, bad = {}, []
    def get(r):
        r, _, i = r.partition('#'); return B[r][int(i or 0)].replace('<EXECUTION-DATE>', date)
    for f, ops in PLACE:
        L = base(f).split('\n'); aft, bef = {}, {}
        for n, op, rows, anc in ops:
            cur = L[n - 1]
            if anc and anc not in cur: bad.append('anchor not found: %s:%d %s' % (f, n, rows))
            if op == 'after': aft.setdefault(n, []).extend('\n' + get(r) for r in rows)
            elif op in ('after0', 'row'): aft.setdefault(n, []).extend(get(r) for r in rows)
            elif op == 'repl': L[n - 1] = get(rows[0])
            elif op in ('sub', 'subs'): L[n - 1] = cur.replace(anc, get(rows[0]))
            elif op == 'three': L[n - 1:n + 2] = get(rows[0]).split('\n')
            elif op == 'app': L[n - 1] = cur + get(rows[0])
            elif op == 'before': bef.setdefault(n, []).append(get(rows[0]) + '\n')
            elif op == 'before0':
                a, c = rows[0].split('+'); a, c = get(a), get(c); k = a.index('\n\nIf an item the Director')
                bef.setdefault(n, []).append(a[:k] + '\n' + c + a[k:])
        o = []
        for i, x in enumerate(L, 1): o += bef.get(i, []) + [x] + aft.get(i, [])
        E[f] = '\n'.join(o)
    for f in TPL_BASE: E[f] = E.get(f, base(f)).replace(OLD_LABEL, get('TPL-R4'))
    for i, f in enumerate(NOTE_ORDER):
        L = E[T + f].split('\n'); L[2] += ' ' + get('TPL-R5#%d' % i); E[T + f] = '\n'.join(L)
    for f in [NEW] + NEWTPL: E[f] = run_text('PROPOSED_CONTENT/' + f).replace('<EXECUTION-DATE>', date)
    for f, old, new, first in DOCS:
        name = f.split('/')[-1]; L = E[f].split('\n')
        rows = re.findall(r'\| ' + re.escape(new) + r' \| <EXECUTION-DATE> \|.*?\|(?=`?\n)', run_text('UPDATE_MAP_WORDING/C_' + name))
        h = [i for i, x in enumerate(L[:8]) if '**Version:** ' + old + ' ·' in x][0]
        L[h] = re.sub(r'(\*\*Date:\*\* )\d{4}-\d\d-\d\d', r'\g<1>' + date, L[h].replace('**Version:** ' + old, '**Version:** ' + new))
        if name == 'QAM_PLAYBOOK.md':
            L[7] = L[7].replace("accepted by the QA Lead (ACCEPT WITH EXACT AMENDMENTS, 2026-10-14) with standing requirements QAM-SR v1.0; set version recorded in its `README.md`.",
              "set v0.3 accepted by the QA Lead (ACCEPT WITH EXACT AMENDMENTS, 2026-10-14) with standing requirements QAM-SR v1.0; set v0.4 additions approved by the Director (2026-12-24) and not yet reviewed by the QA Lead; set version and review status recorded in its `README.md`.")
        r = [i for i, x in enumerate(L) if re.match(r'\| \**' + re.escape(old) + r'\** \|', x)][-1]
        L.insert(r if first else r + 1, rows[-1].replace('<EXECUTION-DATE>', date)); E[f] = '\n'.join(L)
    for n, f, op, old, new in AMENDED:
        if E[f].count(old) != 1: bad.append('amendment row %s: old text found %d times in %s' % (n, E[f].count(old), f)); continue
        E[f] = E[f].replace(old, old + '\n' + new if op == 'insert' else new)
    for n, f, old, new in AMENDED2:
        if E[f].count(old) != 1: bad.append('amendment row %s: old text found %d times in %s' % (n, E[f].count(old), f)); continue
        E[f] = E[f].replace(old, new)
    return E, bad

def ids(s):
    s = s.replace('IN-2026-12-24-', '-'); s = re.sub(r'20\d\d-\d\d-\d\d', '', s); r = set()
    for a, b in re.findall(r'(?<![\w.])-(\d{3})\b(?:`?\s*(?:…|\.\.\.?|to|–)\s*`?-(\d{3})\b)?', s):
        r |= {'%03d' % i for i in range(int(a), int(b or a) + 1)}
    return r

def deps(names, L):
    out = set()
    for l in L[:9]:
        if 'Pairs with' in l: out |= {n for n in names if re.search(r'(?<![A-Z_])' + n + r'(?![A-Z_])', l.split('Pairs with')[1])}
    return out

def main():
    global TPL_BASE
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', required=True); ap.add_argument('--cand', required=True)
    ap.add_argument('--content', help='CONTENT_SHA from SYNC_HANDOFF section 0')
    a = ap.parse_args()
    if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8')
    g = Repo(a.repo)
    try: cand = g.git('rev-parse', a.cand + '^{commit}').strip(); g.git('rev-parse', BASE + '^{commit}')
    except RuntimeError as e: blocked(str(e))
    print('BASE_SHA  ' + BASE + '\nCANDIDATE ' + cand)
    bt, ct = g.tree(BASE), g.tree(cand)
    rt = lambda f: g.text(cand, RUN + f)

    # 1. authority present and unchanged
    miss = [f for f in FROZEN if RUN + f not in ct]
    if miss: blocked('frozen map package is not complete at the candidate: ' + ', '.join(miss[:8]))
    chg = [f for f, h in FROZEN.items() if hashlib.sha256(g.raw(cand, RUN + f)).hexdigest() != h]
    snap = [f for f in chg if f.startswith('INTAKE_SNAPSHOT/')]
    check('(AC50)', 'Intake snapshot: ten files carry the received bytes', snap)
    other = [f for f in chg if f not in snap]
    if [f for f in other if f != 'UPDATE_MAP.md']: blocked('frozen wording changed after Gate 2: ' + ', '.join(other))
    mp = rt('UPDATE_MAP.md').split('\n'); ent = [x for x in mp if x.startswith(AM_ENTRY)]; ent2 = [i for i, x in enumerate(mp) if x.startswith(AM2_ENTRY)]
    back = '\n'.join('- Amendments: none.' if x.startswith(AM_ENTRY) else x for x in mp if not x.startswith(AM2_ENTRY))
    okmap = len(ent) == 1 and len(ent2) == 1 and mp[ent2[0] - 1].startswith(AM_ENTRY) and hashlib.sha256(back.encode('utf-8')).hexdigest() == FROZEN['UPDATE_MAP.md'] and 'UPDATE_MAP_AMENDED-v1.md' in ent[0] and 'UPDATE_MAP_AMENDED-v2.md' in mp[ent2[0]]
    check('(AC49)', 'Frozen map package byte-identical (%d files); UPDATE_MAP.md differs only by the AMENDED-v1 and AMENDED-v2 entries in section O' % len(FROZEN), [] if okmap else ['UPDATE_MAP.md is not the frozen file plus exactly one AMENDED-v1 entry followed by one AMENDED-v2 entry'], (mp[ent2[0]][:160] if ent2 else ''))
    af = rt('UPDATE_MAP_AMENDED-v1.md'); bad = []
    if af is None: bad.append('UPDATE_MAP_AMENDED-v1.md is not in the run folder')
    else: bad += ['amendment file does not carry row %s as approved' % n for n, f, op, old, new in AMENDED if ('~~~~\n' + old + '\n~~~~') not in af or ('<<<BEGIN\n' + new + '\nEND>>>') not in af]
    check('(AC30, AC49)', 'AMENDED-v1 file present with the eight approved rows', bad)
    af2 = rt('UPDATE_MAP_AMENDED-v2.md'); bad = []; ws = lambda t: ' '.join(t.split())
    if af2 is None: bad.append('UPDATE_MAP_AMENDED-v2.md is not in the run folder')
    else:
        olds = [ws(x) for x in re.findall(r'~~~~\n(.*?)\n~~~~', af2, re.S)]; news = [ws(x) for x in re.findall(r'<<<BEGIN\n(.*?)\nEND>>>', af2, re.S)]
        bad += ['amendment file does not carry row %s as approved' % n for n, f, old, new in AMENDED2 if ws(old) not in olds or ws(new) not in news]
        if len(news) != len(AMENDED2): bad.append('amendment file holds %d new-text blocks, %d approved' % (len(news), len(AMENDED2)))
        if not re.search(r'APPROVED', af2): bad.append('amendment file does not record the Director approval')
    check('(AC22, AC33, AC35, AC49)', 'AMENDED-v2 file present with the four approved rows and no other', bad)
    TPL_BASE = sorted(p for p in bt if p.startswith(T))

    # 2. ancestry
    anc = lambda x, y: subprocess.run(['git', '-C', a.repo, 'merge-base', '--is-ancestor', x, y]).returncode == 0
    check('(AC4)', 'BASE is an ancestor of the candidate', [] if anc(BASE, cand) else ['not an ancestor'])
    okpost = lambda p: p.startswith(RUN) or p == 'RECOVERY.md' or re.match(r'session_20\d\d-\d\d-\d\d\.md$', p) or p.startswith(('agent_docs/RESPONSES/', 'agent_docs/SESSIONS/'))
    if a.content:
        if not anc(a.content, cand): blocked('CONTENT_SHA is not an ancestor of the candidate')
        post = [p for p in g.git('diff', '--name-only', '--no-renames', a.content, cand).split('\n') if p]
        check('(AC6)', 'After CONTENT_SHA only audit and session records changed', [p for p in post if not okpost(p)], '%d record paths' % len(post))
    else: rep('READ', '(AC6)', 'CONTENT_SHA not supplied; the post-CONTENT check did not run')

    # 3. changed path set
    exp = {}
    for f, o, n, _ in DOCS:
        exp[f] = 'M'; exp['_ARCHIVE/%s_v%s.md' % (f.split('/')[-1][:-3], o.replace('.', '_'))] = 'A'
    for f in TPL_BASE: exp[f] = 'M'; exp['_ARCHIVE/QAM_TEMPLATES_v0_3/' + f[len(T):]] = 'A'
    for f in [NEW] + NEWTPL + ['_INBOX/.gitkeep']: exp[f] = 'A'
    for f in SESSIONS: exp[f] = 'D'
    exp['MANIFEST.md'] = exp['CHANGELOG.md'] = 'M'
    got = {p: ('A' if p not in bt else 'D' if p not in ct else 'M') for p in set(bt) | set(ct) if bt.get(p) != ct.get(p)}
    bad = ['missing %s %s' % (s, p) for p, s in sorted(exp.items()) if got.get(p) != s]
    bad += ['not approved: %s %s' % (s, p) for p, s in sorted(got.items()) if p not in exp and not (okpost(p) and (s == 'A' or p == 'RECOVERY.md'))]
    check('(AC4, AC40)', 'Changed paths equal the approved list (%d paths plus run records)' % len(exp), bad)
    check('(AC43)', '35 tier documents and 28 template files on disk', [] if (sum(1 for p in ct if p.startswith(TIERS) and p.count('/') == 1 and p.endswith('.md')), sum(p.startswith(T) for p in ct)) == (35, 28) else ['count differs'])

    # 4. landing date
    np = g.text(cand, NEW) or ''
    m = re.search(r'\*\*Version:\*\* 1\.0 · \*\*Date:\*\* (\d{4}-\d\d-\d\d) · \*\*Status:\*\* Active', np)
    if not m: rep('FAIL', '(AC44)', 'New playbook header has no landing date'); sys.exit(1)
    date = m.group(1); print('LANDING DATE ' + date)

    # 5. replay
    B = blocks(rt); base = lambda f: g.text(BASE, f)
    E, anchors = build(base, B, rt, date)
    if anchors: blocked('approved anchors do not match BASE: ' + '; '.join(anchors))
    import difflib
    nb = lambda s: [x.rstrip() for x in s.split('\n') if x.strip()]
    bad, blank = [], []
    for f, e in sorted(E.items()):
        c = g.text(cand, f)
        if c is None: bad.append('missing ' + f); continue
        if c == e: continue
        x, y = nb(e), nb(c)
        if x == y: blank.append(f); continue
        for tag, i, j, k, l in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
            if tag == 'equal': continue
            bad += ['%s' % f] + ['  approved : ' + s for s in x[i:j]] + ['  candidate: ' + s for s in y[k:l]]
    check('(AC5, AC7, AC22, AC30, AC33, AC35, and the wording part of AC8-AC39)', 'Every approved row and amendment row (v1 and v2) landed exactly, in place, and nothing else changed (%d files)' % len(E), bad)
    if blank: rep('READ', '(AC5)', 'Same words, different blank lines or trailing spaces', blank)
    alltext = {p: g.text(cand, p) for p in ct if p.startswith(TIERS) and p.endswith(('.md', '.json', '.svg'))}
    left = ['%s: <EXECUTION-DATE>' % p for p, t in alltext.items() if '<EXECUTION-DATE>' in t] + ['%s: old template label' % p for p, t in alltext.items() if OLD_LABEL in t]
    check('(AC41, AC44)', 'No date placeholder and no v0.3 label left', left)

    # 6. preservation
    bad = []
    for f, lines in PRESERVE:
        b, c = base(f).split('\n'), g.text(cand, f).split('\n')
        for n in lines:
            if b[n - 1].strip() and not any(x.startswith(b[n - 1]) for x in c): bad.append('%s:%d %s' % (f, n, b[n - 1][:200]))
    bad = [x for x in bad if 'QAM_ENTRY.md:37' not in x]
    b37 = base(T + 'QAM_ENTRY.md').split('\n')[36]; tail = b37[b37.index('credentials file'):]
    c37 = [x for x in g.text(cand, T + 'QAM_ENTRY.md').split('\n') if x.startswith('| Director |')]
    if len(c37) != 1 or not c37[0].endswith(tail): bad.append('QAM_ENTRY.md:37 credential words changed (only the release words may differ, AMENDED-v1 section 2)')
    check('(AC36, AC19)', 'Preserved passages still present word for word (map section L, with the one AMENDED-v1 exception)', bad)
    q = lambda t: t.split('\n## 1')[1].split('\n## 2')[0]
    check('(AC38)', 'QAM-SR v1.0 section byte-identical', [] if q(base(T + 'QAM_RISK_REQUIREMENTS.md')) == q(g.text(cand, T + 'QAM_RISK_REQUIREMENTS.md')) else ['section 1 changed'])
    H = lambda t: [x for x in t.split('\n') if re.match(r'#{1,6} ', x)]
    bad = []
    for f, *_ in DOCS:
        b, c, e = H(base(f)), H(g.text(cand, f)), H(E[f])
        if c != e: bad += [f] + ['  ' + x for x in difflib.unified_diff(e, c, lineterm='', n=0)][2:]
        it = iter(c)
        if not all(x in it for x in b): bad.append(f + ': a BASE heading was renamed, moved or removed')
    check('(AC37)', 'Heading list equals BASE plus the approved headings, in order', bad)

    # 7. archives
    bad = [p for p in exp if p.startswith('_ARCHIVE/') and ct.get(p) != bt[T + p[len('_ARCHIVE/QAM_TEMPLATES_v0_3/'):] if 'QAM_TEMPLATES' in p else next(f for f, o, *_ in DOCS if p == '_ARCHIVE/%s_v%s.md' % (f.split('/')[-1][:-3], o.replace('.', '_')))]]
    check('(AC45)', 'Archives: 13 documents and 25 template files have the same blob as BASE', bad)

    # 8. MANIFEST
    man, live = g.text(cand, 'MANIFEST.md'), {p.split('/')[-1][:-3]: t for p, t in alltext.items() if p.count('/') == 1 and p.endswith('.md')}
    bad = []; names = set(live); hdr = {}
    for n, t in live.items():
        L = t.split('\n'); h = next((x for x in L[:9] if '**Version:**' in x), '')
        k = re.search(r'\*\*Version:\*\* (.+?) · \*\*Date:\*\* (.+?) · \*\*Status:\*\* (.+)$', h); hdr[n] = tuple(x.strip() for x in k.groups()) if k else None
    rows = {r[0]: [x.strip() for x in r[1].strip().strip('|').split('|')] for r in re.findall(r'^\| ([A-Z][A-Z0-9_]+) (\|(?: [^|]* \|){5})$', man, re.M)}
    if set(rows) != names: bad.append('rows without a document or documents without a row: %s' % sorted(set(rows) ^ names))
    bv = {r[0]: r[1] for r in re.findall(r'^\| ([A-Z][A-Z0-9_]+) (\|(?: [^|]* \|){5})$', base('MANIFEST.md'), re.M)}
    touched = {f.split('/')[-1][:-3] for f, *_ in DOCS} | {'PROTOTYPING_PLAYBOOK'}
    for n in sorted(touched):
        if n in rows and tuple(rows[n][:3]) != hdr[n]: bad.append('%s row %s, header %s' % (n, rows[n][:3], hdr[n]))
        if n in bv and n in rows:
            o = [x.strip() for x in bv[n].strip().strip('|').split('|')]
            if o[4] != rows[n][4]: bad.append(n + ': declared dependencies changed')
            if o[3] != rows[n][3] and not (n == 'QAM_PLAYBOOK' and rows[n][3] == MAN_PURPOSE): bad.append(n + ': Purpose changed')
    if 'QAM_PLAYBOOK' in rows and rows['QAM_PLAYBOOK'][3] != MAN_PURPOSE: bad.append('QAM_PLAYBOOK Purpose is not the approved text')
    if MAN_ROW % date not in man: bad.append('PROTOTYPING_PLAYBOOK row is not the approved text')
    for s in ('Master index of 35 live tier documents', '## The 35 Live Docs', 'Scanned 35 tier-document bodies on ' + date):
        if s not in man: bad.append('missing: ' + s)
    if re.search(r'\b34\b', man): bad.append('the number 34 is still in MANIFEST')
    ref = {n: sorted(k for k in rows if n in [x.strip() for x in rows[k][4].split(',')]) for n in names}
    got_ref = {r[0]: (sorted(x.strip() for x in r[1].split(',') if x.strip() in names), int(r[2])) for r in re.findall(r'^\| ([A-Z][A-Z0-9_]+) \| ([^|]*) \| (\d+) \|$', man, re.M)}
    for n in sorted(names):
        if n not in got_ref: bad.append('dependency map has no row for ' + n)
        elif got_ref[n] != (ref[n], len(ref[n])): bad.append('dependency map %s: stated %s, computed %s' % (n, got_ref[n], (ref[n], len(ref[n]))))
    check('(AC46)', 'MANIFEST rows, count, dependency map and Purpose cell', bad)
    app = {r[0]: {x.strip() for x in r[1].split(',')} for r in re.findall(r'^\| ([A-Z][A-Z0-9_]+) \| ([A-Z][A-Z0-9_, ]+) \|$', man.split('## Appendix')[-1], re.M)}
    bad = []
    for n, t in sorted(live.items()):
        dec = {x.strip() for x in rows[n][4].split(',')} if n in rows else set()
        s = {k for k in names - {n} - dec if re.search(r'(?<![A-Z_])' + k + r'(?![A-Z_])', t)}
        if s != app.get(n, set()): bad.append('%s: scan %s, appendix %s' % (n, sorted(s - app.get(n, set())), sorted(app.get(n, set()) - s)))
    check('(AC46)', 'MANIFEST appendix equals a fresh scan (name in body, not declared in the row)', bad)

    # 9. CHANGELOG
    cb, cc = base('CHANGELOG.md').split('\n'), g.text(cand, 'CHANGELOG.md').split('\n')
    d = [x for x in difflib.ndiff([x for x in cb if x.strip()], [x for x in cc if x.strip()]) if x[0] in '+-']
    add = [x[2:] for x in d if x[0] == '+' and x[2:].startswith('| ')]; rem = [x[2:] for x in d if x[0] == '-']; bad = []
    if len(add) != 15: bad.append('%d rows added, 15 expected (13 bumped, 1 new, 1 template set)' % len(add))
    if [x for x in rem if '**Date:**' not in x]: bad += ['existing line changed: ' + x for x in rem if '**Date:**' not in x]
    if [x for x in add if not x.startswith('| %s |' % date)]: bad.append('a row does not carry the landing date')
    if '**Date:** %s' % date not in '\n'.join(cc[:6]): bad.append('header Date not bumped')
    if '**Date:** %s' % date not in '\n'.join(man.split('\n')[:6]): bad.append('MANIFEST header Date not bumped')
    ln = [i for i, x in enumerate(cc) if x in add]
    if ln and (ln != list(range(ln[0], ln[0] + len(ln))) or not cc[ln[0] - 1].startswith('|')): bad.append('new rows are not contiguous at the end of the Ongoing entries table')
    log = {}
    for f, o, n, _ in DOCS + [(NEW, '', '1.0', 0)]:
        nm = f.split('/')[-1][:-3]; r = [x for x in add if re.search(r'(?<![A-Z_])%s v%s(?!\d)' % (nm, re.escape(n)), x.split('|')[2])]
        if len(r) != 1: bad.append('%s v%s: %d rows' % (nm, n, len(r)))
        else: log[nm] = r[0]
    check('(AC47)', 'CHANGELOG: 15 new rows, one per document plus the template set; nothing else edited', bad)

    # 10. traceability of intake IDs
    pre = {'QAM': 'QAM_PLAYBOOK', 'DEP': 'DEPLOYMENT_PLAYBOOK', 'RRM': 'RRM_PLAYBOOK', 'STRIPE': 'STRIPE_SUBSCRIPTIONS_PLAYBOOK', 'DB': 'DATABASE_MANUAL', 'STATE': 'STATE_MANAGEMENT_MANUAL', 'UIUX': 'UI_UX_BUILDING_MANUAL', 'AUTH': 'AUTH_MANUAL', 'QA': 'QA_PLAYBOOK', 'ARCH': 'ARCHITECT_PLAYBOOK', 'ENG': 'ENGINEER_PLAYBOOK', 'SFP': 'SOFTWARE_FACTORY_PLAYBOOK', 'TEST': 'TESTING_PLAYBOOK'}
    led = re.findall(r'^\| IN-2026-12-24-(\d{3}) \|(.*)$', rt('UPDATE_MAP.md'), re.M); need = {}
    for n, r in led:
        for q_, _x in re.findall(r'\b([A-Z]+)-([A-Z]?\d+[a-z]?|S1|R\d)\b', r.split('|')[4]):
            if q_ in pre: need.setdefault(pre[q_], set()).add(n)
    need['PROTOTYPING_PLAYBOOK'] = {'005', '006'} | {'%03d' % i for i in range(84, 106)}
    check('(AC1)', 'Ledger: 111 IDs, each once', [] if len(led) == 111 == len({x for x, _ in led}) else ['%d rows' % len(led)])
    com = []
    for blk in g.git('log', '--reverse', '--format=%x01%H%x02%s%x02%b%x03', '--name-status', '--no-renames', '--no-merges', BASE + '..' + cand).split('\x01')[1:]:
        h, rest = blk.split('\x03', 1); sha, sub, body = h.split('\x02')
        com.append((sha, sub, body, [x.split('\t') for x in rest.strip().split('\n') if x]))
    bad, gap = [], []
    for nm, want in sorted(need.items()):
        f = next(p for p in ct if p.startswith(TIERS) and p.endswith('/' + nm + '.md'))
        t = g.text(cand, f); new = next(n for p, o, n, _ in DOCS + [(NEW, '', '1.0', 0)] if p == f)
        vh = ' '.join(x for x in t.split('\n') if re.match(r'\| \**%s\** \| \**%s' % (re.escape(new), date), x))
        cm = ' '.join(s + ' ' + b for h, s, b, _ in com if s.startswith('docs(%s)' % nm))
        for where, txt in (('Version History row', vh), ('commit message', cm), ('CHANGELOG row', log.get(nm, ''))):
            lack = sorted(want - ids(txt))
            if lack and nm == 'PROTOTYPING_PLAYBOOK' and where == 'Version History row': gap.append('%s: the approved row names the two candidates and rulings, not the IDs' % nm)
            elif lack: bad.append('%s %s lacks -%s' % (nm, where, ', -'.join(lack)))
    check('(AC2)', 'Every contributing ID is in its document\'s commit and CHANGELOG row', bad)
    if gap: rep('READ', '(AC2)', 'Version History row that names its sources by ruling, as approved', gap)

    # 11. propagation
    qj = json.loads(rt('SEARCH_QUERIES.json')); tsv = list(csv.DictReader(io.StringIO(rt('PROPAGATION.tsv')), delimiter='\t'))
    def scan(ref, tr):
        hits = {}
        for p in tr:
            if any(p == s or p.startswith(s + '/') for s in qj['live_scope'] + qj['awareness_scope']) and (p.endswith(('.md', '.json', '.txt', '.svg'))):
                for i, l in enumerate((g.raw(ref, p).decode('utf-8', 'replace').replace('\r\n', '\n')).split('\n'), 1):
                    for z in qj['queries']:
                        if re.search(z['regex'], l, re.I): hits.setdefault((z['id'], p), []).append((i, l))
        return hits
    hb, hc = scan(BASE, bt), scan(cand, ct)
    s1 = {(k[0], k[1], i) for k, v in hb.items() for i, _ in v}; s2 = {(r['query'], r['path'], int(r['line'])) for r in tsv}
    check('(AC39)', '25 searches at BASE reproduce the recorded 368 hits', sorted(s1 ^ s2))
    new, lost = [], []
    for k, v in sorted(hc.items()):
        old = {l for _, l in hb.get(k, [])}; ok = set(E.get(k[1], '').split('\n'))
        new += ['%s %s:%d %s' % (k[0], k[1], i, l[:220]) for i, l in v if l not in old and l not in ok]
    for r in tsv:
        if r['disposition'] == 'CHANGE': continue
        l = base(r['path']).split('\n')[int(r['line']) - 1] if not r['path'].startswith(('_SKILLS', '_OTHERS', '10x Lab')) else None
        if l is not None and l not in (g.text(cand, r['path']) or '').split('\n') and l in E.get(r['path'], l).split('\n'): lost.append('%s %s:%s %s' % (r['query'], r['path'], r['line'], l[:200]))
    check('(AC39)', 'No recorded unchanged hit was lost', [x for x in lost if not x.split(' ', 1)[1].startswith(('MANIFEST', 'CHANGELOG'))])
    idx = [x for x in new if ' MANIFEST.md:' in x and re.search(r'PROTOTYPING_PLAYBOOK|with its regression component', x)]
    new = [x for x in new if x not in idx]
    if idx: rep('PASS', '(AC39)', '%d new hits are MANIFEST index lines, proven under AC46' % len(idx))
    if new: rep('READ', '(AC39)', 'New search hits outside the approved row text: give each a disposition', new)
    else: rep('PASS', '(AC39)', 'Every new search hit is inside approved row text')

    # 12. names and references
    bad = ['%s: %s' % (p, m.group(0)) for p, t in alltext.items() if p.count('/') == 1 for m in re.finditer(FORBID, t)]
    addl = []
    for p, t in alltext.items():
        o = set((base(p) or '').split('\n'))
        addl += [(p, l) for l in t.split('\n') if l not in o]
    bad += ['%s: persona %s' % (p, m.group(0)) for p, l in addl for m in re.finditer(PERSONA, l) if not (p == T + 'README.md' and 'record of set v0.3' in l)]
    check('(AC48)', 'Forbidden names absent from tier documents; no persona names in added text', bad)
    bad = []; low = {n: t for n, t in live.items()}
    for p, l in addl:
        for n, s in re.findall(r'`([A-Z][A-Z0-9_]+)\.md`(?: §(\d+(?:\.\d+)?))?', l):
            if n in low:
                if s and not re.search(r'^#+ +(?:§ ?)?%s[. ]' % re.escape(s), low[n], re.M): bad.append('%s cites %s.md §%s: no such heading' % (p, n, s))
            elif re.search(r'_(PLAYBOOK|MANUAL|HANDBOOK)$', n): bad.append('%s cites %s.md: not a live document' % (p, n))
        for n in re.findall(r'\b[A-Z][A-Z0-9_]+_(?:PLAYBOOK|MANUAL|HANDBOOK)_v\d\w*', l):
            if n not in (base(p) or ''): bad.append('%s: versioned file name %s' % (p, n))
    check('(AC48)', 'Document and section references in added text resolve', bad)

    # 13. commits
    bad = []; subj = [s for _, s, _, _ in com]
    for sha, s, b, fl in com:
        if re.search(r'co-authored-by', s + b, re.I): bad.append(sha[:9] + ' has a Co-Authored-By trailer')
        if re.search('[–—]', s): bad.append(sha[:9] + ' subject uses a long dash: ' + s)
        dc = [x[-1] for x in fl if x[-1] in [f for f, *_ in DOCS] + [NEW]]
        if len(dc) > 1: bad.append(sha[:9] + ' changes %d canonical documents' % len(dc))
        dl = [x[-1] for x in fl if x[0] == 'D']
        if dl and (sorted(dl) != SESSIONS or len(fl) != 6 or 'K-19' not in s or not s.startswith('chore(housekeeping)')): bad.append(sha[:9] + ' deletion commit is not the six session files alone')
    for f, o, n, _ in [(NEW, '', '1.0', 0)] + DOCS:
        nm = f.split('/')[-1][:-3]; cs = [(s, b, fl) for _, s, b, fl in com if f in [x[-1] for x in fl]]
        first = [c for c in cs if 'repair QA-F' not in c[0] + c[1]]
        if len(first) != 1 or not re.match(r'docs\(%s\): v%s - ' % (nm, re.escape(n)), first[0][0]): bad.append('%s: expected one commit "docs(%s): v%s - ...", found %s' % (nm, nm, n, [c[0] for c in first]))
        else:
            fl = [x[-1] for x in first[0][2]]
            for need_ in ['MANIFEST.md', 'CHANGELOG.md'] + (['_ARCHIVE/%s_v%s.md' % (nm, o.replace('.', '_'))] if o else []):
                if need_ not in fl: bad.append('%s commit does not carry %s' % (nm, need_))
    order = [next((i for i, s in enumerate(subj) if s.startswith('docs(%s)' % f.split('/')[-1][:-3])), -1) for f in [NEW] + [d_[0] for d_ in DOCS]]
    if order != sorted(order): bad.append('documents were not committed in the approved order')
    if not any(s.startswith('chore(housekeeping)') for s in subj): bad.append('no housekeeping commit')
    tc = [fl for _, s, b, fl in com if s.startswith('docs(QAM-TEMPLATES)') and 'repair QA-F' not in s + b]
    if len(tc) != 1 or sum(x[-1].startswith(T) for x in tc[0]) != 28 or sum(x[-1].startswith('_ARCHIVE/QAM_TEMPLATES_v0_3/') for x in tc[0]) != 25: bad.append('the template set and its archive are not in one commit')
    merges = g.git('log', '--merges', '--format=%h %s', BASE + '..' + cand).strip()
    if merges: bad.append('merge commit on the branch: ' + merges)
    check('(AC51, AC52)', 'Commit shape, order and contents', bad)
    print('\nCommits, oldest first:'); [print('  %s %s' % (h[:9], s)) for h, s, _, _ in com]
    ap_ = [i for i, s in enumerate(subj) if 'gate 4' in s.lower()]
    rep('READ', '(AC52)', 'Gate 4 record commit: %s' % ('present, position %d of %d' % (ap_[0] + 1, len(subj)) if ap_ else 'NOT FOUND'), ['Compare its date with the first push of the branch.'])

    # 14. specification identity
    sp = g.raw(cand, RUN + 'DOCSET_SYNC_ACCEPTANCE_SPEC.md')
    if sp is None: blocked('the acceptance specification is not at the candidate')
    norm = re.sub(rb'(?m)^- \*\*Gate 3 approval \(Director\):\*\*.*$', b'- **Gate 3 approval (Director):** PENDING', sp.replace(b'\r\n', b'\n'))
    rep('READ', '(AC49)', 'Specification SHA-256 with the approval line set back to PENDING', [hashlib.sha256(norm).hexdigest(), 'Compare with the value in QA_EXECUTOR_INSTRUCTIONS.md, step 2.'])
    print('\nRESULT: %d FAIL' % fails); sys.exit(1 if fails else 0)

TPL_BASE = []
if __name__ == '__main__': main()
