"""Build the approved text of every touched file from the BASE blobs plus the approved rows.
Usage (import): files = build(repo, run_dir, base_sha, date)  ->  {path: text with LF line ends}
Every anchor is asserted at its BASE line; any mismatch stops the program. Text comes only from the
frozen wording files, UPDATE_MAP_AMENDED-v1.md and PROPOSED_CONTENT/."""
import re, subprocess
from pathlib import Path

B3, AG, RM, DS, C1 = '03_BUILD_METHODOLOGY/', '02_PIPELINE_AGENTS/', '04_REFERENCE_MANUALS/', '05_DESIGN_SYSTEM/', '01_CONSTITUTION/'
T = B3 + '_templates/QAM/'
NEW = B3 + 'PROTOTYPING_PLAYBOOK.md'
NEWTPL = [T + 'REGRESSION/REGRESSION_%s.md' % x for x in ('PLAN', 'MATRIX', 'RESULTS')]
# path, old version, new version, Version History anchor line, 'after' or 'before', wording file
DOCS = [
 (RM + 'STRIPE_SUBSCRIPTIONS_PLAYBOOK.md', '1.2', '1.3', 611, 'after'),
 (B3 + 'DEPLOYMENT_PLAYBOOK.md', '1.0', '1.1', 90, 'after'),
 (B3 + 'RRM_PLAYBOOK.md', '1.0', '1.1', 144, 'after'),
 (B3 + 'QAM_PLAYBOOK.md', '1.0', '1.1', 263, 'after'),
 (RM + 'DATABASE_MANUAL.md', '1.2', '1.3', 1162, 'after'),
 (RM + 'STATE_MANAGEMENT_MANUAL.md', '1.3', '1.4', 1111, 'after'),
 (DS + 'UI_UX_BUILDING_MANUAL.md', '1.5', '1.6', 1855, 'before'),
 (RM + 'AUTH_MANUAL.md', '1.5', '1.6', 1374, 'after'),
 (B3 + 'QA_PLAYBOOK.md', '1.2', '1.3', 1791, 'after'),
 (AG + 'ARCHITECT_PLAYBOOK.md', '2.3', '2.4', 617, 'before'),
 (AG + 'ENGINEER_PLAYBOOK.md', '1.3', '1.4', 1604, 'before'),
 (C1 + 'SOFTWARE_FACTORY_PLAYBOOK.md', '1.4', '1.5', 941, 'before'),
 (B3 + 'TESTING_PLAYBOOK.md', '2.2', '2.3', 1630, 'after')]
OLD_LABEL = 'TEMPLATE SET v0.3 — QA LEAD ACCEPTED WITH EXACT AMENDMENTS (Fable, 2026-10-14); AMENDMENTS ARCHITECT-VERIFIED; INSTALLATION REQUIRES THE APPROVED DOCSET SYNC.'

def blocks(path):
    """{row id or None: [block text, ...]} for one wording file."""
    out, row, L, i = {}, None, path.read_text(encoding='utf-8').split('\n'), 0
    while i < len(L):
        m = re.match(r'^#{1,6} (?:Row ([A-Za-z0-9-]+))?', L[i])
        if m: row = m.group(1)
        if L[i].strip() == '<<<BEGIN':
            j = i + 1
            while L[j].strip() != 'END>>>': j += 1
            label = L[i - 1].strip()
            out.setdefault(row, []).append((label, '\n'.join(L[i + 1:j]))); i = j
        i += 1
    return out

