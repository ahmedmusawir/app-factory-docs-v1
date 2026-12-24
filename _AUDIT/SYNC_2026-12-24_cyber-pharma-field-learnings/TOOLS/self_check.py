"""Engineer's own checks at a candidate commit, for the Gate 4 evidence. Not QA; it replaces no QA check.
Usage: python -I -X utf8 self_check.py <repo> <candidate> <part>   parts: paths archives headings preserve search names records commits"""
import hashlib, json, re, subprocess, sys, csv, io
from pathlib import Path
repo, cand, part = sys.argv[1:4]; BASE = 'bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a'; RUN = '_AUDIT/SYNC_2026-12-24_cyber-pharma-field-learnings/'
B3 = '03_BUILD_METHODOLOGY/'; T = B3 + '_templates/QAM/'; TIERS = ('01_', '02_', '03_', '04_', '05_')
def git(*a): return subprocess.run(['git', '-C', repo, '-c', 'core.quotepath=off', *a], capture_output=True, check=True).stdout
def tree(ref): return {l.split('\t')[1]: l.split()[2] for l in git('ls-tree', '-r', ref).decode().split('\n') if l}
bt, ct = tree(BASE), tree(cand)
def blobs(shas):
    shas = list(dict.fromkeys(shas)); o = subprocess.run(['git', '-C', repo, 'cat-file', '--batch'], input='\n'.join(shas).encode() + b'\n', capture_output=True).stdout; r = {}; i = 0
    for s in shas: j = o.index(b'\n', i); n = int(o[i:j].split()[2]); r[s] = o[j + 1:j + 1 + n]; i = j + 2 + n
    return r
DOC = {'04_REFERENCE_MANUALS/STRIPE_SUBSCRIPTIONS_PLAYBOOK.md': '1_2', B3 + 'DEPLOYMENT_PLAYBOOK.md': '1_0', B3 + 'RRM_PLAYBOOK.md': '1_0', B3 + 'QAM_PLAYBOOK.md': '1_0', '04_REFERENCE_MANUALS/DATABASE_MANUAL.md': '1_2', '04_REFERENCE_MANUALS/STATE_MANAGEMENT_MANUAL.md': '1_3', '05_DESIGN_SYSTEM/UI_UX_BUILDING_MANUAL.md': '1_5', '04_REFERENCE_MANUALS/AUTH_MANUAL.md': '1_5', B3 + 'QA_PLAYBOOK.md': '1_2', '02_PIPELINE_AGENTS/ARCHITECT_PLAYBOOK.md': '2_3', '02_PIPELINE_AGENTS/ENGINEER_PLAYBOOK.md': '1_3', '01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md': '1_4', B3 + 'TESTING_PLAYBOOK.md': '2_2'}
NEWF = [B3 + 'PROTOTYPING_PLAYBOOK.md'] + [T + 'REGRESSION/REGRESSION_%s.md' % x for x in ('PLAN', 'MATRIX', 'RESULTS')]
OLDT = [p for p in bt if p.startswith(T)]; ARCH = {'_ARCHIVE/%s_v%s.md' % (Path(p).stem, v): p for p, v in DOC.items()}; ARCH.update({'_ARCHIVE/QAM_TEMPLATES_v0_3/' + p[len(T):]: p for p in OLDT})
SES = ['session_2026-%s.md' % x for x in ('07-07', '07-08', '07-12', '08-05', '08-10', '09-26')]
bad = []
if part == 'paths':
    A = {p for p in ct if p not in bt}; D = {p for p in bt if p not in ct}; M = {p for p in ct if p in bt and ct[p] != bt[p]}
    run = lambda p: p.startswith(RUN) or re.match(r'agent_docs/(RESPONSES|SESSIONS)/response_2026-12-2\d_|session_2026-12-2\d\.md$', p)
    a = {p for p in A if not run(p)}; print('added %d (+%d run records), modified %d, deleted %d' % (len(a), len(A) - len(a), len(M), len(D)))
    bad += ['added: ' + x for x in a ^ (set(NEWF) | set(ARCH) | {'_INBOX/.gitkeep'})] + ['modified: ' + x for x in M ^ (set(DOC) | set(OLDT) | {'MANIFEST.md', 'CHANGELOG.md', 'RECOVERY.md'})] + ['deleted: ' + x for x in D ^ set(SES)]
