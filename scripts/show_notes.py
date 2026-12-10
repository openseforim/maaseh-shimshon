"""Print editor's notes by number: py -3.13 scripts/show_notes.py 4 12 13 14"""
import collections
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent
notes = json.loads((ROOT / "data" / "ed_notes.he.json").read_text(encoding="utf-8"))
for k in sys.argv[1:]:
    print(k, notes.get(k))
blocks = json.loads((ROOT / "data" / "he_all.json").read_text(encoding="utf-8"))
calls = [c for b in blocks for _, c in b["calls"]]
print("calls used twice:", [k for k, v in collections.Counter(calls).items() if v > 1])
print("numbers with no call:", sorted(set(range(1, max(calls) + 1)) - set(calls)))
