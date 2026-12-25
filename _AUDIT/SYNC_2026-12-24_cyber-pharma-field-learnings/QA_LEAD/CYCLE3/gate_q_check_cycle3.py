#!/usr/bin/env python3
"""gate_q_check_cycle3.py - read-only checker for AMENDED-v3 (Director rulings of 2026-12-25).

Run SYNC_2026-12-24_cyber-pharma-field-learnings. Written by the QA Lead from the approved
AMENDED-v3 draft package (amendment rows, the four built files and the patch of every changed
line), applied to the pushed tip a42fe06. It takes nothing from the landed branch.

Two layers:
  1. Everything up to AMENDED-v2: it runs checker version 3 (read from Git, identity pinned) at
     the cycle 2 tip a42fe06, which is an ancestor of the candidate.
  2. AMENDED-v3: it compares the candidate with the files in v3_expected/ beside this script.

It reads Git objects only. It writes nothing to the repository and never touches the network.

  python -B gate_q_check_cycle3.py --repo <clone> --cand <QA_START_SHA> --content <V3_CONTENT_SHA>

PASS proven here. FAIL contradicts the approved amendment; the lines under it are the evidence.
READ needs a person. Exit code: 0 no FAIL, 1 at least one FAIL, 2 could not run (BLOCKED).
"""
import argparse, difflib, hashlib, os, re, subprocess, sys

RUN = '_AUDIT/SYNC_2026-12-24_cyber-pharma-field-learnings/'
BASE = 'bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a'
V2_TIP = 'a42fe0614636fc36edca09069982bb07231cca38'
V2_CONTENT = 'f67cb3959eca1e278a25f2255776489752832e06'
V3_CHECKER_SHA256 = '5c402231f99621a22ed3342b6a5037166621f77ba41dd254cc5523ede5632aac'
FROZEN_MAP_SHA256 = 'df340d6840acc09aa7e35da7497037c03b84aed2cefd6faa3691d5cad2f2f991'
AMENDMENT_ROWS_SHA256 = '5f5ac529ddc559b84cc6f18c906a10fa2ec449c78eb6f95ae26bcface2f11b5f'  # sections 2 to 5 of the draft
RULINGS_SHA256 = '4cc2b4eacf91865a2aa3b154b025e0518e3a227e2cf9e48eaf06d49c8aa1a0d6'
TIERS = ('01_CONSTITUTION/', '02_PIPELINE_AGENTS/', '03_BUILD_METHODOLOGY/', '04_REFERENCE_MANUALS/', '05_DESIGN_SYSTEM/')
BM = '03_BUILD_METHODOLOGY/'
BUILT = {BM + 'ABM_PLAYBOOK.md': '3996075df0412fa2e29b6aaa45a21e19f9becb582e2c14fc93a95aafe9b478b3',
         BM + 'APBM_PLAYBOOK.md': '7d8b5a905ab4ad7930e9614675c325e4f6e065d41dd824c030fb076483230dd7',
         BM + '_assets/workflows/ABM_APBM_WORKFLOW.svg': '9c073c78a6a6dfd55dd10518179bad654d2e9da06834ccc725017010cc5a5513',
         BM + '_workflows/ABM_APBM_WORKFLOW.md': '3f107118192e248a0c9474d81b7c99dd66d7a82ddc040ff148c649860a2ba2d1'}
# archive path -> the path at the cycle 2 tip whose blob it must equal
ARCHIVES = {'_ARCHIVE/ABM_PLAYBOOK_v1_0.md': '10x Lab/ABM_PLAYBOOK_v1_0.md',
            '_ARCHIVE/APBM_PLAYBOOK_v1_0.md': '10x Lab/APBM_PLAYBOOK_v1_0.md',
            '_ARCHIVE/BIM_PLAYBOOK_v1_1.md': BM + 'BIM_PLAYBOOK.md',
            '_ARCHIVE/BIM_WORKFLOW_v1_0.md': BM + '_workflows/BIM_WORKFLOW.md',
            '_ARCHIVE/BIM_WORKFLOW_v1_0.svg': BM + '_assets/workflows/BIM_WORKFLOW.svg',
            '_ARCHIVE/FEAT_PLAYBOOK_v1_1.md': BM + 'FEAT_PLAYBOOK.md',
            '_ARCHIVE/BUG_FIX_PLAYBOOK_v1_1.md': BM + 'BUG_FIX_PLAYBOOK.md',
            '_ARCHIVE/FFM_PLAYBOOK_v1_3.md': BM + 'FFM_PLAYBOOK.md',
            '_ARCHIVE/APP_FACTORY_BLUEPRINT_v2_2.md': '01_CONSTITUTION/APP_FACTORY_BLUEPRINT.md',
            '_ARCHIVE/RECON_QUESTIONNAIRE_v0_6.md': '02_PIPELINE_AGENTS/RECON_QUESTIONNAIRE.md'}