if part == 'archives':
    for a, p in sorted(ARCH.items()):
        same = ct.get(a) == bt[p]; bad += [] if same else [a]
        if p in DOC: print(ct.get(a), bt[p], a)
    print('template archives equal to BASE: %d of 25' % sum(ct.get(a) == bt[p] for a, p in ARCH.items() if p in OLDT))
if part == 'headings':
    fs = list(DOC) + OLDT; B = blobs([bt[p] for p in fs] + [ct[p] for p in fs])
    def H(b):
        o, f = [], False
        for x in b.decode().split('\n'):
            if re.match(r'\s*```', x): f = not f
            elif not f and re.match(r'#{1,6} ', x): o.append(x)
        return o
    for p in fs:
        h0, h1 = H(B[bt[p]]), H(B[ct[p]]); it = iter(h1); ok = all(any(x == y for y in it) for x in h0); bad += [] if ok else [p]
        for x in [y for y in h1 if y not in h0]: print('added in %s: %s' % (p, x))
if part == 'preserve':
    fs = {B3 + 'QAM_PLAYBOOK.md': [198, 188, 224] + list(range(173, 181)), B3 + 'DEPLOYMENT_PLAYBOOK.md': list(range(31, 38)) + [63], B3 + 'RRM_PLAYBOOK.md': [85, 87, 53, 103], '02_PIPELINE_AGENTS/ENGINEER_PLAYBOOK.md': [116], B3 + 'QA_PLAYBOOK.md': list(range(626, 664)), '01_CONSTITUTION/SOFTWARE_FACTORY_PLAYBOOK.md': [207, 208]}
    fs.update({T + 'QAM_RISK_REQUIREMENTS.md': list(range(5, 33)), T + 'QAM_PREFLIGHT.md': [49], T + 'QAM_ENTRY.md': [52], T + 'README.md': [57], T + 'AUTOMATION/README.md': [7], T + 'FINDINGS.md': [38]})
    B = blobs([bt[p] for p in fs] + [ct[p] for p in fs]); n = 0
    for p, ls in fs.items():
        L, C = B[bt[p]].decode().split('\n'), set(B[ct[p]].decode().split('\n'))
        for i in ls: n += 1; bad += [] if L[i - 1] in C else ['%s:%d' % (p, i)]
    for p, i in ((B3 + 'RRM_PLAYBOOK.md', 113), (B3 + 'QAM_PLAYBOOK.md', 222), (B3 + 'RRM_PLAYBOOK.md', 107)): n += 1; l = B[bt[p]].decode().split('\n')[i - 1]; bad += [] if any(x.startswith(l) for x in B[ct[p]].decode().split('\n')) else ['%s:%d' % (p, i)]
    c = B[ct[T + 'QAM_ENTRY.md']].decode(); o = B[bt[T + 'QAM_ENTRY.md']].decode().split('\n')[36]; tail = o[o.index('credentials file'):]; n += 1; bad += [] if tail in c else ['QAM_ENTRY.md:37 credential words']
    same = lambda pre: {p: s for p, s in bt.items() if p.startswith(pre)} == {p: s for p, s in ct.items() if p.startswith(pre)}
    for pre in ('10x Lab/', '_SKILLS/', '_OTHERS/', 'lints/', '.github/', 'CLAUDE.md', B3 + '_workflows/', B3 + '_assets/'): bad += [] if same(pre) else [pre]
    un = [p for p in bt if p.startswith(TIERS) and p not in DOC and p not in OLDT]; bad += [p for p in un if ct.get(p) != bt[p]]; print('%d preserved lines and 8 folders checked; %d untouched tier files identical' % (n, len(un)))
