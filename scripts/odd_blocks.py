"""List blocks of he_all.json that may be parsed wrongly: py -3.13 scripts/odd_blocks.py"""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent
blocks = json.loads((ROOT / "data" / "he_all.json").read_text(encoding="utf-8"))
speakers = {}
for i, b in enumerate(blocks):
    t = b["lines"][0]
    if b["kind"] == "speaker":
        speakers[t] = speakers.get(t, 0) + 1
    if b["kind"] == "stage" and not t.startswith(("(", "[")):
        print(f"stage? {b['act']}.{b['scene']}: {t[:90]}")
    if b["kind"] == "verse":
        for l in b["lines"]:
            if "}" in l or "{" in l or len(l) > 60 or "(" in l and ")" not in l:
                print(f"verse? {b['act']}.{b['scene']}: {l[:90]}")
    if b["kind"] == "stage" and len(t) > 160:
        print(f"long stage {b['act']}.{b['scene']}: {t[:120]}")
print(speakers)
