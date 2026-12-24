"""Land the approved rows, one commit per document, in the order of map section N (steps 1 to 5).
Usage: python -I -X utf8 land.py <repo root> <date> <first step> <last step>
Steps: 1 checkpoint · 1a housekeeping · 2.0 to 2.13 documents · 3 templates · 4 _INBOX/.gitkeep · 5 MANIFEST.
Never pushes. Stops at the first check that does not hold."""
import importlib.util, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path
repo, date, first, last = Path(sys.argv[1]).resolve(), sys.argv[2], sys.argv[3], sys.argv[4]
os.chdir(repo); RUN = '_AUDIT/SYNC_2026-12-24_cyber-pharma-field-learnings/'; BASE = 'bdeaecf8bf9d13b9d18bb86f126c2fd85f08706a'
BRANCH = 'docs/sync-cyber-pharma-field-learnings-2026-12-24'; os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
sp = importlib.util.spec_from_file_location('apply_rows', RUN + 'TOOLS/apply_rows.py'); A = importlib.util.module_from_spec(sp); sys.dont_write_bytecode = True; sp.loader.exec_module(A)
def git(*a, ok=True):
    r = subprocess.run(['git', *a], capture_output=True)
    if ok and r.returncode: sys.exit('git %s\n%s' % (' '.join(a), r.stderr.decode('utf-8', 'replace')))
    return r.stdout.decode('utf-8').rstrip('\n')
def need(c, msg):
    if not c: sys.exit('STOP: ' + msg)
def dirty(): return [x for x in git('-c', 'core.quotepath=off', 'status', '--porcelain', '--untracked-files=all').split('\n') if x]
def tree_ok(): need(not [x for x in dirty() if not x.startswith('?? _INBOX/')and not x.startswith('?? "_INBOX/')], 'tree is not clean: %s' % dirty())
def read(p): return Path(p).read_text(encoding='utf-8')
def write(p, t): Path(p).parent.mkdir(parents=True, exist_ok=True); Path(p).write_text(t, encoding='utf-8', newline='\r\n')
def lints():
    r = subprocess.run([sys.executable, 'lints/run_all.py'], capture_output=True, encoding='utf-8'); print('  lints: exit %d; %s' % (r.returncode, ' | '.join(re.findall(r'\[[A-Z-]+\] (?:PASS|FAIL)[^\n]*', r.stdout))))
    need(r.returncode == 0, 'lint findings\n' + r.stdout)
def commit(msg, paths):
    st = git('-c', 'core.quotepath=off', 'diff', '--cached', '--name-only', '--no-renames').split('\n'); need(sorted(st) == sorted(paths), 'staged paths differ from the plan: %s' % sorted(set(st) ^ set(paths)))
    need(git('branch', '--show-current') == BRANCH, 'wrong branch'); lints()
    with tempfile.NamedTemporaryFile('w', delete=False, encoding='utf-8', newline='\n') as f: f.write(msg + '\n')
    git('commit', '-q', '-F', f.name); os.unlink(f.name); print('  committed %s %s' % (git('rev-parse', '--short', 'HEAD'), msg[:110]))
def fmt(ids):
    ids = sorted(ids); g = []
    for i in ids:
        if g and int(i) == int(g[-1][-1]) + 1: g[-1].append(i)
        else: g.append([i])
    o = []
    for x in g: o += ['-%s … -%s' % (x[0], x[-1])] if len(x) > 2 else ['-' + y for y in x]
    return 'IN-2026-12-24' + ', '.join(o)
PRE = {'QAM': 'QAM_PLAYBOOK', 'DEP': 'DEPLOYMENT_PLAYBOOK', 'RRM': 'RRM_PLAYBOOK', 'STRIPE': 'STRIPE_SUBSCRIPTIONS_PLAYBOOK', 'DB': 'DATABASE_MANUAL', 'STATE': 'STATE_MANAGEMENT_MANUAL', 'UIUX': 'UI_UX_BUILDING_MANUAL', 'AUTH': 'AUTH_MANUAL', 'QA': 'QA_PLAYBOOK', 'ARCH': 'ARCHITECT_PLAYBOOK', 'ENG': 'ENGINEER_PLAYBOOK', 'SFP': 'SOFTWARE_FACTORY_PLAYBOOK', 'TEST': 'TESTING_PLAYBOOK', 'TPL': 'TEMPLATES', 'NEW': 'TEMPLATES'}
IDS = {}
for n, r in re.findall(r'^\| IN-2026-12-24-(\d{3}) \|(.*)$', read(RUN + 'UPDATE_MAP.md'), re.M):
    c = r.split('|')[4]
    for k in re.findall(r'\b([A-Z]+)-[A-Z0-9]', c): IDS.setdefault(PRE[k], set()).add(n)
    if '§D' in c and 5 <= int(n) <= 105: IDS.setdefault('PROTOTYPING_PLAYBOOK', set()).add(n)
