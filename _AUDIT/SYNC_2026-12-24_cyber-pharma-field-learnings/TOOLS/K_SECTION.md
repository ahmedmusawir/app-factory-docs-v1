## K. Operator decisions

**Every decision raised so far has been ruled.** Rulings K-01 … K-12 (Gate 1) are verbatim in `GATE1_APPROVAL_AND_RULINGS_2026-12-24.md`. Rulings K-13 … K-23, SA-1, SA-2, the standing QA Executor authority and the post-certification exception (Gate 2 policy rulings) are verbatim in `GATE2_POLICY_RULINGS_2026-12-24.md`, whose §2 is the single register of every decision and where each is applied. The Director's message states: "This is approval of the policy decisions below, NOT final approval of the revised UPDATE MAP."

### K.1 How the Gate 2 policy rulings changed this map

| Ruling | Effect on the map |
|---|---|
| K-13 — credential storage: relocation REJECTED | Row QAM-18 withdrawn. D-16's first rule not landed. Five conditional template spans withdrawn. Row QAM-19 gains one sentence in the Director's words. Live `QAM_PLAYBOOK.md:198` and locked SR-5 stand. |
| K-14 — two Git authority models | New Row DEP-02 restates the Hub synchronization row of the Deployment matrix. Application-module rows are untouched. The Sync Engineer performs this run's Git work; publication after Gate 4. |
| K-15 — alternative deployment procedure, with safeguards | Row QAM-23 second paragraph rewritten with the eight mandatory conditions; Row DEP-01 pointer updated. Reconciliation in K.2. |
| K-16 — sign-in link redemption | Row AUTH-01 unchanged: the dated note lands with the conflict stated; the route is parked (XB-2026-12-24-07). |
| K-17 — Git command rehearsal | Row ENG-01's closing sentence now in the Director's words. |
| K-18 — template set v0.4, approved in principle | Set v0.4 with an accurate label; set v0.3 archived; regression templates in the same revision; counts reconciled in §C. |
| K-19 — six session files | One separate housekeeping commit inside the publication workflow (§E, §N step 1a). |
| K-20 — Deployment §5.5 Director-ruled | Row DEP-01 opening line cites the ruling. |
| K-21, K-22 — prototyping | Two sentences added to the playbook §1 in the Director's words; "Stage 0" clarifier kept; contradicting sentence stays out. |
| K-23 — seat word | Unchanged: "Operator" in `QA_PLAYBOOK` rows. |
| SA-1 — mandatory Director walkthrough | Row QAM-S1 is a proposed row (IN-2026-12-24-110), extended with the Director's record requirements; template Rows TPL-11a, TPL-11b. |
| SA-2 — mandatory regression (Director override) | Rows QAM-R1 … R6, QA-07, TEST-02, ENG-03, ARCH-03, RRM-06; template Rows TPL-12a … f; three new template files (IN-2026-12-24-111). |
| Standing QA Executor authority | Row QAM-17 second paragraph: the journal's wording replaced by the Director's. |
| Post-certification exception | Row QAM-23 first paragraph: the journal's two routes replaced by the Director's narrow cosmetic exception. |

### K.2 The alternative deployment procedure against RUL-03 and RUL-10 (ruling K-15: "Show precisely how this reconciles")

**What the two rulings say, at BASE.**

- **RUL-03** — `RRM_PLAYBOOK.md:113`: "accepted product verdict (QA Lead) → required cleanup under QA Lead authority, with records … → durable records committed (Director) → Architect closeout instruction → bounded Engineer closeout → Director merge of `qa/<module-branch>` into `main`. Product Gate Q, cleanup acceptance and Gate D remain separate claims." Same order at `QAM_PLAYBOOK.md:224`.
- **RUL-10** — `DEPLOYMENT_PLAYBOOK.md:63`: "Record the identity chain repository → commit → build or image → deployed revision → environment → route/domain … Preserve the tested-product equivalence check through documentation-only successors (proved from the complete diff, not from a commit message)."

**What RUL-03 orders, and what it does not.** RUL-03 orders five things relative to each other: verdict, cleanup, records commit, closeout, merge. It does not mention deployment. RUL-10 governs deployment identity.

| Step | Existing procedure | Alternative procedure (ruling K-15) | Same or different |
|---|---|---|---|
| 1. Gate Q verdict on the exact candidate | first | first | SAME — "Exact QA-certified deployment candidate" |
| 2. Cleanup under QA Lead authority | before the records commit | before deployment | SAME relative to the verdict; cleanup acceptance still precedes anything leaving the QA line |
| 3. Pre-deployment approvals and checks; Director's deployment authorization | required | required | SAME — three of the eight conditions |
| 4. Deployment identity and target | recorded (RUL-10) | "established before deployment" | SAME, stated earlier |
| 5. Durable records committed | BEFORE deployment; the deployed commit is then a documentation-only successor of the certified commit, proved from the complete diff (RUL-10) | AFTER deployment and deployed verification, "immediately", in one records-only commit behind a path guard, with a diff proving no product file differs from the certified commit | **DIFFERENT IN TIMING ONLY** |
| 6. What is deployed | a successor commit, proved equivalent | the certified commits themselves — no equivalence proof is needed before deployment, because nothing was added | The identity chain of RUL-10 is shorter and exact |
| 7. Equivalence proof (RUL-10) | before deployment | after deployment, on the records-only commit | SAME proof, later |
| 8. Closeout and closure | after records are committed | "No release is declared fully closed until its required records are complete" | SAME — RUL-03's "durable records committed → closeout" holds |

