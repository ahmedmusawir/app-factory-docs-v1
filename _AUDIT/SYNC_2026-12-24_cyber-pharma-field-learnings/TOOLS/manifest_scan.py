"""MANIFEST derived fields, computed from disk: live-doc count, dependency map (from the headers), appendix (names in a body that the header does not declare).
Usage: python -I -X utf8 manifest_scan.py <repo root> [--check] [--write <date>]
--check compares the stated tables with the computed ones; --write updates MANIFEST.md."""
import re, sys
from pathlib import Path
root = Path(sys.argv[1]); TIERS = ['01_CONSTITUTION', '02_PIPELINE_AGENTS', '03_BUILD_METHODOLOGY', '04_REFERENCE_MANUALS', '05_DESIGN_SYSTEM']
docs = {p.stem: p.read_text(encoding='utf-8') for t in TIERS for p in sorted((root / t).glob('*.md'))}; N = len(docs)
rx = {n: re.compile(r'(?<![A-Z_])' + n + r'(?![A-Z_])') for n in docs}
def declared(n):
    # BIM_PLAYBOOK declares its governing document in "Governed by" on the same header line; the MANIFEST counts it as declared
    line = next(x for x in docs[n].split('\n')[:12] if '**Pairs with:**' in x); g = line.find('**Governed by:**')
    line = line[g if g >= 0 else line.find('**Pairs with:**'):]
    return {k for k in docs if k != n and rx[k].search(line)}
dec = {n: declared(n) for n in docs}
ref = {n: sorted(k for k in docs if n in dec[k]) for n in docs}
app = {n: sorted(k for k in docs if k != n and k not in dec[n] and rx[k].search(docs[n])) for n in docs}
mf = root / 'MANIFEST.md'; man = mf.read_text(encoding='utf-8')
rows = {m.group(1): m.group(0) for m in re.finditer(r'^\| ([A-Z][A-Z0-9_]+) \| \d[^\n]*\|$', man, re.M)}
map_rows = ['| %s | %s | %d |' % (n, ', '.join(ref[n]) or 'none declared', len(ref[n])) for n in sorted(docs)]
app_rows = ['| %s | %s |' % (n, ', '.join(app[n])) for n in sorted(docs) if app[n]]
def table(text, head):
    L = text.split('\n'); i = next(k for k, x in enumerate(L) if x.startswith(head)); j = i + 2
    while j < len(L) and L[j].startswith('|'): j += 1
    return L, i + 2, j
H1, H2 = '| Doc | ← Referenced by', '| Mentioning doc |'
if '--write' in sys.argv:
    date = sys.argv[sys.argv.index('--write') + 1]
    L, a, b = table(man, H1); L[a:b] = map_rows; L, a, b = table('\n'.join(L), H2); L[a:b] = app_rows; man = '\n'.join(L)
    for rxs, new in ((r'Master index of \d+ live tier documents', 'Master index of %d live tier documents' % N), (r'## The \d+ Live Docs', '## The %d Live Docs' % N), (r'Scanned \d+ tier-document bodies on \d{4}-\d\d-\d\d', 'Scanned %d tier-document bodies on %s' % (N, date))):
        man, c = re.subn(rxs, new, man); assert c == 1, rxs
    mf.write_text(man, encoding='utf-8', newline='\r\n')
print('live tier documents on disk: %d; MANIFEST rows: %d' % (N, len(rows)))
for s in re.findall(r'Master index of \d+[^.]*|## The \d+ Live Docs|Scanned \d+ tier-document bodies on [\d-]+', man): print('stated:', s)
bad = 0
for n in sorted(docs):
    c = [x.strip() for x in rows[n].strip('|').split('|')] if n in rows else None
    h = re.search(r'\*\*Version:\*\* (.+?) · \*\*Date:\*\* (\S+) · \*\*Status:\*\* (.+)', docs[n])
    if not c or (c[1], c[2], c[3]) != h.groups() or {x.strip() for x in c[5].split(',')} != dec[n]: bad += 1; print('ROW DIFFERS FROM HEADER:', n, c and c[1:4], h.groups())
for head, want, name in ((H1, map_rows, 'dependency map'), (H2, app_rows, 'appendix')):
    L, a, b = table(man, head); got = L[a:b]
    if got != want:
        bad += 1; print('%s differs from the scan:' % name); [print('  stated  ', x) for x in got if x not in want]; [print('  computed', x) for x in want if x not in got]
        if sorted(got) == sorted(want): print('  (order only)')
print('RESULT:', 'all derived fields equal the scan' if not bad else '%d difference(s)' % bad)
if '--write' in sys.argv or '--check' in sys.argv:
    print('\n== dependency map =='); print('\n'.join(map_rows)); print('\n== appendix =='); print('\n'.join(app_rows))
