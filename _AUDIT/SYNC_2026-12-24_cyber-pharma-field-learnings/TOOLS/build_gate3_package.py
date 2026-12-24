"""Step 1 checks and the Gate 3 input ZIP. Usage: python -I -X utf8 build_gate3_package.py <repo> <run_rel> <out_zip>"""
import hashlib, re, subprocess, sys, zipfile
from pathlib import Path
repo, rel, out = Path(sys.argv[1]).resolve(), sys.argv[2], Path(sys.argv[3]); R = repo/rel
sha = lambda b: hashlib.sha256(b).hexdigest()
git = lambda *a: subprocess.run(["git","-C",str(repo),*a],capture_output=True,text=True,encoding="utf-8").stdout
M = (R/"UPDATE_MAP.md").read_text(encoding="utf-8"); ok = []
def chk(n, c, d=""): ok.append(bool(c)); print(("PASS" if c else "FAIL"), n, d)
st = next(l for l in M.split("\n") if l.startswith("| Status |")); g2 = [l for l in M.split("\n") if l.startswith("- [x] Gate 2 — this map")]
chk("a status", re.search(r"APPROVED \(Gate 2, \d{4}-\d\d-\d\d \d\d:\d\d", st)); chk("b gate 2 line", len(g2)==1 and "MAP FROZEN" in g2[0]); print(st); print(g2[0])
W = R/"UPDATE_MAP_WORDING"; land = " ".join(b for f in W.glob("C_*.md") for b in re.findall(r"<<<BEGIN\n(.*?)\nEND>>>", f.read_text(encoding="utf-8"), re.S))
norm = lambda x: re.sub(r"\s+"," ",x.replace("`","").replace("**","")); land = norm(land)
need = ["from then on the receipt is the record.","Verify successful archival before removing the repository copy.","each named as an instance of one of the eight stop types:","Explicit Director stop instructions and existing authority, safety, privacy, evidence and effects limits remain binding.","stop the affected activity and escalate rather than assuming permission.","One lab per module is the default operating practice.","without prematurely initiating the next module.","No repeated Director release is required for previously authorized retest activities","require appropriate renewed authorization.","The QA Lead reviews the classification and determines proportionate independent verification.","The Director provides final written acceptance.","approved browser tests, including Playwright where applicable","does not independently authorize deployment of an uncertified product","RUL-16","campaign reference K-14","RUL-17","campaign reference K-20"]
miss = [x for x in need if x not in land]; rows = [r for r in ("QAM-15b","TPL-13","TPL-14a","TPL-14i","QAM-S1","DEP-02","QAM-R1") if r not in M]
chk("c amendments", not miss and not rows, f"{len(need)} passages in the landing text the map names; missing {miss+rows}")
K = M[M.index("\n## K. "):M.index("\n## L. ")]; chk("d no unruled CONFLICT", not re.search(r"\bCONFLICT\b|BLOCKED|unruled|await", K))
base = re.search(r"\| BASE_SHA \| `([0-9a-f]{40})`", M).group(1); git("fetch","origin"); chk("e BASE_SHA on origin", "origin/main" in git("branch","-r","--contains",base), base)
snap = sorted(p for p in (R/"INTAKE_SNAPSHOT").rglob("*") if p.is_file()); led = (R/"PHASE1_LEDGER.md").read_text(encoding="utf-8").lower()
chk("f snapshot", len(snap)==10 and all(sha(p.read_bytes()) in led for p in snap), f"{len(snap)} files match the Gate 1 ledger; no oversized unit")
if not all(ok): raise SystemExit("STOP: a Step 1 check failed; no ZIP")
fs = [R/n for n in ("UPDATE_MAP.md","GATE1_APPROVAL_AND_RULINGS_2026-12-24.md","GATE2_POLICY_RULINGS_2026-12-24.md","GATE2_CONDITIONAL_APPROVAL_2026-12-24.md","GATE2_FINAL_APPROVAL_2026-12-24.md","GATE2_FINAL_MAP_IDENTITY.md","INTAKE_ENTRIES.json","PROPAGATION.tsv","SEARCH_QUERIES.json")]
for d in ("UPDATE_MAP_WORDING","PROPOSED_CONTENT","INTAKE_SNAPSHOT"): fs += [p for p in (R/d).rglob("*") if p.is_file()]
fs = sorted(set(fs)); data = {p.relative_to(repo).as_posix(): p.read_bytes() for p in fs}
pat = {"credential or token": r"(?:sk|pk|rk)_(?:live|test)_\w{8,}|whsec_\w{8,}|eyJ[\w-]{20,}|AKIA[0-9A-Z]{16}|gh[pousr]_\w{20,}|AIza[\w-]{20,}|BEGIN [A-Z ]*PRIVATE KEY|sb_secret_\w+|\w+://[^\s/]+:[^\s@]+@|(?i:password|passwd|secret|token|api[_-]?key)\s*[=:]\s*[\"'][^\"' ]{6,}",
       "email": r"[\w.%+-]+@[\w-]+\.[A-Za-z]{2,}", "patient identifier": r"(?i)date of birth|\bDOB\b|\bSSN\b|\d{3}-\d\d-\d{4}|\bMRN\b|patient name|\bNPI\b\s*\d|\bRx ?(?:number|#)", "phone": r"\(?\b\d{3}\)?[-. ]\d{3}[-. ]\d{4}\b"}
hits = [(k,n) for n,b in data.items() for k,r in pat.items() if re.search(r, b.decode("utf-8"))]
hits += [("file name",n) for n in data if re.search(r"(?i)(^|/)\.env|credential|secret|\.pem$|\.key$", n)]
print("sensitive scan:", hits or "none")
if hits: raise SystemExit("STOP: sensitive scan")
sums = "".join(f"{sha(b)}  {n}\n" for n,b in data.items()).encode()
with zipfile.ZipFile(out, "x", zipfile.ZIP_DEFLATED) as z:
    for n,b in data.items(): z.writestr(n, b)
    z.writestr("SHA256SUMS.txt", sums)
with zipfile.ZipFile(out) as z:
    assert z.testzip() is None; names = z.namelist(); L = [l.split("  ",1) for l in z.read("SHA256SUMS.txt").decode().splitlines()]
    assert {n for _,n in L} == set(names)-{"SHA256SUMS.txt"} and all(sha(z.read(n))==h and z.read(n)==(repo/n).read_bytes() for h,n in L)
print("ZIP", out, len(names), "entries", out.stat().st_size, "bytes; every entry equals disk"); print("ZIP SHA", sha(out.read_bytes())); print("SUMS SHA", sha(sums)); print("MAP SHA", sha((R/'UPDATE_MAP.md').read_bytes()))