# document: (commit summary, CHANGELOG change text, extra ruling IDs). Condensed from the approved Version History rows.
S = {
 'PROTOTYPING_PLAYBOOK': ('new doc entering Hub', 'New doc entering Hub: prototypes — one question answered with evidence before a module is built; contract, independent expectations, data release gate, dispositions, carry-forward. Merged from two candidates', 'K-01, K-02, K-21'),
 'STRIPE_SUBSCRIPTIONS_PLAYBOOK': ('dated provider field notes and a pointer for provider events and deadlines', '§11 seven dated provider field notes from one project, not standing rules; §12 "Provider Events and Deadlines", with the QA-plan rule owned by QAM_PLAYBOOK §8. Additions only (previous version archived)', ''),
 'DEPLOYMENT_PLAYBOOK': ('section 5.5 release preparation and deployment record, Hub synchronization row restated', 'New §5.5 release preparation, settings and the deployment record; §3 Hub synchronization row restated: the designated Sync Engineer performs the Hub\'s Git operations, the Director alone opens the pull request and merges. No OPEN item closed (previous version archived)', 'RUL-16 (K-14), RUL-17 (K-20)'),
 'RRM_PLAYBOOK': ('single-writer practice, bounded repair instruction, customer feedback work order', '§7 single-writer practice and the route to `main`; §8 pointer to the regression component; §9 contents of a bounded repair instruction, optional direct QA Lead routing, customer-feedback hold and work order; §10 pointer to the post-certification rule. Additions, no renumbering (previous version archived)', 'K-04, SA-2'),
 'QAM_PLAYBOOK': ('field lessons, mandatory regression component and Director walkthrough', 'Field lessons from the first module runs and Director rulings of 2026-12-24: mandatory regression component; mandatory human Director walkthrough within Q2; effects envelope and plan design rules; when Q2 is complete; standing authority of the QA Executor; cleanup sequence; the narrow post-certification cosmetic exception; two permitted record-completion procedures around deployment. Header: template set v0.4. Additions, no renumbering; one live clause replaced in §10 (previous version archived)', 'K-03, K-04, K-05, K-13, K-15, K-18, SA-1, SA-2'),
 'DATABASE_MANUAL': ('dated field note on default privileges', '§10 one dated field note on default privileges in `public`, not a standing rule. Addition only (previous version archived)', ''),
 'STATE_MANAGEMENT_MANUAL': ('dated field note on the clear-then-navigate race', '§9 one dated field note on the clear-then-navigate race, not a standing rule. Addition only (previous version archived)', ''),
 'UI_UX_BUILDING_MANUAL': ('dated field notes on menu highlight and password show/hide', '§10.9 two dated field notes on menu highlight and password show/hide, not standing rules. Addition only (previous version archived)', ''),
 'AUTH_MANUAL': ('dated field notes on emailed sign-in links', 'Security Best Practices: four dated field notes on emailed sign-in links, not standing rules; the kit\'s `GET /api/auth/confirm` route is unchanged and unruled. Addition only (previous version archived)', 'K-16'),
 'QA_PLAYBOOK': ('evidence layers, business validation kept apart, regression and release pointers', '§4 a gating decision is asked once, with a recommendation; §8 evidence layers and faithful stand-ins; §11 technical closure is not business validation, and prototype dispositions are a separate set; §13 and §15 pointers; §19 the regression component of every QAM; §29 secrets in link addresses and the release gate for a real source file (previous version archived)', 'SA-2; AMENDED-v1'),
 'ARCHITECT_PLAYBOOK': ('pointers for prototypes, gating decisions and functionality to preserve', '§1 Core Responsibilities: pointers for prototypes, for how a gating Director decision is asked, and for the functionality a contract must name as preserved. No existing text changed (previous version archived)', 'SA-2'),
 'ENGINEER_PLAYBOOK': ('engineering handoff evidence and the commit kit', '§17 "Engineering Handoff Evidence and the Commit Kit": production-build journey walk, build proof, commit kit with rehearsal bounded to disposable, isolated clones; pointers; the Engineer\'s part in regression. No existing text changed (previous version archived)', 'K-17, SA-2'),
 'SOFTWARE_FACTORY_PLAYBOOK': ('one lab per module as default practice, prototype and business-validation pointers', '§2.5 one lab per module as the default operating practice, with Director discretion, and a pointer that agreement between AI seats does not establish business-domain correctness; §2 a note that prototypes precede the phase that consumes them and are not modules. No item renumbered (previous version archived)', 'K-02'),
 'TESTING_PLAYBOOK': ('pointers for stand-ins, build proof and expected amounts, regression ownership', '§3.2 pointers for provider stand-ins, build proof and independently derived expected amounts; who owns the durable tests and who owns the regression plan. No existing text changed (previous version archived)', 'SA-2')}