REMOVED = ['10x Lab/ABM_PLAYBOOK_v1_0.md', '10x Lab/APBM_PLAYBOOK_v1_0.md', BM + 'BIM_PLAYBOOK.md',
           BM + '_workflows/BIM_WORKFLOW.md', BM + '_assets/workflows/BIM_WORKFLOW.svg']
PERSONA = r'\b(Friday|Tony|Cody|Claudy|Jarvis|JARVIS|Coach|Frank|Heather|Fable|Astra|Moose)\b'

fails = 0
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

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', required=True); ap.add_argument('--cand', required=True)
    ap.add_argument('--content', help='V3_CONTENT_SHA from SYNC_HANDOFF section 7')
    ap.add_argument('--expected', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'v3_expected'))
    a = ap.parse_args()
    if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8')
    def git(*x, raw=False, ok=False):
        r = subprocess.run(['git', '-C', a.repo, '-c', 'core.quotepath=false', '--no-optional-locks'] + list(x), capture_output=True)
        if r.returncode and not ok: raise RuntimeError(r.stderr.decode('utf-8', 'replace').strip())
        if r.returncode: return None
        return r.stdout if raw else r.stdout.decode('utf-8')
    def raw(ref, p): return git('show', '%s:%s' % (ref, p), raw=True, ok=True)
    def text(ref, p):
        d = raw(ref, p); return None if d is None else d.decode('utf-8', 'replace').replace('\r\n', '\n')
    def blob(ref, p):
        r = git('rev-parse', '--verify', '-q', '%s:%s' % (ref, p), ok=True); return r.strip() if r else None
    def tree(ref): return {l.split('\t', 1)[1]: l.split()[2] for l in git('ls-tree', '-r', '--full-tree', ref).split('\n') if l}
    anc = lambda x, y: subprocess.run(['git', '-C', a.repo, 'merge-base', '--is-ancestor', x, y]).returncode == 0
    try: cand = git('rev-parse', a.cand + '^{commit}').strip(); git('rev-parse', V2_TIP + '^{commit}')
    except RuntimeError as e: blocked(str(e))
    if not os.path.isdir(a.expected): blocked('expected folder not found: ' + a.expected)
    print('BASE_SHA      ' + BASE + '\nCYCLE 2 TIP   ' + V2_TIP + '\nCANDIDATE     ' + cand)
    check('(AC68, AC71)', 'BASE and the cycle 2 tip are ancestors of the candidate', [] if anc(BASE, cand) and anc(V2_TIP, cand) else ['not an ancestor'])

    # layer 1: everything up to AMENDED-v2, by checker version 3 at the cycle 2 tip
    src = raw(V2_TIP, RUN + 'QA_LEAD/gate_q_check.py')
    if src is None or hashlib.sha256(src).hexdigest() != V3_CHECKER_SHA256: blocked('checker version 3 at the cycle 2 tip is missing or not the QA Lead file')
    r = subprocess.run([sys.executable, '-B', '-', '--repo', a.repo, '--cand', V2_TIP, '--content', V2_CONTENT], input=src, capture_output=True)
    out = r.stdout.decode('utf-8', 'replace')
    bad = [l for l in out.split('\n') if l.startswith(('[FAIL]', '[BLOCKED]'))]
    if 'RESULT: 0 FAIL' not in out: bad = bad or ['checker version 3 did not finish: ' + r.stderr.decode('utf-8', 'replace')[-300:]]
    check('(AC1-AC55 as amended, AC68)', 'Checker version 3 at the cycle 2 tip a42fe06: map revision 3, AMENDED-v1 and AMENDED-v2 landed exactly', bad,
          '%d checks passed there' % out.count('[PASS]'))

    bt, ct = tree(V2_TIP), tree(cand)
    okrec = lambda p: p.startswith(RUN) or p == 'RECOVERY.md' or re.match(r'session_20\d\d-\d\d-\d\d\.md$', p) or p.startswith(('agent_docs/RESPONSES/', 'agent_docs/SESSIONS/'))

    # authority records
    am = text(cand, RUN + 'UPDATE_MAP_AMENDED-v3.md'); bad = []
    if am is None: bad.append('UPDATE_MAP_AMENDED-v3.md is not in the run folder')
    else:
        try: sl = am[am.index('\n## 2. File operations'):am.index('\n## 6. Protected')]
        except ValueError: sl = ''
        if hashlib.sha256(sl.encode('utf-8')).hexdigest() != AMENDMENT_ROWS_SHA256: bad.append('sections 2 to 5 (file operations, built files, rows, versions and indexes) differ from the approved draft')
        if 'APPROVED' not in am.split('\n## 1.')[0] + am.split('\n## 12.')[-1]: bad.append('the Director approval is not recorded')
    check('(AC71)', 'AMENDED-v3 file present, approved, rows unchanged since the approved draft', bad)
    mp = (text(cand, RUN + 'UPDATE_MAP.md') or '').split('\n')
    idx = [next((i for i, x in enumerate(mp) if x.startswith('- `AMENDED-v%d — ' % n)), -1) for n in (1, 2, 3)]
    cnt = [sum(x.startswith('- `AMENDED-v%d — ' % n) for x in mp) for n in (1, 2, 3)]
    back = '\n'.join('- Amendments: none.' if x.startswith('- `AMENDED-v1 — ') else x for x in mp if not x.startswith(('- `AMENDED-v2 — ', '- `AMENDED-v3 — ')))
    okmap = cnt == [1, 1, 1] and idx[1] == idx[0] + 1 and idx[2] == idx[1] + 1 and 'UPDATE_MAP_AMENDED-v3.md' in mp[idx[2]] and hashlib.sha256(back.encode('utf-8')).hexdigest() == FROZEN_MAP_SHA256
    check('(AC49, AC71)', 'UPDATE_MAP.md is the frozen map plus the three amendment entries in section O, nothing else', [] if okmap else ['entries %s at lines %s' % (cnt, idx)], mp[idx[2]][:170] if idx[2] >= 0 else '')
    rl = raw(cand, RUN + 'GATE_Q_DIRECTOR_RULINGS_2026-12-25.md')
    if rl is None: rep('FAIL', '(AC71)', 'The Director rulings record is not in the run folder')
    elif hashlib.sha256(rl).hexdigest() == RULINGS_SHA256 or hashlib.sha256(rl.replace(b'\r\n', b'\n')).hexdigest() == RULINGS_SHA256: rep('PASS', '(AC71)', 'Director rulings record present, identical to the draft package')
    else: rep('READ', '(AC71)', 'Director rulings record differs from the draft package: read the difference')
    frozen = [p for p in bt if p.startswith(RUN) and not p.startswith(RUN + 'QA_LEAD/') and p.split('/')[-1] not in ('UPDATE_MAP.md', 'SYNC_HANDOFF.md') and not p.startswith(RUN + 'TOOLS/')]
    chg = [p for p in frozen if ct.get(p) != bt[p]]
    check('(AC49, AC50)', 'Run records that existed at the cycle 2 tip are unchanged (map entry and handoff excepted): %d files' % len(frozen), chg)

    # changed path set
    exp = {}
    expdir = a.expected
    efiles = [os.path.relpath(os.path.join(d, f), expdir).replace(os.sep, '/') for d, _, fs in os.walk(expdir) for f in fs]
    for p in efiles: exp[p] = 'A' if p in BUILT else 'M'
    for p in ARCHIVES: exp[p] = 'A'
    for p in REMOVED: exp[p] = 'D'
    exp['10x Lab/.gitkeep'] = 'A'
    got = {p: ('A' if p not in bt else 'D' if p not in ct else 'M') for p in set(bt) | set(ct) if bt.get(p) != ct.get(p)}
    bad = ['missing %s %s' % (s, p) for p, s in sorted(exp.items()) if got.get(p) != s]
    bad += ['not approved: %s %s' % (s, p) for p, s in sorted(got.items()) if p not in exp and not okrec(p)]
    check('(AC71, AC4 as amended)', 'Changed paths since the cycle 2 tip equal the approved list (%d paths plus run records)' % len(exp), bad)
    if a.content:
        if not anc(a.content, cand): blocked('V3_CONTENT_SHA is not an ancestor of the candidate')
        post = [p for p in git('diff', '--name-only', '--no-renames', a.content, cand).split('\n') if p]
        check('(AC6, AC71)', 'After V3_CONTENT_SHA only run records changed', [p for p in post if not okrec(p)], '%d record paths' % len(post))
    else: rep('READ', '(AC6)', 'V3_CONTENT_SHA not supplied; the post-content check did not run')

    # exact content
    bad, blank = [], []
    nb = lambda s: [x.rstrip() for x in s.split('\n') if x.strip()]
    for p in sorted(efiles):
        e = open(os.path.join(expdir, p), 'rb').read()
        c = raw(cand, p)
        if c is None: bad.append('missing ' + p); continue
        if p in BUILT and hashlib.sha256(e).hexdigest() != BUILT[p]: blocked('expected file is not the approved built file: ' + p)
        if c == e or c.replace(b'\r\n', b'\n') == e: continue
        x, y = nb(e.decode('utf-8', 'replace')), nb(c.decode('utf-8', 'replace').replace('\r\n', '\n'))
        if x == y: blank.append(p); continue
        bad.append(p)
        for tag, i, j, k, l in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
            if tag != 'equal': bad += ['  approved : ' + s for s in x[i:j]] + ['  candidate: ' + s for s in y[k:l]]
    check('(AC56-AC70 wording, AC5 as amended)', 'Every AMENDED-v3 change landed exactly: 25 edited files and 4 built files equal the approved text', bad)
    if blank: rep('READ', '(AC5)', 'Same words, different blank lines or trailing spaces', blank)
    prop = [p for p in BUILT if raw(cand, RUN + 'AMENDED-v3_PROPOSED/' + p) is None or hashlib.sha256(raw(cand, RUN + 'AMENDED-v3_PROPOSED/' + p)).hexdigest() != BUILT[p]]
    check('(AC56, AC71)', 'The four approved built files are kept in the run folder, byte-identical to the draft', prop)

    # moves, archives, 10x Lab
    bad = ['%s is not the blob of %s at the cycle 2 tip' % (k, v) for k, v in ARCHIVES.items() if ct.get(k) != bt.get(v)]
    bad += ['still in the live tree: ' + p for p in REMOVED if p in ct]
    check('(AC56, AC58, AC70)', 'Ten archive files hold the exact outgoing bytes; the five retired or moved originals are gone from the live tree', bad)
    lab = sorted(p for p in ct if p.startswith('10x Lab/'))
    check('(AC61)', 'The 10x Lab holds only an empty .gitkeep', [] if lab == ['10x Lab/.gitkeep'] and raw(cand, lab[0]) == b'' else lab)

    # the live tree after the amendment
    live_files = [p for p in ct if p.startswith(TIERS) and p.endswith(('.md', '.json', '.svg', '.txt'))]
    tx = {p: text(cand, p) for p in live_files + ['MANIFEST.md']}
    docs = {p.split('/')[-1][:-3]: tx[p] for p in live_files if p.count('/') == 1 and p.endswith('.md')}
    tpl = sum(p.startswith(BM + '_templates/QAM/') for p in ct)
    check('(AC70)', '36 live tier documents and 28 template files', [] if (len(docs), tpl) == (36, 28) else ['%d documents, %d templates' % (len(docs), tpl)])
    bad = ['%s:%d %s' % (p, i, l[:160]) for p, t in tx.items() for i, l in enumerate(t.split('\n'), 1) if re.search(r'BIM_PLAYBOOK\.md|BIM_WORKFLOW\.(md|svg)|10x Lab/', l)]
    check('(AC57, AC58)', 'No live file names the retired BIM playbook file, the BIM workflow files or a 10x Lab path', bad)
    names = ('ABM_PLAYBOOK', 'APBM_PLAYBOOK')
    dup = [p for p in ct if not p.startswith(('_ARCHIVE/', '_AUDIT/')) and any(n in p.split('/')[-1] for n in names) and p not in BUILT]
    check('(AC56)', 'No second active copy of the ABM or APBM playbook exists', dup)
    bimn = sorted((p, l) for p, t in tx.items() for l in t.split('\n') if re.search(r'\bBIM', l))
    rep('READ', '(AC58, AC59)', '%d live lines still say BIM (29 approved as history in amendment section 8): confirm each is history, provenance or the retirement itself' % len(bimn), ['%s | %s' % (p, l[:150]) for p, l in bimn])

    # MANIFEST from the candidate itself
    man = tx['MANIFEST.md']; bad = []
    rows = {r[0]: [x.strip() for x in r[1].strip().strip('|').split('|')] for r in re.findall(r'^\| ([A-Z][A-Z0-9_]+) (\|(?: [^|]* \|){5})$', man, re.M)}
    if set(rows) != set(docs): bad.append('rows without a document or documents without a row: %s' % sorted(set(rows) ^ set(docs)))
    for n, t in docs.items():
        h = next((x for x in t.split('\n')[:9] if '**Version:**' in x), ''); k = re.search(r'\*\*Version:\*\* (.+?) · \*\*Date:\*\* (.+?) · \*\*Status:\*\* (.+)$', h)
        if n in rows and (not k or tuple(x.strip() for x in k.groups()) != tuple(rows[n][:3])): bad.append('%s: row %s, header %s' % (n, rows[n][:3], k.groups() if k else None))
    ref = {n: sorted(k for k in rows if n in [x.strip() for x in rows[k][4].split(',')]) for n in docs}
    gotr = {r[0]: (sorted(x.strip() for x in r[1].split(',') if x.strip() in docs), int(r[2])) for r in re.findall(r'^\| ([A-Z][A-Z0-9_]+) \| ([^|]*) \| (\d+) \|$', man, re.M)}
    bad += ['dependency map %s: stated %s, computed %s' % (n, gotr.get(n), (ref[n], len(ref[n]))) for n in sorted(docs) if gotr.get(n) != (ref[n], len(ref[n]))]
    app = {r[0]: {x.strip() for x in r[1].split(',')} for r in re.findall(r'^\| ([A-Z][A-Z0-9_]+) \| ([A-Z][A-Z0-9_, ]+) \|$', man.split('## Appendix')[-1], re.M)}
    for n, t in sorted(docs.items()):
        dec = {x.strip() for x in rows[n][4].split(',')} if n in rows else set()
        s = {k for k in set(docs) - {n} - dec if re.search(r'(?<![A-Z_])' + k + r'(?![A-Z_])', t)}
        if s != app.get(n, set()): bad.append('appendix %s: scan %s, stated %s' % (n, sorted(s - app.get(n, set())), sorted(app.get(n, set()) - s)))
    for s in ('Master index of 36 live tier documents', '## The 36 Live Docs', 'Scanned 36 tier-document bodies on 2026-12-25'):
        if s not in man: bad.append('missing: ' + s)
    if 'BIM_PLAYBOOK' in rows: bad.append('BIM_PLAYBOOK still has a row')
    check('(AC70)', 'MANIFEST: 36 rows equal their headers; dependency map and appendix equal a fresh scan', bad)

    # added text: names and references
    addl = []
    for p, t in tx.items():
        o = set((text(V2_TIP, p) or '').split('\n')); addl += [(p, l) for l in t.split('\n') if l not in o]
    bad = ['%s: %s' % (p, m.group(0)) for p, l in addl for m in re.finditer(PERSONA, l)]
    for p, l in addl:
        for n, s in re.findall(r'`([A-Z][A-Z0-9_]+)\.md`(?: §(\d+(?:\.\d+)?))?', l):
            if n in docs:
                if s and not re.search(r'^#+ +(?:§ ?)?%s[. ]' % re.escape(s), docs[n], re.M): bad.append('%s cites %s.md §%s: no such heading' % (p, n, s))
            elif re.search(r'_(PLAYBOOK|MANUAL|HANDBOOK|BLUEPRINT|QUESTIONNAIRE)$', n): bad.append('%s cites %s.md: not a live document' % (p, n))
        for u in re.findall(r'\]\(([^)#]+\.(?:md|svg|png))\)', l):
            if u.startswith('http'): continue
            q = os.path.normpath(os.path.join(os.path.dirname(p), u)).replace(os.sep, '/')
            if q not in ct: bad.append('%s links to %s: not in the repository' % (p, u))
    check('(AC70)', 'Added text: no persona or model name; every document, section and link named resolves', bad)

    # commits
    bad = []; lines = []
    for blk in git('log', '--reverse', '--format=%x01%H%x02%s%x02%b%x03', '--name-only', '--no-renames', V2_TIP + '..' + cand).split('\x01')[1:]:
        h, rest = blk.split('\x03', 1); sha, sub, body = h.split('\x02'); fl = [x for x in rest.strip().split('\n') if x]
        lines.append('  %s %s' % (sha[:9], sub))
        if re.search(r'co-authored-by', sub + body, re.I): bad.append(sha[:9] + ' has a Co-Authored-By trailer')
        if re.search('[–—]', sub): bad.append(sha[:9] + ' subject uses a long dash')
        if any(not okrec(p) for p in fl) and 'AMENDED-v3' not in sub: bad.append(sha[:9] + ' changes canonical files without AMENDED-v3 in its subject: ' + sub)
    if git('log', '--merges', '--format=%h', V2_TIP + '..' + cand).strip(): bad.append('merge commit on the branch')
    check('(AC71)', 'Commits since the cycle 2 tip: AMENDED-v3 named on every content commit, no trailer, no merge', bad)
    print('\nCommits since the cycle 2 tip, oldest first:'); print('\n'.join(lines))
    print('\nRESULT: %d FAIL' % fails); sys.exit(1 if fails else 0)

if __name__ == '__main__': main()