if part == 'search':
    B = blobs(ct.values()); q = json.loads(B[ct[RUN + 'SEARCH_QUERIES.json']]); rows = list(csv.DictReader(io.StringIO(B[ct[RUN + 'PROPAGATION.tsv']].decode()), delimiter='\t'))
    rx = [(z['id'], re.compile(z['regex'], re.I)) for z in q['queries']]; sc = q['live_scope'] + q['awareness_scope']; bb = blobs([bt[p] for p in {r['path'] for r in rows}]); bl = {p: bb[bt[p]].decode('utf-8', 'replace').replace('\r\n', '\n').split('\n') for p in {r['path'] for r in rows}}
    old = {(r['query'], r['path'], bl[r['path']][int(r['line']) - 1]) for r in rows}; seen = set(); new = []; tot = 0
    for p, s in ct.items():
        if p.endswith(('.md', '.json', '.txt', '.svg')) and any(p == x or p.startswith(x + '/') for x in sc):
            for i, l in enumerate(B[s].decode('utf-8', 'replace').replace('\r\n', '\n').split('\n'), 1):
                for k, r in rx:
                    if r.search(l):
                        tot += 1; seen.add((k, p, l))
                        if (k, p, l) not in old: new.append((k, p, i, l))
    gone = {}
    for r in rows:
        if (r['query'], r['path'], bl[r['path']][int(r['line']) - 1]) not in seen: gone.setdefault((r['path'], int(r['line'])), []).append((r['query'], r['disposition']))
    print('hits at the candidate: %d; recorded at BASE: %d; new or changed lines: %d; BASE lines no longer verbatim: %d' % (tot, len(rows), len(new), len(gone)))
    print('-- BASE lines no longer verbatim (each needs an approved row)'); [print('  %s:%d %s' % (*k, v)) for k, v in sorted(gone.items())]
    print('-- new hits, by file and line'); by = {}; [by.setdefault((p, i), []).append(k) for k, p, i, l in new]; [print('  %s:%d %s' % (*k, ','.join(v))) for k, v in sorted(by.items())]
    import importlib.util; sys.dont_write_bytecode = True
    sp = importlib.util.spec_from_file_location('ar', repo + '/' + RUN + 'TOOLS/apply_rows.py'); A = importlib.util.module_from_spec(sp); sp.loader.exec_module(A); F = A.build(repo, repo + '/' + RUN, BASE, '2026-12-24')
    ap = sum(l in F.get(p, '').split('\n') for k, p, i, l in new); ix = sum(p in ('MANIFEST.md', 'CHANGELOG.md') for k, p, i, l in new); rest = [x for x in new if x[1] not in ('MANIFEST.md', 'CHANGELOG.md') and x[3] not in F.get(x[1], '').split('\n')]
    print('disposition of the new or changed lines: %d in approved row text (CHANGE), %d in MANIFEST or CHANGELOG index lines, %d other' % (ap, ix, len(rest))); bad += ['undispositioned: %s:%d' % x[1:3] for x in rest]
    left = [r for r in rows if r['disposition'] == 'CHANGE' and (r['query'], r['path'], bl[r['path']][int(r['line']) - 1]) in seen]; bad += ['CHANGE hit still verbatim: %s:%s' % (r['path'], r['line']) for r in left]