TPL_LOG = '25 → 28 files: field additions in 14 existing files, three new regression templates under `REGRESSION/`, the set label reworded in all existing files; standing requirements QAM-SR v1.0 unchanged. Approved by the Director; QA Lead review pending. Set v0.3 archived at `_ARCHIVE/QAM_TEMPLATES_v0_3/`'
PURPOSE_OLD, PURPOSE = 'Mandatory module QAM and accepted _templates/QAM set', 'Mandatory module QAM with its regression component; the _templates/QAM set (v0.4)'
D_ROW = [x for x in read(RUN + 'UPDATE_MAP_WORDING/D_PROTOTYPING_PLAYBOOK.md').split('\n') if x.startswith('| MANIFEST row')][0].split('`')[1].replace('\\|', '|').replace('<EXECUTION-DATE>', date)
def log_row(name, ver, text, ids):
    L = read('CHANGELOG.md').split('\n'); need(not any(x.startswith('| %s | %s v%s |' % (date, name, ver)) for x in L), 'CHANGELOG row exists')
    k = max(i for i, x in enumerate(L) if x.startswith('| 20')); L.insert(k + 1, '| %s | %s v%s | %s | %s |' % (date, name, ver, text, ids))
    L[2] = L[2].replace('**Date:** 2026-10-18', '**Date:** ' + date); need('**Date:** ' + date in L[2], 'CHANGELOG header'); write('CHANGELOG.md', '\n'.join(L))
def manifest(fn):
    L = read('MANIFEST.md').split('\n'); fn(L); L[2] = L[2].replace('**Date:** 2026-10-18', '**Date:** ' + date); need('**Date:** ' + date in L[2], 'MANIFEST header'); write('MANIFEST.md', '\n'.join(L))
def same_blob(arch, path):
    a, b, c = git('hash-object', arch), git('rev-parse', ':' + arch), git('rev-parse', '%s:%s' % (BASE, path)); need(a == b == c, 'archive differs: ' + arch); return c
def landed(p): need(git('show', 'HEAD:' + p) == FILES[p].rstrip('\n'), 'committed text differs from the approved text: ' + p)

FILES = A.build('.', RUN, BASE, date)
def step_1():
    allow = re.compile(r'^(_AUDIT/SYNC_2026-12-24_cyber-pharma-field-learnings/|session_2026-12-24\.md$|RECOVERY\.md$|agent_docs/(RESPONSES|SESSIONS)/response_2026-12-24_)'); p = []
    for x in dirty():
        q = x[3:].strip('"')
        if q.startswith('_INBOX/') or (x[1] == 'D' and re.match(r'session_2026-(07-07|07-08|07-12|08-05|08-10|09-26)\.md$', q)): continue
        need(allow.match(q), 'unexplained dirty path: ' + x); p.append(q)
    rec = [x for x in p if x == 'RECOVERY.md' or x.startswith('session_')]; exact = [x for x in p if x not in rec]
    git('-c', 'core.autocrlf=false', 'add', '--', *exact); git('add', '--', *rec)
    for x in exact: need(git('rev-parse', ':' + x) == git('hash-object', '--no-filters', x), 'bytes changed on staging: ' + x)
    commit('chore(sync): run-state checkpoint [2026-12-24]', p)
def step_1a():
    s = ['session_2026-%s.md' % x for x in ('07-07', '07-08', '07-12', '08-05', '08-10', '09-26')]; need(not any(Path(x).exists() for x in s), 'a session file is back'); git('rm', '-q', '--cached', '--', *s)
    commit('chore(housekeeping): remove six historical root session files [K-19]', s); need(git('show', '--name-status', '--format=', 'HEAD').split('\n') == ['D\t' + x for x in s], 'housekeeping commit')
