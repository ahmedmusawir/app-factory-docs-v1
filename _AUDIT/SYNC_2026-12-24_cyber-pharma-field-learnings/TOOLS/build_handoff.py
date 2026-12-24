"""Write SYNC_HANDOFF.md from Git, the frozen map and the self-check output. Usage: python -I -X utf8 build_handoff.py <repo> <CONTENT_SHA>"""
import re, subprocess, sys
from pathlib import Path
repo, C = sys.argv[1:3]; R = '_AUDIT/SYNC_2026-12-24_cyber-pharma-field-learnings/'; run = Path(repo) / R; BASE = 'bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a'
git = lambda *a: subprocess.run(['git', '-C', repo, *a], capture_output=True, check=True).stdout.decode().rstrip('\n')
um = (run / 'UPDATE_MAP.md').read_text(encoding='utf-8'); A = um.split('## A. Intake ledger')[1].split('## B. ')[0]
com = [x.split('\x02') for x in git('log', '--reverse', '--format=%h%x02%s', BASE + '..' + C).split('\n')]
cb = lambda pre: next((h, s) for h, s in com if s.startswith(pre))
PRE = {'QAM': 'QAM_PLAYBOOK', 'DEP': 'DEPLOYMENT_PLAYBOOK', 'RRM': 'RRM_PLAYBOOK', 'STRIPE': 'STRIPE_SUBSCRIPTIONS_PLAYBOOK', 'DB': 'DATABASE_MANUAL', 'STATE': 'STATE_MANAGEMENT_MANUAL', 'UIUX': 'UI_UX_BUILDING_MANUAL', 'AUTH': 'AUTH_MANUAL', 'QA': 'QA_PLAYBOOK', 'ARCH': 'ARCHITECT_PLAYBOOK', 'ENG': 'ENGINEER_PLAYBOOK', 'SFP': 'SOFTWARE_FACTORY_PLAYBOOK', 'TEST': 'TESTING_PLAYBOOK', 'TPL': 'QAM template set', 'NEW': 'QAM template set'}
disp = []
for l in re.findall(r'^\| IN-2026-12-24-\d{3} \|.*$', A, re.M):
    c = [x.strip() for x in l.strip('|').split(' | ')] if l.count(' | ') >= 6 else None; c = [x.strip() for x in l.strip().strip('|').split('|')]
    i, cls, d, rows, note = c[0], c[1], c[4], c[5], c[6]; docs = {}
    if '§D' in rows and int(i[-3:]) >= 5: docs['PROTOTYPING_PLAYBOOK'] = []
    for r in re.findall(r'\b(?:[A-Z]+-[A-Z]?\d+[a-z]?|NEW-TPL)\b', rows): docs.setdefault(PRE[r.split('-')[0]], []).append(r)
    w = '; '.join(k + (' (%s)' % ', '.join(v) if v else '') for k, v in docs.items()) or ('preserved in `INTAKE_SNAPSHOT/`; nothing landed' if d.startswith('NO CANONICAL') else 'nothing landed')
    disp.append('| %s | %s | %s | %s%s |' % (i, cls, d, w, '; ' + note if note else ''))
assert len(disp) == 111
kinds = {}
for l in disp: k = l.split(' | ')[2]; k = 'CHANGE, merged into the new document' if 'merged' in k else re.sub(r' —.*', '', k); kinds[k] = kinds.get(k, 0) + 1
rowsC = re.findall(r'^\| \d+ \| `([^`]+)` \| [^|]+ \| ([^|]+) \|', um.split('## C. Touch list')[1], re.M); files = []; fid = []
for p, v in rowsC:
    n = Path(p).stem; h, s = cb('docs(%s)' % n); o = v.split(' → ')[0].strip(); ids = s[s.rindex('[') + 1:-1]
    files.append('| `%s` | %s | %s | %s | `%s` |' % (p, 'new canonical' if o == '—' else 'canonical edit', v.strip(), ids, h))
    if o != '—':
        a = '_ARCHIVE/%s_v%s.md' % (n, o.replace('.', '_')); x, y = git('rev-parse', '%s:%s' % (C, a)), git('rev-parse', '%s:%s' % (BASE, p)); assert x == y; fid.append('| `%s` | `%s` | `%s` |' % (a, x, y))