if part == 'names':
    fs = [p for p in ct if p.startswith(TIERS) or p in ('MANIFEST.md', 'CHANGELOG.md')]; B = blobs([ct[p] for p in fs] + [bt[p] for p in fs if p in bt]); live = {Path(p).stem: B[ct[p]].decode() for p in fs if p.count('/') == 1 and p.endswith('.md')}; n = 0
    for p in fs:
        if not p.endswith(('.md', '.json')): continue
        t = B[ct[p]].decode(); o = set(B[bt[p]].decode().split('\n')) if p in bt else set()
        if p.count('/') == 1: bad += ['%s: %s' % (p, m) for m in re.findall(r'A?P?BM_PLAYBOOK(?<!BIM_PLAYBOOK)|10x Lab|PROMPT ENGINEERING MANUAL|One-Walk', t) if m not in ('BM_PLAYBOOK',) and m not in ''.join(o)]
        for l in t.split('\n'):
            if l in o: continue
            n += 1; bad += ['%s: persona %s' % (p, m) for m in re.findall(r'\b(Friday|Tony|Cody|Claudy|JARVIS|Jarvis|Coach|Frank|Heather|Fable|Sol)\b', l) if 'record of set v0.3' not in l]
            bad += ['%s: %s' % (p, m) for m in re.findall(r'<EXECUTION-DATE>|TEMPLATE SET v0\.3|[A-Z]:\\\S+|/Users/\S+', l)]
            for d, s in re.findall(r'`([A-Z][A-Z0-9_]+)\.md`(?: §(\d+(?:\.\d+)?))?', l):
                if d in live and s and not re.search(r'^#+ (?:§ ?)?%s[. ]' % re.escape(s), live[d], re.M): bad.append('%s cites %s §%s' % (p, d, s))
                if d not in live and re.search('_(PLAYBOOK|MANUAL|HANDBOOK)$', d): bad.append('%s cites %s' % (p, d))
    lab = sum(B[ct[p]].decode().count('TEMPLATE SET v0.4 — SET v0.3 ACCEPTED') for p in OLDT); print('added or changed lines read: %d; new label in the 25 existing templates: %d; template files: %d; live tier documents: %d' % (n, lab, sum(p.startswith(T) for p in ct), len(live) )); bad += [] if lab == 47 else ['label count']
if part == 'records':
    B = blobs([s for p, s in ct.items() if p.startswith(RUN)]); g = lambda p: B[ct[RUN + p]]; h = lambda b: hashlib.sha256(b).hexdigest()
    led = g('PHASE1_LEDGER.md').decode().lower(); snap = [p for p in ct if p.startswith(RUN + 'INTAKE_SNAPSHOT/')]; bad += [p for p in snap if h(B[ct[p]]) not in led]; print('snapshot files matching the ledger: %d' % (len(snap) - len(bad)))
    idt = dict(re.findall(r'^\| `([^`]+)` \| `([0-9a-f]{64})` \|', g('GATE2_FINAL_MAP_IDENTITY.md').decode(), re.M)); idt['UPDATE_MAP.md'] = 'df340d6840acc09aa7e35da7497037c03b84aed2cefd6faa3691d5cad2f2f991'
    for n, s in idt.items():
        b = g(n)
        if n == 'UPDATE_MAP.md': b, c = re.subn(rb'(?m)^- `AMENDED-v1 [^\n]*`$', b'- Amendments: none.', b); print('map with its one amendment entry taken out equals the frozen map:', h(b) == s, '(entries: %d)' % c)
        if h(b) != s: bad.append(n)
    print('frozen files checked: %d' % len(idt)); am = g('UPDATE_MAP_AMENDED-v1.md').decode(); print('AMENDED-v1 SHA-256', h(am.encode()))
    sp = re.sub(rb'(?m)^- \*\*Gate 3 approval \(Director\):\*\*.*$', b'- **Gate 3 approval (Director):** PENDING', g('DOCSET_SYNC_ACCEPTANCE_SPEC.md')); print('specification with its approval line set back:', h(sp))
    for s, n in re.findall(r'^([0-9a-f]{64})\s+\*?(\S+)', g('QA_LEAD/SHA256SUMS.txt').decode(), re.M):
        ok = h(sp if n.startswith('DOCSET') else g(n)) == s; print('QA Lead file', n, ok); bad += [] if ok else [n]
if part == 'commits':
    o = git('log', '--reverse', '--format=%x01%h%x02%ad%x02%s%x02%b%x03', '--date=iso', '--name-only', '--no-renames', BASE + '..' + cand).decode().split('\x01')[1:]
    for c in o:
        a, f = c.split('\x03'); h, d, s, b = a.split('\x02'); f = f.split(); print(h, d[:16], '%3d files' % len(f), s[:150]); bad += [h] if re.search('[–—]', s) or 'co-authored' in (s + b).lower() or sum(x in DOC or x == NEWF[0] for x in f) > 1 else []
print('PART %s: %s' % (part, 'OK' if not bad else '%d PROBLEM(S)' % len(bad))); [print('  ', x) for x in bad]; sys.exit(bool(bad))