def step_doc(k):
    if k == 0: p, o, n = A.NEW, None, '1.0'
    else: p, o, n = A.DOCS[k - 1][:3]
    name = Path(p).stem; tree_ok(); summ, text, extra = S[name]; paths = [p, 'MANIFEST.md', 'CHANGELOG.md']; ids = fmt(IDS[name])
    print('%s %s -> %s, %d IDs' % (name, o, n, len(IDS[name])))
    if o:
        live = re.search(r'\*\*Version:\*\* (\S+)', read(p)).group(1); need(live == o, 'live version %s' % live)
        arch = '_ARCHIVE/%s_v%s.md' % (name, live.replace('.', '_')); need(not Path(arch).exists(), 'archive exists'); shutil.copyfile(p, arch); paths.append(arch)
    write(p, FILES[p])
    v, d, s = re.search(r'^> \*\*Version:\*\* (\S+) · \*\*Date:\*\* (\S+) · \*\*Status:\*\* (.+)$', read(p), re.M).groups(); need((v, d) == (n, date), 'header')
    def m(L):
        if not o:
            k_ = next(i for i, x in enumerate(L) if x.startswith('| QAM_PLAYBOOK | 1')); need(L[k_ - 1].startswith('| FRONTEND_FIRST_PLAYBOOK |'), 'MANIFEST order'); L.insert(k_, D_ROW); return
        k_ = next(i for i, x in enumerate(L) if x.startswith('| %s | %s | 2026-10-18 |' % (name, o))); L[k_] = L[k_].replace('| %s | %s | 2026-10-18 | %s |' % (name, o, s), '| %s | %s | %s | %s |' % (name, v, d, s)); need('| %s | %s | %s |' % (name, v, d) in L[k_], 'MANIFEST row')
        if name == 'QAM_PLAYBOOK': need(PURPOSE_OLD in L[k_], 'purpose'); L[k_] = L[k_].replace(PURPOSE_OLD, PURPOSE)
    manifest(m); log_row(name, n, text, ids + ('; ' + extra if extra else ''))
    git('add', '--', *paths)
    if o: print('  archive blob = BASE blob:', same_blob(arch, p))
    commit('docs(%s): v%s - %s [%s]' % (name, n, summ, ids + ('; ' + extra if extra else '')), paths); landed(p); tree_ok()
def step_3():
    tree_ok(); old = [x for x in git('ls-tree', '-r', '--name-only', BASE, A.T.rstrip('/')).split('\n')]; arch = ['_ARCHIVE/QAM_TEMPLATES_v0_3/' + x[len(A.T):] for x in old]
    for a, b in zip(arch, old): Path(a).parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(b, a)
    new = old + A.NEWTPL; need(len(old) == 25 and len(new) == 28, 'counts')
    for x in new: write(x, FILES[x])
    ids = fmt(IDS['TEMPLATES']); log_row('QAM template set', '0.4', TPL_LOG, ids + '; K-18, SA-1, SA-2; AMENDED-v1'); paths = new + arch + ['CHANGELOG.md']; git('add', '--', *paths)
    for a, b in zip(arch, old): same_blob(a, b)
    print('  25 template archives equal their BASE blobs')
    commit('docs(QAM-TEMPLATES): set v0.4 - field additions and regression templates, set v0.3 archived [%s; K-18, SA-1, SA-2; AMENDED-v1]' % ids, paths); [landed(x) for x in new]; tree_ok()
def step_4(): Path('_INBOX/.gitkeep').touch(); git('add', '--', '_INBOX/.gitkeep'); commit('chore(sync): add _INBOX/.gitkeep [2026-12-24]', ['_INBOX/.gitkeep'])
def step_5():
    tree_ok(); r = subprocess.run([sys.executable, '-I', '-X', 'utf8', RUN + 'TOOLS/manifest_scan.py', '.', '--write', date], capture_output=True, encoding='utf-8'); print(r.stdout.split('\n== dependency')[0]); need('all derived fields equal the scan' in r.stdout and r.returncode == 0, 'scan ' + r.stdout[:1500] + r.stderr)
    git('add', '--', 'MANIFEST.md'); commit('docs(MANIFEST): recompute derived fields [2026-12-24]', ['MANIFEST.md'])
order = ['1', '1a'] + ['2.%d' % i for i in range(14)] + ['3', '4', '5']
for st in order[order.index(first):order.index(last) + 1]:
    print('\n== step %s' % st)
    if st == '1': step_1()
    elif st == '1a': step_1a()
    elif st.startswith('2.'): step_doc(int(st[2:]))
    else: {'3': step_3, '4': step_4, '5': step_5}[st]()
