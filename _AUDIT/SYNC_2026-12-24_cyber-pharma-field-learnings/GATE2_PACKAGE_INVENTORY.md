# Package inventory — FACTORY_DOC_SYNC_GATE2_JARVIS_REVIEW_20261224

> Factory Doctrine Synchronization, run `SYNC_2026-12-24_cyber-pharma-field-learnings`. Built by Claudy, Sync Engineer seat, on 2026-12-24.
> **Purpose:** the Chief Architect's review of the sensitive rows, and the Director's final Gate 2 decision on the revised UPDATE MAP.
> **Standing:** review material. Nothing in this package is adopted. No canonical document has been changed, committed or published.

## How to use it

1. Open `JARVIS_GATE2_SENSITIVE_ROWS_REVIEW.md`. It is self-contained.
2. For the whole picture, open `UPDATE_MAP.md`, then `GATE2_REVISION_CHANGE_SUMMARY.md`.
3. Exact wording for any row is in `UPDATE_MAP_WORDING/`. Complete new files are in `PROPOSED_CONTENT/`.

## What is deliberately not in this package

- The external reference ZIP packages and anything extracted from them (they stay outside Git and outside this package).
- The raw intake snapshot (`INTAKE_SNAPSHOT/`, ten files) and its parsed copy (`INTAKE_ENTRIES.json`). They are project journals; the wording files quote the parts that matter.
- Credentials of any kind. The package was scanned for e-mail addresses and for secret-like strings; none was found.
- Anything unrelated to this run.

## Files (50 including this inventory)


### Run records

| File | What it is | Bytes | SHA-256 |
|---|---|---|---|
| `JARVIS_GATE2_SENSITIVE_ROWS_REVIEW.md` | START HERE. The Architect's review document: eight sensitive rows, seven additional rows, the regression doctrine, the three regression templates, a reply form. | 113068 | `ff68084a7eff063391923e318d5091c69e1f34b7e764dfbb85690b36d993ed31` |
| `UPDATE_MAP.md` | The revised UPDATE MAP (revision 2). | 85788 | `f1b67ee3635f2336b40581ce8d9d091fabc4856dcbb513a41887002e82bd90c7` |
| `GATE2_REVISION_CHANGE_SUMMARY.md` | Summary of changes from the previous map. | 7945 | `ce35987413f9e00979b9aa23a52cb73d3377362947fb5fbb5abf6658d4952671` |
| `GATE2_POLICY_RULINGS_2026-12-24.md` | The Director's Gate 2 policy rulings, word for word, and the updated decision register. | 23914 | `82fac4f586420dd6efe61486d1718a66b2e32b6b934d8e24f56a264f4219943a` |
| `GATE2_SUPPORTING_DOCTRINE_EXCERPTS.md` | Live wording at the baseline that the proposed rows attach to. | 42633 | `24d35973c14dc61579de17d801f2cc01237ecf3ce2891e580905964f12d2698b` |
| `GATE2_VALIDATION_AND_BASELINE_RESULTS.md` | Validation and baseline results. | 4848 | `b92db924da1732adaf26b057b5c13197f4505e731b88554ace01b2b48213fc59` |
| `REFERENCE_INDEX.md` | Updated permanent index of the external reference packages (the packages themselves are not included). | 37953 | `8402b7af0ef4ca9acbf08538ae63be3d17aa2dd0ae7d238979800fab8e7eec97` |
| `OPERATOR_RECIPE_NOTES.md` | Updated operator recipe notes. | 22502 | `fd218983fb7dde687939739444c823a7e17bf8a507ce07f4343ede04d87aaf3d` |
| `GATE1_APPROVAL_AND_RULINGS_2026-12-24.md` | Gate 1 approval and rulings K-01 to K-12. | 10481 | `02bd26ceb036b064d3c361b59b4b02acf3044b63a16edcb24aeed1244bad70d0` |
| `MAP_ALLOCATION_AND_DRAFTING_RULES.md` | Where each entry was sent, and the drafting rules. | 11924 | `6dbc07c545ed1019b48127d96b04728f9c8213ed3abe3a3097f10043cdb9bfe6` |
| `PHASE1_LEDGER.md` | Gate 1 intake ledger. | 39642 | `f9e6c64b471acc516e070e51f07675e264affc3010b1da4f07be63bfe2482d6a` |
| `PHASE_1_SCOPE_AND_DECISIONS.md` | Gate 1 scope record. | 31265 | `08cf9baec6acf2ff32fc9482ab5319cabce1c50ef4adab777ecea1f4018c6380` |
| `PROPAGATION.tsv` | Every propagation search hit with its disposition. | 105896 | `3c97bc418434272b1b6b42a769eed12ecc80ecda4fbf4b336932496e1ba4ad43` |