h, s = cb('docs(QAM-TEMPLATES)'); files += ['| `03_BUILD_METHODOLOGY/_templates/QAM/` (25 files changed, 3 new) | template set | v0.3 → v0.4 | %s | `%s` |' % (s[s.rindex('[') + 1:-1], h), '| `_ARCHIVE/` (13 documents) and `_ARCHIVE/QAM_TEMPLATES_v0_3/` (25 files) | archive | — | — | with the document or set each belongs to |',
  '| `_INBOX/.gitkeep` | infra | new | Director approval, 2026-12-24 | `%s` |' % cb('chore(sync): add')[0], '| `MANIFEST.md`, `CHANGELOG.md` | infra | Date only | — | every document commit; derived fields `%s` |' % cb('docs(MANIFEST)')[0], '| six `session_2026-*.md` files at the root | deleted | — | Ruling K-19 | `%s` |' % cb('chore(housekeeping)')[0]]
owner = {'01': 'the 10x Lab track, through the Director', '02': 'the owner of that manual, through the Director', '03': 'the Cyber Pharma project Architect', '04': 'the Director (skill revision job)', '05': 'the Director (root protocol)', '06': 'the QA Lead (next adoption record)', '07': 'the Director; the starter kit follow-up already open from October'}
xb = ['| XB-2026-12-24-%s | %s | %s | %s | NO |' % (n, t.strip(), r.strip(), owner[n]) for n, t, r in re.findall(r'^\| XB-2026-12-24-(\d\d) \| ([^|]+) \| ([^|]+) \|', um.split('## J. ')[1], re.M)]; assert len(xb) == 7
t = '''# SYNC_HANDOFF — cyber-pharma-field-learnings — 2026-12-24

> **Engineering to QA claim package.** A handoff is claims to verify, never proof. Written by Claudy (Sync Engineer) after the last content commit and before Gate 4. It names CONTENT_SHA and never the SHA of the commit that holds this file. The QA Executor records QA_START_SHA from the remote after the push.

## 0. Identity

| Field | Value |
|---|---|
| Run ID | `SYNC_2026-12-24_cyber-pharma-field-learnings` |
| Branch | `docs/sync-cyber-pharma-field-learnings-2026-12-24` (local; not pushed when this was written) |
| BASE_SHA | `%s` |
| **CONTENT_SHA** | `%s` |
| Approved artifacts | `UPDATE_MAP.md` revision 3, APPROVED (Gate 2, 2026-12-24 17:39) + `UPDATE_MAP_AMENDED-v1.md`, APPROVED (2026-12-24 19:09); `DOCSET_SYNC_ACCEPTANCE_SPEC.md`, APPROVED (Gate 3, 2026-12-24 18:10). Times are Asia/Dhaka |
| Intake snapshot | `%sINTAKE_SNAPSHOT/` — ten files, committed in `%s` with the received bytes; not changed since |
| Path | LARGE |

## 1. Candidate files

| Path | Kind | Version live → new | Contributing IDs and rulings | Commit |
|---|---|---|---|---|
%s

## 2. Disposition table

One row for each of the 111 IDs, with the outcome of map section A. Tally: %s.

| ID | Class | Disposition | Where it landed, or the ruling |
|---|---|---|---|
%s

## 3. Claims

Raw output for this section: `PHASE4_SELF_CHECK.txt` and `PHASE4_MANIFEST_SCAN.txt` in this folder. All of it was run by the Engineer at CONTENT_SHA.

- **Lints** — `python lints/run_all.py`: four lints PASS, "37 live docs", exit code 0. New findings: 0. Baseline: 0. They also ran before every commit. [EVIDENCE]
- **Archive fidelity** — 13 document archives and 25 template archives are the same Git blobs as their BASE originals. [EVIDENCE: table below; templates in `PHASE4_SELF_CHECK.txt`]

| Archive | Blob at CONTENT_SHA | Blob of the original at BASE_SHA |
|---|---|---|
%s

- **MANIFEST** — 35 documents on disk, 35 rows, 35 stated in all three places. Every row equals its header. The dependency map and the appendix equal a fresh scan by `TOOLS/manifest_scan.py`. The appendix also gains `DEPLOYMENT_PLAYBOOK` for `ENGINEER_PLAYBOOK`, a mention that was already in the document at BASE and missing from the old scan. [EVIDENCE]
- **CHANGELOG** — 15 new rows: 13 bumped documents, 1 new document, 1 template set; together at the end of the ongoing table; IDs in the last column. No older row changed. [EVIDENCE]
- **Diff scope** — the changed paths equal the approved list: 15 modified canonical and index files, 25 modified templates, 4 new content files, 38 archives, `_INBOX/.gitkeep`, 6 deletions. The rest are run records. [EVIDENCE: part `paths`]
- **Approved wording** — each file was built by `TOOLS/apply_rows.py` from its BASE blob and the approved rows, and each committed blob equals that text. 128 of the 137 text blocks in the wording files and AMENDED-v1 landed. The nine others are the ones the map says do not land: QAM-18 (two), TPL-R3, five credential-file spans, and the first STRIPE-02 block. [EVIDENCE]
- **Preservation** — 101 protected lines, 8 protected folders and 29 untouched tier files checked: no change. In `QAM_ENTRY.md` line 37 only the release words changed. [EVIDENCE: part `preserve`]
- **Propagation** — the 25 searches give 536 hits at CONTENT_SHA. 245 are new or changed lines: 205 are approved row text and 40 are MANIFEST or CHANGELOG lines. None is without a disposition. Every CHANGE hit shows its approved wording. [CLAIM — QA runs its own search]
- **References** — every document and section named in added text exists; no forbidden name, persona name, personal path or unfilled date in added text. [CLAIM — QA verifies]
- **Records** — the frozen map package has its recorded hashes; `UPDATE_MAP.md` differs from the frozen copy by the one approved amendment entry; the specification differs from the QA Lead's file by its approval line. [EVIDENCE: part `records`]
- **Commits** — %d commits from BASE to CONTENT_SHA, in the order of map section N; one per document; no Co-Authored-By trailer; no long dash in a subject. [EVIDENCE: part `commits`]
- **Working tree** — clean at CONTENT_SHA except the ten untracked cargo files in `_INBOX/`, which map section N expects. They leave at the closing sweep. [EVIDENCE]

## 4. Deviations from the approved map

NONE beyond AMENDED-v1, approved 2026-12-24 19:09. It changes `QAM_ENTRY.md`, `QAM_APPROVAL.md` and one Version History row in `QA_PLAYBOOK.md`.

Three execution details, none of them a change to approved text:

1. The map fixes the format and content of the 15 CHANGELOG rows but not their exact words. The Engineer condensed them from the approved Version History rows. The Director sees them at Gate 4.
2. In map section O, the line "- Amendments: none." was replaced by the AMENDED-v1 entry, because keeping both would contradict each other.
3. Commit subjects and CHANGELOG rows name the Director rulings after the intake IDs.

## 5. Known limitations

- The QA Lead has not reviewed template set v0.4. The label, the README, the QAM header line and the CHANGELOG all say so.
- `QAM_ENTRY.md` and `QAM_APPROVAL.md` each carry a "Set v0.4" note on line 3 that lists the changes of map revision 3. The notes do not mention the AMENDED-v1 changes, because that amendment did not include them.
- `QA_LEAD/SHA256SUMS.txt` no longer matches the specification, because of its approval line.
- Drift: -01 cleared; -03 repaired by Row DEP-02; -05 cleared by Row TPL-R1; -02 and -04 unchanged. For -02 the map counts six remote branches besides `main`; `git ls-remote` lists eight today. This run did not create or delete any.
- Two IDs are named in a Version History row and in the wording row behind it, but map section A does not list them for that document: -087 (`TESTING_PLAYBOOK`) and -103 (`ARCHITECT_PLAYBOOK`). Commits and CHANGELOG rows follow section A, so they do not name these two there. Both IDs are named in their own documents' commits.
- The repository holds paths up to 188 characters long, from the October run. On Windows, clone it to a short folder or set `core.longpaths` to true.

**Parked items, all non-blocking and not done by this run:**

| ID | Target | Reason | Owner | Blocking? |
|---|---|---|---|---|
%s

## 6. Explicitly unverified

- Whether older sentences in a changed document pull against the added ones, beyond the points settled in the map. The Engineer's checks prove words and places, not meaning.
- `QA_LEAD/gate_q_check.py` was not run. It belongs to the QA Executor, after the push. The Engineer read parts of it, to match the expected record formats.
- Behaviour of links on a case-sensitive file system.
- The provider facts in the field notes. They are dated notes from one project and were not tested again.

## 7. Repair cycles

| Cycle | Findings addressed | REPAIR_CONTENT_SHA | Files touched | Repair summary | Pushed at |
|---|---|---|---|---|---|
| — | none yet | | | | |

## 8. Gate 4 record

- Gate 4: PENDING. Filled in when the Director approves publication, and committed before the push.
''' % (BASE, C, R, cb('chore(sync): run-state')[0], '\n'.join(files), ' · '.join('%s: %d' % k for k in kinds.items()), '\n'.join(disp), '\n'.join(fid), len(com), '\n'.join(xb))
(run / 'SYNC_HANDOFF.md').write_text(t, encoding='utf-8', newline='\n'); print(kinds, len(files), len(fid), len(com))