def build(repo, run, base, date):
    repo, run = Path(repo), Path(run); W = run / 'UPDATE_MAP_WORDING'
    git = lambda *a: subprocess.run(['git', '-C', str(repo), *a], capture_output=True, check=True).stdout
    src = lambda p: git('show', '%s:%s' % (base, p)).decode('utf-8')
    bk = {}
    for f in sorted(W.glob('C_*.md')) + [W / 'Q_SCOPE_AMENDMENT_01.md', run / 'UPDATE_MAP_AMENDED-v1.md']:
        for r, v in blocks(f).items():
            key = r if r else (f.name, None)
            assert key not in bk, key
            bk[key] = v
    used = set()
    def t(row, n=0):
        used.add((row, n)); return bk[row][n][1].replace('<EXECUTION-DATE>', date)

    class Doc:
        def __init__(s, p):
            s.p = p; s.L = src(p).split('\n'); s.aft = {}; s.bef = {}; s.n = 0
        def at(s, n, anchor):
            assert anchor in s.L[n - 1], '%s:%d lacks %r' % (s.p, n, anchor[:80])
        def para(s, n, anchor, *txt):            # new paragraph(s): one blank line, then the block
            s.at(n, anchor); assert s.L[n] == '', '%s:%d is not blank' % (s.p, n + 1)
            for x in txt: s.aft.setdefault(n, []).extend([''] + x.split('\n')); s.n += 1
        def raw(s, n, anchor, *txt):             # block lands directly below the line, as written
            s.at(n, anchor)
            for x in txt: s.aft.setdefault(n, []).extend(x.split('\n')); s.n += 1
        def before(s, n, anchor, txt): s.at(n, anchor); s.bef.setdefault(n, []).extend(txt.split('\n')); s.n += 1
        def tail(s, n, anchor, txt):             # same paragraph; the block starts with its own space
            assert s.L[n - 1].endswith(anchor), '%s:%d tail' % (s.p, n); assert txt.startswith(' ')
            s.L[n - 1] += txt; s.n += 1
        def span(s, n, old, new):
            assert s.L[n - 1].count(old) == 1, '%s:%d span %r x%d' % (s.p, n, old[:60], s.L[n - 1].count(old))
            s.L[n - 1] = s.L[n - 1].replace(old, new); s.n += 1
        def text(s):
            o = []
            for i, x in enumerate(s.L, 1): o += s.bef.get(i, []) + [x] + s.aft.get(i, [])
            return '\n'.join(o)

    D = {}
    def doc(p): return D.setdefault(p, Doc(p))

    d = doc(RM + 'STRIPE_SUBSCRIPTIONS_PLAYBOOK.md')
    d.para(429, '**Lesson:** Webhook-driven systems need always-on infrastructure.', t('STRIPE-01'))
    d.para(435, 'TESTING_PLAYBOOK owns the matrix; commerce, subscription and API manuals refer to it.', t(('C_STRIPE_SUBSCRIPTIONS_PLAYBOOK.md', None)))

    d = doc(B3 + 'DEPLOYMENT_PLAYBOOK.md')
    old38 = [x for x in (W / 'C_DEPLOYMENT_PLAYBOOK.md').read_text(encoding='utf-8').split('\n') if x.startswith('| Doctrine Hub synchronization')][0]
    assert d.L[37] == old38; d.span(38, old38, t('DEP-02'))
    d.para(63, 'every deployment names a rollback or recovery plan suited to the changed surfaces, its operator and its evidence.', t('DEP-01'))

    d = doc(B3 + 'RRM_PLAYBOOK.md')
    d.para(87, 'Product, execution, evidence and closeout identities are preserved separately.', t('RRM-01'))
    d.tail(97, 'A closed reviewer session does not invalidate the report or require resuming the same model instance.', t('RRM-06'))
    d.para(105, 'Required final live validation runs against the final candidate after outstanding failures are resolved and the QA Lead authorizes it.', t('RRM-02'))
    d.tail(107, 'is not a capability proved by that pilot.', t('RRM-03'))
    d.para(107, 'RRM-001', t('RRM-04'))
    d.tail(113, 'a product change found at cleanup returns through QA, never buried in cleanup or closeout.', t('RRM-05'))

    d = doc(B3 + 'QAM_PLAYBOOK.md')
    q00 = re.search(r'Exact replacement of the clause after the dash: "([^"]+)"', (W / 'C_QAM_PLAYBOOK.md').read_text(encoding='utf-8')).group(1)
    d.span(8, 'accepted by the QA Lead (ACCEPT WITH EXACT AMENDMENTS, 2026-10-14) with standing requirements QAM-SR v1.0; set version recorded in its `README.md`.', q00)
    d.para(47, 'not what the acceptance criteria ought to become after building it.', t('QAM-01'), t('QAM-02'))
    d.para(57, 'Plan amendments alone cannot modify a contract.', t('QAM-03'))
    d.raw(76, '| `QAM/QAM_EXECUTION_REPORT.md` and `AC_EVIDENCE_MATRIX.md` | Executor measurements and per-AC evidence |', t('QAM-R1'))
    d.para(99, 'there must be no long custom kickoff prompt containing missing operating rules.', t('QAM-04'))
    q5 = t('QAM-05').split('\n'); assert d.L[117][:-1] == q5[0][:-1] and d.L[117][-1] == '.' and q5[0][-1] == ';'
    d.span(118, d.L[117], q5[0]); d.raw(118, 'independent QA;', '\n'.join(q5[1:]))
    d.para(139, 'never choose one by habit.', t('QAM-06'), t('QAM-07'))
    d.para(141, 'Identify what cannot yet be tested.', t('QAM-08'), t('QAM-09'), t('QAM-R2'))
    d.para(151, 'Contract errata follow their separate Architect/Director authority.', t('QAM-10'))
    d.para(153, 'Do not confuse tested product SHA, QA execution HEAD and evidence/closeout commit.', t('QAM-11'))
    d.para(157, 'not an automatic requirement to reinstall everything for every future module.', t('QAM-12'))
    d.para(159, 'existence checks prevent empty diffs or greps over nonexistent paths from passing vacuously.', t('QAM-13'))
    d.span(161, "unless the plan's stop conditions require otherwise." if "plan's stop" in d.L[160] else 'unless the plan’s stop conditions require otherwise.', t('QAM-15b'))
    d.para(163, 'No self-certification.', t('QAM-R3'))
    d.para(165, 'never fake an unattended run. Count those touches accurately.', t('QAM-S1'), t('QAM-14'))
    d.para(182, 'Resume from preserved state after resolution rather than silently repeating the campaign.', t('QAM-15'))
    d.para(186, 'nor waive a release-blocking issue without the governing disposition.', t('QAM-16'))
    d.para(188, 'Preserve all prior attempts.', t('QAM-17', 0), t('QAM-R4'))
    d.tail(190, 'it is not a capability proved by that pilot.', t('QAM-17', 1))
    d.para(202, 'if unavoidable, declare its temporary path and cleanup before use.', t('QAM-19'))
    d.para(210, 'No reconstructing a missing letter from another seat', t('QAM-20'))
    d.para(220, 'Protected recovery/session files require their own authority.', t('QAM-21'))
    d.para(222, 'cleanup acceptance and Gate D remain separate claims.', t('QAM-22'), t('QAM-R5'))
    d.para(224, 'Gate D is separately scoped and authorized when required.', t('QAM-23'))
    d.para(247, 'Zero interventions is a target, not a reason to suppress an access problem.', t('QAM-24'))
    d.tail(255, 'and the Director never has to assemble an ad hoc QA package.', t('QAM-R6'))

    d = doc(RM + 'DATABASE_MANUAL.md'); d.at(935, 'CREATE INDEX CONCURRENTLY idx_orders_email ON orders(contact_email);'); d.para(936, '```', t('DB-01'))
    d = doc(RM + 'STATE_MANAGEMENT_MANUAL.md'); d.at(1088, "(items) => console.log('Cart changed:', items)"); d.para(1090, '```', t('STATE-01'))
    d = doc(DS + 'UI_UX_BUILDING_MANUAL.md'); assert d.L[1798] == ''; d.before(1800, '**End of Manual**', t('UIUX-01') + '\n')
    d = doc(RM + 'AUTH_MANUAL.md'); d.para(1166, '- [ ] CSRF tokens implemented (if needed)', t('AUTH-01'))

    d = doc(B3 + 'QA_PLAYBOOK.md')
    d.para(229, '**The Operator owns the release decision.**', t('QA-01'))
    d.para(357, '- Never infer root cause when the evidence only proves a symptom.', t('QA-02'))
    d.para(663, 'QA cannot issue a verdict because required evidence', t('QA-03'))
    d.para(769, 'Gate D verifies the actual deployed revision.', t('QA-04'))
    d.para(972, 'This protocol is the default for accessibility and evidence quality.', t('QA-05'))
    d.para(1166, 'Not merely larger.', t('QA-07'))
    d.para(1488, '- treat unexpected cross-tenant access as Critical until disproven.', t('QA-06'))

    doc(AG + 'ARCHITECT_PLAYBOOK.md').para(56, '| **Handoff Prep** | Package everything Designer needs to start |', t('ARCH-01'), t('ARCH-02'), t('ARCH-03'))
    doc(AG + 'ENGINEER_PLAYBOOK.md').para(1385, 'only after QA Lead certification and Director release (see QAM_PLAYBOOK §3 and DEPLOYMENT_PLAYBOOK §3).', t('ENG-01'), t('ENG-02'), t('ENG-03'))
    d = doc(C1 + 'SOFTWARE_FACTORY_PLAYBOOK.md')
    d.para(185, '> **Phase 0 — Recon precedes everything:**', t('SFP-02'))
    d.para(208, '6. **Gate Q is mandatory for all code-bearing modules.**', t('SFP-03'))
    d.para(212, 'Preserve product, execution, evidence and closeout identities separately.', t('SFP-01'))
    doc(B3 + 'TESTING_PLAYBOOK.md').para(621, "it's probably weak by design.", t('TEST-01'), t('TEST-02'))

    # header line and Version History row
    for p, o, n, ln, how in DOCS:
        d = D[p]; h = next(i for i in range(1, 8) if d.L[i - 1].startswith('> **Version:** ' + o + ' · **Date:** 2026-10-18 ·'))
        d.span(h, '> **Version:** %s · **Date:** 2026-10-18 ·' % o, '> **Version:** %s · **Date:** %s ·' % (n, date))
        wf = (W / ('C_' + p.split('/')[-1])).read_text(encoding='utf-8').split('\n')
        rows = [x.strip().strip('`').strip() for x in wf if x.strip().strip('`').strip().startswith('| %s | <EXECUTION-DATE> |' % n)]
        row = rows[-1].replace('<EXECUTION-DATE>', date)
        if p.endswith('/QA_PLAYBOOK.md'):
            a = 'IDs: IN-2026-12-24-016, -019, -072, -082, -094, -099, -106, -111 |'; assert row.count(a) == 1; row = row.replace(a, t('AM1-d'))
        d.at(ln, '| ' + o) if d.L[ln - 1].startswith('| ' + o) else d.at(ln, o)
        if how == 'after': assert not d.L[ln].startswith('|'), p; d.raw(ln, '|', row)
        else: assert d.L[ln - 2].startswith('|-') or d.L[ln - 2].startswith('| -') or set(d.L[ln - 2]) <= set('|-: '), p; d.before(ln, '|', row)

    # template set
    tpl = [x for x in git('ls-tree', '-r', '--name-only', base, T.rstrip('/')).decode().split('\n') if x]
    assert len(tpl) == 25; cnt = 0; lab = t('TPL-R4')
    for p in tpl:
        d = doc(p)
        for i, x in enumerate(d.L): cnt += x.count(OLD_LABEL); d.L[i] = x.replace(OLD_LABEL, lab)
    assert cnt == 47, cnt
    X = lambda f: D[T + f]
    d = X('README.md')
    d.span(4, 'Template set **v0.3**. Governing playbook: **QAM_PLAYBOOK v1.0**. QA behavior was accepted', t('TPL-R1'))
    d.raw(5, 'source acceptance alone is not installation verification.', t('TPL-R2'))
    d.raw(41, '| `QAM_EXECUTION_REPORT.md` · `AC_EVIDENCE_MATRIX.md` | QA Executor |', t('TPL-12a'))
    d.span(95, 'approves the retest scope → Director releases (RELEASED FOR Q4)', t('TPL-14c'))
    for k, (lbl, _) in enumerate(bk['TPL-R5']):
        f = lbl.rstrip(':'); x = X(f); assert x.L[2].startswith('> ') and x.L[2] == x.L[2].rstrip(), f; x.L[2] += ' ' + t('TPL-R5', k); x.n += 1
    d = X('QAM_PREFLIGHT.md')
    d.raw(5, '**Results file:** `evidence/preflight/<<attempt>>/PREFLIGHT_RESULTS.txt`', t('TPL-01c'))
    b = t('TPL-01a').split('\n'); k = next(i for i, x in enumerate(b) if x.startswith('| PF-0.7 ')); b.insert(k + 1, t('TPL-01b'))
    assert b[-1] == ''; d.before(9, '## Section 1 — Repository and identity (playbook §8 check 1)', '\n'.join(b))
    X('QAM_RISK_REQUIREMENTS.md').raw(71, '| Cost-bearing calls |', t('TPL-02a'), t('TPL-02b'))
    d = X('QAM_TEST_PLAN.md')
    d.raw(26, '| T-01 |', t('TPL-03b'), t('TPL-03c'), t('TPL-03d'))
    d.raw(33, '| Regression suite `<<name>>` |', t('TPL-12b'))
    m = re.search(r'\*\*Anchor \(exact, L47\):\*\* "(.*)"\n', (W / 'C_QAM_TEMPLATES.md').read_text(encoding='utf-8')).group(1)
    assert d.L[46] == m; d.span(47, m, t('TPL-13'))
    d.raw(65, '| none | | | | |', t('TPL-03a'), t('TPL-11a'))
    d = X('QAM_APPROVAL.md')
    d.raw(16, "| Transcribed by (only if the QA Lead's exact text was transcribed on instruction)", t('TPL-04a'))
    d.span(42, '| Director release for Q4 (reference, date) |', t('TPL-14d'))
    d.span(46, "the QA Lead's retest-scope approval and the Director's release (`QAM_ENTRY.md` §5).", t('TPL-14e'))
    d.raw(46, '`RELEASED FOR Q4` requires all three:', t('TPL-04b'))
    d = X('FINDINGS.md')
    f = t('TPL-05b').split('\n'); cell = t('TPL-05a'); assert len(f) == 3
    assert d.L[6] + ' Found by (layer) |' == f[0] and d.L[7] + '---|' == f[1] and d.L[8].replace('| F-01 |', '| %s |' % cell, 1) + ' `<<…>>` |' == f[2]
    d.L[6:9] = f; d.n += 1
    d.span(19, '| F-01 |', '| %s |' % cell)
    d.raw(11, 'A finding whose grading depends on an unresolved contract question is `ADJUDICATE`', t('TPL-05c'))
    d.span(42, '| Q4 release — state `RELEASED FOR Q4` | Director |', t('TPL-14h'))
    X('QAM_CERTIFICATION.md').raw(33, 'Known risk accepted (if `PASS WITH KNOWN RISK`): NOT RECORDED', t('TPL-06'), t('TPL-12d'))
    X('QAM_CLEANUP_REPORT.md').raw(43, '| Disposable generated debris', t('TPL-07a'), t('TPL-07b'))
    X('QAM_MANIFEST.md').raw(41, '| `<<…>>` | `<<…>>` | CLAIM: `<<…>>` | `<<path>>` | `<<AC-nnn>>` |', t('TPL-08'))
    d = X('HANDOFFS/ENGINEERING_HANDOFF.md')
    d.raw(13, 'Every AC in the frozen contract has a row', t('TPL-09a')); d.raw(19, '```', t('TPL-12e'))
    d.raw(31, '| `<<…>>` | `<<…>>` | `<<Architect / QA Lead / Director>>` |', t('TPL-09b'))
    d = X('QAM_EXECUTION_REPORT.md')
    d.span(15, '| Director release present (`QAM_APPROVAL.md` §3; for Q4: §4) |', t('TPL-14f')); d.span(17, '; Director Q4 release present |', t('TPL-14g'))
    d.raw(47, 'Actual sign-in counts per role: NOT RECORDED.', t('TPL-11b'))
    d.raw(76, '| Director touches by purpose · helper corrections', t('TPL-10a'), t('TPL-10b'), t('TPL-12c'))
    X('QAM_PACKAGING.md').raw(30, '| `QAM_EXECUTION_REPORT.md`, `AC_EVIDENCE_MATRIX.md`, `FINDINGS.md` |', t('TPL-12f'))
    d = X('QAM_ENTRY.md')
    d.span(72, "| Director | Report that the QA Lead's Q4 scope approval exists (`QAM_APPROVAL.md` §4) and the Director's release is missing. Do not start Q4. |", t('TPL-14a'))
    d.span(73, "; the Director's release reference.", t('TPL-14b'))
    X('QAM_STATE.md').span(51, '| | Director | → `RETEST SCOPE APPROVED — NOT RELEASED` → `RELEASED FOR Q4` | repaired candidate `<<…>>`; Q4 scope approval + release |', t('TPL-14i'))
    # AMENDED-v1, rows a to c: old text is read from the amendment itself
    am = (run / 'UPDATE_MAP_AMENDED-v1.md').read_text(encoding='utf-8')
    for r, f, n in (('AM1-a1', 'QAM_ENTRY.md', 33), ('AM1-a2', 'QAM_ENTRY.md', 35), ('AM1-b2', 'QAM_ENTRY.md', 35), ('AM1-b1', 'QAM_ENTRY.md', 37), ('AM1-b3', 'QAM_APPROVAL.md', 3), ('AM1-b4', 'QAM_APPROVAL.md', 3)):
        old = re.search(r'### Row %s .*?~~~~\n(.*?)\n~~~~' % r, am, re.S).group(1); X(f).span(n, old, t(r))
    X('QAM_APPROVAL.md').raw(23, '| Plan identity: `QAM_TEST_PLAN.md` SHA-256 after amendments | NOT RECORDED |', t('AM1-c'))

    out = {p: d.text() for p, d in D.items()}
    for p in [NEW] + NEWTPL: out[p] = (run / 'PROPOSED_CONTENT' / p).read_text(encoding='utf-8').replace('<EXECUTION-DATE>', date)
    # every block is either used or on the list of text that must not land
    allb = {(r, i) for r, v in bk.items() for i in range(len(v))}; rest = allb - used
    print('blocks in the wording files: %d; landed: %d; not landed:' % (len(allb), len(used))); [print('  ', x) for x in sorted(rest, key=str)]
    return out

if __name__ == '__main__':
    import sys
    files = build(*sys.argv[1:5]); print('files built:', len(files))
    if len(sys.argv) > 5:
        for p, x in files.items():
            q = Path(sys.argv[5]) / p; q.parent.mkdir(parents=True, exist_ok=True); q.write_text(x, encoding='utf-8', newline='\n')