### `PROPOSED_CONTENT/` — Complete new files: the Prototyping Playbook and the three regression templates

| File | What it is | Bytes | SHA-256 |
|---|---|---|---|
| `PROPOSED_CONTENT/03_BUILD_METHODOLOGY/PROTOTYPING_PLAYBOOK.md` |  | 31874 | `4ca1218977721f4e73441393e521b0c6abed9b3b6a4a7ddc42f9d3901245f09f` |
| `PROPOSED_CONTENT/03_BUILD_METHODOLOGY/_templates/QAM/REGRESSION/REGRESSION_MATRIX.md` |  | 2407 | `439ec7801d844b59e910b3b7e1addc5efb22baaeee663c55f45919dee331fde1` |
| `PROPOSED_CONTENT/03_BUILD_METHODOLOGY/_templates/QAM/REGRESSION/REGRESSION_PLAN.md` |  | 5293 | `2911736bf5eadb54221d0e801d9bf2497691c4d13eed0b9bc4ff802a22142ff2` |
| `PROPOSED_CONTENT/03_BUILD_METHODOLOGY/_templates/QAM/REGRESSION/REGRESSION_RESULTS.md` |  | 3711 | `0618aa58b4e0fee67c5724ef9eaa62973bf7bca0113879502a3c2b676efd11e1` |

### Run records

| File | What it is | Bytes | SHA-256 |
|---|---|---|---|
| `SEARCH_QUERIES.json` | The 23 searches. | 5754 | `92da243d6304d693304086c3cce3484676cf995dbd95b69d9a6caec272354c46` |

### `TOOLS/` — Scripts that generated and checked the map (for audit; nothing needs to be run)

| File | What it is | Bytes | SHA-256 |
|---|---|---|---|
| `TOOLS/JARVIS_SRC.md` |  | 43233 | `65e1595642eea5fec0f314beb0ed7c3d2a24ea86ce7ecff8158359d3d9a2f7ff` |
| `TOOLS/K_SECTION.md` |  | 11385 | `0ac9816fc34c4e37c2904190c95cf77f60fe130fbd64ff76c787820799c9b276` |
| `TOOLS/MAP_STATIC.md` |  | 47840 | `25245f5dc04a50bea14e4853776c480dc3aff91efb9f2f4cfaa6f768c9262619` |
| `TOOLS/build_jarvis.py` |  | 5721 | `8b6ccf90ec00de0b1a5a5e6b9ef8b5927b57e95ec017969ed9c249de2dc3f549` |
| `TOOLS/build_map.py` |  | 21434 | `269b8b901af31eadd7a4c8aa6bca84b69e116ae0d401204128949540e1962ca7` |
| `TOOLS/classify_playbook.py` |  | 4053 | `32df95573254f6fe905b381b61f9db9465bb775579ebcee588c5d94fd595b41e` |
| `TOOLS/lint_probe.py` |  | 2287 | `7221e3182cb9f5a6f7771772b5cff16dac7f6443fcdffdb382be6ee938f834e0` |
| `TOOLS/parse_entries.py` |  | 6744 | `17bd352d85df3c9c78b060787567904ebd607804e0a28d20dda14f98b9f6f832` |
| `TOOLS/patch_static_rev2.py` |  | 18166 | `cc9576ce7d9bcb8eb37399d55a145b65b96f1c57c1528b02a3e7c98040ac1d50` |
| `TOOLS/propagation.py` |  | 7831 | `42998c646cff4b7159079b297406d461a66f521a8c4d7acfe87cc317fd20caf5` |
| `TOOLS/show_rows.py` |  | 567 | `8e8cc42b39cbf4060d3b5b45c847c28241ffeea22e821da4ab1bb4acabf3214d` |
| `TOOLS/verify_anchors.py` |  | 4178 | `2c8351e648683928117269fed4ec508f02021905e6397abc68f5776bae605723` |

### `UPDATE_MAP_WORDING/` — Exact wording for every row (includes the QAM template revisions and the regression rows)