**Result.** RUL-10 is satisfied in both procedures: the tested product is proved identical to what runs. RUL-03's order among verdict, cleanup, records and closeout is kept in both. The one difference is where the records commit sits relative to the deployment, which RUL-03 does not order. Where reaching the deployment source means the certified commits arrive on `main` before the records commit, the alternative moves RUL-03's merge step ahead of its records step for the product bytes only; the Director's ruling K-15 authorizes exactly that, and the eighth condition ("No release is declared fully closed until its required records are complete") restores the purpose of RUL-03's order. Neither live sentence is edited; the alternative is added after `QAM_PLAYBOOK.md:224`, and its text says it "is flexibility in record-completion timing, not permission to bypass QA, release controls, security requirements or Director authority".

### K.3 Sensitive rows — status after the rulings (full review: `JARVIS_GATE2_SENSITIVE_ROWS_REVIEW.md`)

Ruling 17 requires the Chief Architect's review of all eight before final Gate 2 approval.

| # | Row | Subject | Status after the Gate 2 policy rulings |
|---|---|---|---|
| 1 | QAM-17, second paragraph | Standing authority for the QA Executor | REWRITTEN in the Director's words (ruling 15). One point for the Director: K.4 item 1. |
| 2 | QAM-23, first paragraph | Post-certification product changes | REWRITTEN in the Director's words (ruling 16). The earlier route (B) is gone. |
| 3 | QAM-21, item 5 | Review ZIPs leave the repository at cleanup | UNCHANGED — no ruling; for the Architect. |
| 4 | QAM-15 | A plan may not add stop types | UNCHANGED — for the Architect. Ruling 15 lists "Overriding explicit stop conditions" as not permitted, which agrees. **One template line conflicts with it: K.4 item 7.** |
| 5 | QA-06, second paragraph | Real-source release gate applies to modules too | UNCHANGED — for the Architect. Ruling K-21 says to "Preserve applicable live-operation and data-release controls". |
| 6 | QA-03 | Technical closure is not business validation | UNCHANGED in text; now supported by ruling SA-1 ("Technical verification alone does not constitute business validation"). |
| 7 | SFP-01, SFP-02, SFP-03 | Three additions to a constitutional document | UNCHANGED — for the Architect. SFP-02 agrees with ruling K-21. |
| 8 | UIUX-01 | The only tier-05 change | UNCHANGED — for the Architect. |

**Additional sensitive rows introduced by this revision** (also in the review document): DEP-02 (Hub Git authority row); QAM-23 second paragraph (alternative deployment procedure); QAM-S1 (mandatory Director walkthrough); QAM-R2 and QAM-R5 (mandatory regression; a new regression blocks certification); QAM-R6 (definition of a conforming pack); ENG-01 closing sentence (rehearsal); TPL-R4 (the template set's authority label).

### K.4 Points still open — for the Architect's review or the Director's word

None blocks preparation. Each has a recommended reading already built into the rows.

| # | Point | Recommended reading (as drafted) |
|---|---|---|
| 1 | **Standing authority and the Director's release of a retest.** Ruling 15 lets the Executor "Retest accepted defects following repairs" without repeated Director authorization. The template set still has a state `RELEASED FOR Q4` set by a Director release (`_templates/QAM/QAM_ENTRY.md:73`; `README.md:95`). | The Director's commit of the repair and the QA Lead's approval of the retest scope remain; a further release message for the retest is no longer needed inside an authorized campaign. No template state is changed in this run; if the Director wants the state machine changed, that is one more template row. |
| 2 | **"Playwright"** appears in the standing authority text as the Director wrote it. The playbook otherwise names no test tool. | Keep the Director's word. Alternative: "approved browser tests". |
| 3 | **`FFM_PLAYBOOK.md`** says the module QAM is prepared "from the accepted template set" (`:266`, `:1818`, `:1842`, `:2072`). Set v0.4 is Director-approved and not yet QA-Lead-reviewed. | No change: the four lines say "accepted", not "accepted by the QA Lead", and the Director's approval makes the set accepted for use. Adding `FFM_PLAYBOOK` (← 12) to the touch list for one word is not proportionate. Alternative: replace "accepted" with "Hub" in the four lines. |
| 4 | **Ruling numbering.** Rows DEP-01 and DEP-02 cite "ruling K-20" and "ruling K-14", this campaign's decision IDs. The Hub's own series is RUL-01 … RUL-15. | Keep the campaign IDs with their date. Alternative: the Director assigns RUL numbers and the rows are amended before the freeze. |
| 5 | **Locked standing requirements.** SR-10 and SR-11 are weaker than the new playbook rules (they do not contradict them). | Leave them; park for the QA Lead's next adoption record (XB-2026-12-24-06). |
| 6 | **Sensitive rows 3, 4, 5, 7 and 8** have no ruling. | As drafted; each is strike-able without affecting any other row except where its wording file says a pointer depends on it. |
| 7 | **A template line conflicts with Row QAM-15 (found while preparing the Architect's review).** `_templates/QAM/QAM_TEST_PLAN.md:47` invites "Module-specific triggers" and says an isolated product FAIL continues "unless a trigger here says otherwise". Row QAM-15 says only the eight stop types stop work. | Add one template row, TPL-13, replacing that line: "The `STOP-*` table in `QAM_PLAYBOOK` §11 applies. Module-specific triggers, each named as an instance of one of the eight stop types: `<<…>>`. A product FAIL, of any severity, is recorded as a finding and unaffected checks continue." **Not yet in the touch list** — it needs the Architect's or the Director's word (review document, sensitive row 4, options a, b, c). |
