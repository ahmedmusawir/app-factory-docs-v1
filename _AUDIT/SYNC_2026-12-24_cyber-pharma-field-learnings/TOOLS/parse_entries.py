"""Parse the four doctrine journals in INTAKE_SNAPSHOT into one structured JSON file.

Read-only on the snapshot. Output: INTAKE_ENTRIES.json in the run folder.
Every field is copied verbatim from the journal text (line endings normalized to LF).
Usage: python -I parse_entries.py <run_folder>
"""
import hashlib
import json
import re
import sys
from pathlib import Path

run = Path(sys.argv[1])
snap = run / "INTAKE_SNAPSHOT"

JOURNALS = [
    ("U1", "CYBER_PHARMA_P7_APBM007A_DOCTRINE_JOURNAL.md", "APBM-007A"),
    ("U2", "CYPH_APBM007B_QA_DOCTRINE_JOURNAL.md", "APBM-007B"),
    ("U3", "CYPH_ABM007_FINAL_QA_DOCTRINE_JOURNAL.md", "ABM007_FINAL / CUSTOMER_FEEDBACK_RWO_01"),
    ("U4", "CYPH_P7_PROTOTYPES_QA_DOCTRINE_JOURNAL.md", "Prototype campaign"),
]

entries = []


def read(name):
    raw = (snap / name).read_bytes()
    return raw, raw.decode("utf-8").replace("\r\n", "\n")


def line_of(text, pos):
    return text.count("\n", 0, pos) + 1


def fields_from_bullets(body):
    """Split '- **Label:** value' bullets (value may continue on following lines)."""
    out = {}
    cur = None
    for ln in body.split("\n"):
        m = re.match(r"^- \*\*([^*]+?):?\*\*:?\s*(.*)$", ln)
        if m:
            cur = m.group(1).strip().rstrip(":")
            out[cur] = m.group(2).strip()
        elif cur is not None and ln.strip() and not ln.startswith("#"):
            out[cur] = (out[cur] + "\n" + ln.rstrip()).strip()
    return out


for unit, fname, campaign in JOURNALS:
    raw, text = read(fname)
    sha = hashlib.sha256(raw).hexdigest().upper()
    if unit == "U1":
        # process entries: "## D-01 — title"
        heads = list(re.finditer(r"^## (D-\d\d) — (.+)$", text, re.M))
        for i, h in enumerate(heads):
            end = heads[i + 1].start() if i + 1 < len(heads) else text.index("\n---\n", h.end())
            body = text[h.end():end].strip()
            body = re.sub(r"\n---\s*$", "", body).strip()
            first = body.split("\n", 1)[0]
            m = re.match(r"^\*\*(.+?)\*\*\s*(.*)$", first)
            status = m.group(1).strip().rstrip(".") if m else ""
            homes = ""
            hm = re.search(r"Suggested homes?:\s*(.+)$", first)
            if hm:
                homes = hm.group(1).strip()
            ev = re.search(r"^Evidence:\s*(.+)$", body, re.M)
            fl = re.search(r"^Already in flight:\s*(.+)$", body, re.M)
            rule_lines = []
            for ln in body.split("\n")[1:]:
                if ln.startswith("Evidence:") or ln.startswith("Already in flight:") or ln.startswith("Engagement note:"):
                    continue
                rule_lines.append(ln)
            entries.append({
                "local_id": h.group(1), "title": h.group(2).strip(), "unit": unit, "file": fname,
                "file_sha256": sha, "campaign": campaign, "line": line_of(text, h.start()),
                "status": status, "named_targets": homes,
                "rule": "\n".join(rule_lines).strip(),
                "evidence": ev.group(1).strip() if ev else "",
                "overlap": fl.group(1).strip() if fl else "",
                "raw": (h.group(0) + "\n\n" + body).strip(),
            })
        # technical facts: "**T-01 title.** text"
        for m in re.finditer(r"^\*\*(T-\d\d) (.+?)\*\*\s*(.+?)(?=\n\n|\Z)", text, re.M | re.S):
            title = m.group(2).strip().rstrip(".")
            entries.append({
                "local_id": m.group(1), "title": title, "unit": unit, "file": fname,
                "file_sha256": sha, "campaign": campaign, "line": line_of(text, m.start()),
                "status": "Technical",
                "named_targets": "STRIPE_SUBSCRIPTIONS_PLAYBOOK.md, AUTH_MANUAL.md, DATABASE_MANUAL.md, API_AND_SERVICES_MANUAL.md (journal names these four as the group's homes; no per-item home)",
                "rule": m.group(3).strip(), "evidence": "", "overlap": "",
                "raw": m.group(0).strip(),
            })
    else:
        heads = list(re.finditer(r"^#### ((?:QDB|QDC|PDC)-\d\d) — (.+)$", text, re.M))
        for i, h in enumerate(heads):
            nxt = heads[i + 1].start() if i + 1 < len(heads) else len(text)
            stop = re.search(r"^(?:### |---$|## )", text[h.end():nxt], re.M)
            end = h.end() + stop.start() if stop else nxt
            body = text[h.end():end].strip()
            f = fields_from_bullets(body)
            rule_key = next((k for k in f if k.lower().startswith("proposed rule")), None)
            rule = f.get(rule_key, "") if rule_key else f.get("Finding", "")
            entries.append({
                "local_id": h.group(1), "title": h.group(2).strip(), "unit": unit, "file": fname,
                "file_sha256": sha, "campaign": campaign, "line": line_of(text, h.start()),
                "status": f.get("Status", ""), "named_targets": f.get("Touches", ""),
                "what_happened": f.get("What happened", ""),
                "rule": rule, "rule_label": rule_key or ("Finding" if "Finding" in f else ""),
                "evidence": f.get("Evidence", ""),
                "overlap": f.get("Overlap", "") or f.get("Relation to DC-001", ""),
                "other_fields": {k: v for k, v in f.items() if k not in (
                    "Status", "Touches", "What happened", "Evidence", "Overlap", "Finding", rule_key)},
                "raw": (h.group(0) + "\n\n" + body).strip(),
            })

order = {"D": 0, "T": 1, "QDB": 2, "QDC": 3, "PDC": 4}
entries.sort(key=lambda e: (order[e["local_id"].split("-")[0]], int(e["local_id"].split("-")[1])))
for n, e in enumerate(entries, start=7):
    e["id"] = f"IN-2026-12-24-{n:03d}"

counts = {}
for e in entries:
    counts[e["local_id"].split("-")[0]] = counts.get(e["local_id"].split("-")[0], 0) + 1
empty_rule = [e["local_id"] for e in entries if not e["rule"].strip()]

out = {
    "_about": "Verbatim parse of the four doctrine journals in INTAKE_SNAPSHOT (LF-normalized). "
              "Generated by a script; not hand-edited. 'raw' is the complete entry text.",
    "run": "SYNC_2026-12-24_cyber-pharma-field-learnings",
    "counts": counts, "total": len(entries), "entries": entries,
}
(run / "INTAKE_ENTRIES.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
print("counts", counts, "total", len(entries))
print("empty rule:", empty_rule)
print("first/last id:", entries[0]["id"], entries[0]["local_id"], "|", entries[-1]["id"], entries[-1]["local_id"])
for lid in ("D-02", "T-05", "QDB-05", "QDC-09", "PDC-24"):
    e = next(x for x in entries if x["local_id"] == lid)
    print("---", e["id"], lid, "|", e["status"][:60], "|", e["named_targets"][:70])
    print("   ", e["rule"][:200].replace("\n", " / "))