| File | What it is | Bytes | SHA-256 |
|---|---|---|---|
| `UPDATE_MAP_WORDING/ALT_NOT_PROPOSED_HANDOFF_PACKAGE_PLAYBOOK.md` |  | 17038 | `6d04dc76cdd16b1e868f2fc12312ceb20e4f531ccf0e92286a35e90d38b5ca8a` |
| `UPDATE_MAP_WORDING/C_ARCHITECT_PLAYBOOK.md` |  | 14046 | `6379c434142d18a5eee58a0006f00b52579d43fe3bf088ae7bf7a199a389e473` |
| `UPDATE_MAP_WORDING/C_AUTH_MANUAL.md` |  | 16156 | `0339ea12d4feca6258b37a87e779cfe5baefc038d512601806c19e4714c3666b` |
| `UPDATE_MAP_WORDING/C_DATABASE_MANUAL.md` |  | 6899 | `e929bf0812f377eb587dba7c6eba61b055e21e4d280bd24c8d746caac29648af` |
| `UPDATE_MAP_WORDING/C_DEPLOYMENT_PLAYBOOK.md` |  | 12868 | `4b312c6ffe649fd50d994b37f8ba9a3fe8213baf5fc7e2926090271afea95039` |
| `UPDATE_MAP_WORDING/C_ENGINEER_PLAYBOOK.md` |  | 29007 | `66d0cbd071377d7155bbbbdbba57274f7b9d1346b762ca54c2dcecc71a10dace` |
| `UPDATE_MAP_WORDING/C_QAM_PLAYBOOK.md` |  | 72285 | `fab63878d2820c64ec91ab0831688407665541efc140c71cffc2711d02fe7be5` |
| `UPDATE_MAP_WORDING/C_QAM_TEMPLATES.md` |  | 87861 | `5503ffc713b988237c3a1f065566f4ea55e3dc5f6cb1b9a11d308cdfe4ba5d76` |
| `UPDATE_MAP_WORDING/C_QA_PLAYBOOK.md` |  | 12373 | `62b33bfaa769c86208867f361d0b53d2f92ec8f13c90dc669433d2657f078b4b` |
| `UPDATE_MAP_WORDING/C_REGRESSION.md` |  | 31457 | `3ae61af5eabf15015fb7352429d2b49b1bfe55a676285ee4be02a6f0abd8e029` |
| `UPDATE_MAP_WORDING/C_RRM_PLAYBOOK.md` |  | 11227 | `0222c1c15bb000e4e58cf02779b93bf6c3e8f9dd688febadf363c74cc73170b6` |
| `UPDATE_MAP_WORDING/C_SOFTWARE_FACTORY_PLAYBOOK.md` |  | 20710 | `7e3e83b5a0744fdbd65a9eb416359f2be02826203aa895848db547690d4b57af` |
| `UPDATE_MAP_WORDING/C_STATE_MANAGEMENT_MANUAL.md` |  | 8041 | `140a4ebd93101bf418bc843e1b6923d391325df4f90f79e383a08f847aa1e76f` |
| `UPDATE_MAP_WORDING/C_STRIPE_SUBSCRIPTIONS_PLAYBOOK.md` |  | 20998 | `2cd843de764e0f08ba9f7ed6451750e21a3139236e3f95c52176e0140620e300` |
| `UPDATE_MAP_WORDING/C_TESTING_PLAYBOOK.md` |  | 15937 | `c4c64aff4a5fe8953059cb736f5a26cf9abdfecf1d255f3bf90d4c7a4d224f0c` |
| `UPDATE_MAP_WORDING/C_UI_UX_BUILDING_MANUAL.md` |  | 12815 | `7beccc8aabe92219fe754267610363f491394c6db88f6fb67783e2f0a0d9abf1` |
| `UPDATE_MAP_WORDING/D_PROTOTYPING_PLAYBOOK.md` |  | 19283 | `c121e2ad68594d85cd95ecd1eef2dac0bc498554c51a234079c2ac409c5956f7` |
| `UPDATE_MAP_WORDING/D_PROTOTYPING_PLAYBOOK_SOURCES_GENERATED.md` |  | 10724 | `7e7f74e590fe70841e10a6407e2ef4fab2ff7a4986c87d2a2b10309c19fad4f7` |
| `UPDATE_MAP_WORDING/Q_SCOPE_AMENDMENT_01.md` |  | 10354 | `d950fb064b65d9f7db751a09f4d08df22be8dce4a0100faef881628784963186` |

## How to check a file

On Windows, in PowerShell, from the extracted folder:

```bash
Get-FileHash -Algorithm SHA256 .\JARVIS_GATE2_SENSITIVE_ROWS_REVIEW.md
```

The value must equal the one in the table above. The SHA-256 of the ZIP itself is given in the Engineer's report, because a file cannot contain its own checksum.
