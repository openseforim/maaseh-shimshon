"""Split the Project Ben-Yehuda text of Ma'aseh Shimshon (source/m7800.txt) into blocks and lines.

Usage: py -3.13 scripts/extract_hebrew.py            writes data/he_all.json and prints the size of each scene
       py -3.13 scripts/extract_hebrew.py --show 1 4  prints act 1 up to scene 4 with line numbers

Block kinds:
  title   the title of the play                      cast    one name of the list of speakers
  prose   a paragraph of the author's description    act     "ראש א"
  scene   "חלק א"                                    speaker a speaker's name
  stage   a stage direction                          verse   the lines of one speech
The editor's note calls (digits after a word) are taken out of the lines; "calls" keeps [line index, note number].
"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "source" / "m7800.txt"
NIQ = re.compile(r"[ְ-ׇּׁׂ]")
CALL = re.compile(r"\s?(\d+)")
ORD = "אבגדהוזחטי"


def num(s):
    """Hebrew numeral of a scene or act (א .. טו)."""
    vals = {c: i + 1 for i, c in enumerate(ORD)}
    return sum(vals[c] for c in s if c in vals)


def clean(line):
    calls = [int(m.group(1)) for m in CALL.finditer(line)]
    line = CALL.sub("", line)
    line = re.sub(r"\s+([,.;:!?])", r"\1", line)
    return re.sub(r"\s+", " ", line).strip(), calls


def parse():
    raw = SRC.read_text(encoding="utf-8").split("\n")
    end = next(i for i, l in enumerate(raw) if "↩" in l)
    while raw[end - 1].strip() or not raw[end].strip():  # back to the start of the first note
        end -= 1
        if not raw[end].strip():
            break
    lines = [l.strip() for l in raw[:end]]
    blocks, act, scene, cur = [], 0, 0, None
    notes_at = []

    def add(kind, text, **kw):
        nonlocal cur
        text, calls = clean(text)
        b = {"kind": kind, "act": act, "scene": scene, "lines": [text], "calls": [[0, c] for c in calls], **kw}
        blocks.append(b)
        cur = None
        return b

    def verse(text):
        nonlocal cur
        text, calls = clean(text)
        if cur is None:
            cur = {"kind": "verse", "act": act, "scene": scene, "lines": [], "calls": []}
            blocks.append(cur)
        cur["calls"] += [[len(cur["lines"]), c] for c in calls]
        cur["lines"].append(text)

    front = True
    open_stage = None
    for l in lines:
        if not l:
            continue
        if open_stage is not None:  # a stage direction that runs over more than one line of the file
            open_stage["lines"][0] += " " + clean(l)[0]
            if ")" in l:
                open_stage = None
            continue
        m = re.match(r"^ראש ([א-י]+)$", l)
        if m:
            front = False
            act, scene = num(m.group(1)), 0
            add("act", l)
            continue
        m = re.match(r"^חלק ([א-ת]+)(\s*\d+)?$", l)
        if m:
            scene = num(m.group(1))
            add("scene", l)
            continue
        if front:
            if not blocks:
                add("title", l)
            elif l.startswith("[") or (len(l) < 30 and "–" not in l and ":" not in l):
                add("cast", l)
            elif blocks[-1]["kind"] == "prose" and blocks[-1]["lines"][0].endswith(","):
                blocks[-1]["lines"][0] += " " + clean(l)[0]  # one paragraph of the print, broken in the typed text
            else:
                add("prose", l)
            continue
        m = re.match(r"^([א-ת]+) \}\s*(\d+)?\s*(.*)$", l)  # two speakers at once: "name } line"
        if m:
            add("speaker", m.group(1) + " }" + (m.group(2) or ""))
            l = m.group(3)
        # a speaker's name (without vowel points) at the start of a line
        m = re.match(r"^([א-ת ]+?)\s+(\(.*|\[.*|\S*[ְ-ּ].*)$", l)
        if m and not NIQ.search(m.group(1)):
            add("speaker", m.group(1))
            l = m.group(2)
        if l.startswith("("):
            b = add("stage", l)
            if ")" not in l:
                open_stage = b
            continue
        m = re.match(r"^(\[[^\]]+\])\s*(.*)$", l)
        if m:
            add("stage", m.group(1))
            l = m.group(2)
            if not l:
                continue
        if not NIQ.search(l):
            add("stage", l)
            continue
        verse(l)
    return blocks


def editor_notes():
    """The editor's notes at the end of the typed text: each ends with the mark of a return link."""
    raw = SRC.read_text(encoding="utf-8")
    start = raw.index("ראש א', חלק א' -")
    body = raw[start:raw.index("את הטקסט[ים] לעיל")]
    notes = [re.sub(r"\s+", " ", n.replace("&nbsp;", " ")).strip() for n in body.split("↩︎")]
    return {str(i + 1): n for i, n in enumerate(n for n in notes if n)}


def main():
    blocks = parse()
    notes = editor_notes()
    (ROOT / "data").mkdir(exist_ok=True)
    (ROOT / "data" / "ed_notes.he.json").write_text(json.dumps(notes, ensure_ascii=False, indent=1), encoding="utf-8")
    calls = [c for b in blocks for _, c in b["calls"]]
    print(f"editor's notes: {len(notes)}; calls in the text: {len(calls)}, highest {max(calls)}")
    if "--show" in sys.argv:
        i = sys.argv.index("--show")
        a, s = int(sys.argv[i + 1]), int(sys.argv[i + 2])
        n = 0
        for b in blocks:
            if b["act"] > a or (b["act"] == a and b["scene"] > s):
                break
            print(f"--- {b['kind']}" + (f"  calls {b['calls']}" if b["calls"] else ""))
            for t in b["lines"]:
                n += 1
                print(f"{n:4d} {t}")
        return
    (ROOT / "data").mkdir(exist_ok=True)
    (ROOT / "data" / "he_all.json").write_text(json.dumps(blocks, ensure_ascii=False, indent=1), encoding="utf-8")
    size = {}
    for b in blocks:
        k = (b["act"], b["scene"])
        d = size.setdefault(k, {"verse": 0, "other": 0, "letters": 0})
        d["verse" if b["kind"] == "verse" else "other"] += len(b["lines"])
        d["letters"] += sum(len(re.sub(r"[^א-ת]", "", t)) for t in b["lines"])
    tv = to = tl = 0
    for (a, s), d in size.items():
        print(f"act {a} scene {s:2d}: {d['verse']:4d} verse lines, {d['other']:3d} other rows, {d['letters']:6d} letters")
        tv += d["verse"]; to += d["other"]; tl += d["letters"]
    print(f"total: {tv} verse lines, {to} other rows, {tl} letters, {len(blocks)} blocks")


if __name__ == "__main__":
    main()
