import re, sys
from pathlib import Path
W = Path(sys.argv[1]) / "UPDATE_MAP_WORDING"; want = sys.argv[2:]
for f in sorted(W.glob("*.md")):
    lines = f.read_text(encoding="utf-8").split("\n"); i = 0
    while i < len(lines):
        m = re.match(r"^#+ Row ([A-Za-z0-9-]+)", lines[i])
        if m and m.group(1) in want:
            j = i + 1
            while j < len(lines) and not re.match(r"^#+ Row |^## Revision|^---\s*$|^## [A-Z0-9]", lines[j]) : j += 1
            print(f"===== {f.name} L{i+1}"); print("\n".join(lines[i:j])); i = j; continue
        i += 1
