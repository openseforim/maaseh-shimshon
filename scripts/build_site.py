"""Build the Ma'aseh Shimshon reader: docs/part-NN.html, docs/index.html, docs/work.json.

Usage: py -3.13 scripts/build_site.py

Inputs (in data/):
  he_all.json          from extract_hebrew.py: blocks (kind, act, scene, lines, calls)
  part-NN.en.txt       one English line for each Hebrew line; a blank line between blocks. The blocks of the list
                       of speakers are one block, and so are the paragraphs of the description.
                       Marks: [Judg 14:3] a Bible reference; ⚠n an uncertain rendering; {n} the editor's note n;
                       ⟨ ⟩ the square brackets of the edition.
  part-NN.notes.json   notes for the marks ⚠n
  ed_notes.he.json     the editor's notes in Hebrew (from extract_hebrew.py); ed_notes.en.json their English
The script stops if the English and Hebrew block or line counts do not agree, or if a note call has no note.
"""
import html
import json
import re
import subprocess
import unicodedata
import sys
from pathlib import Path

import config as C

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent
e = html.escape
HEADS = {"title", "act", "scene", "speaker", "stage"}

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif:ital,wght@0,400;0,600;1,400&family=Noto+Serif+Hebrew:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
<link rel="stylesheet" href="/assets/os.css">
<script src="/assets/os.js" defer></script>
</head>
<body>
"""


def load_extra():
    """The files that the translator of a part writes beside its English:
    data/part-NN.fixes.json   {"fixes": [[wrong, right], ...], "pages": {"10": "first words of the row"}}
    data/part-NN.ed.en.json   {"15": "English of the editor's note 15", ...}"""
    extra = {"fixes": [], "pages": {}, "ed": {}}
    for f in sorted((ROOT / "data").glob("part-*.fixes.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        extra["fixes"] += [tuple(x) for x in d.get("fixes", [])]
        extra["pages"].update({int(k): v for k, v in d.get("pages", {}).items()})
    for f in sorted((ROOT / "data").glob("part-*.ed.en.json")):
        extra["ed"].update(json.loads(f.read_text(encoding="utf-8")))
    return extra


EXTRA = load_extra()


def show_part(num):
    """Print the Hebrew of a part as the builder sees it: one block after the other, verse lines numbered."""
    n = 0
    for i, h in enumerate(hebrew_blocks(*C.PARTS[num][2:])):
        calls = f"   editor's note calls (line index, note): {h['calls']}" if h["calls"] else ""
        print(f"--- block {i}: {h['kind']}, act {h['act']} scene {h['scene']}, {len(h['lines'])} line(s){calls}")
        for t in h["lines"]:
            if h["kind"] == "verse":
                n += 1
                print(f"{n:4d}  {t}")
            else:
                print(f"      {t}")


def hebrew_blocks(first, last):
    """The blocks of a part, with the typing faults corrected; the speakers' list and the description as one block each."""
    nfc = lambda s: unicodedata.normalize("NFC", s)  # one order for the vowel points
    raw = nfc(json.dumps(json.loads((ROOT / "data" / "he_all.json").read_text(encoding="utf-8")), ensure_ascii=False))
    for wrong, right in C.FIXES + EXTRA["fixes"]:
        wrong, right = nfc(wrong), nfc(right)
        if raw.count(wrong) != 1:
            sys.exit(f"fix not found once ({raw.count(wrong)} times): {wrong}")
        raw = raw.replace(wrong, right)
    out = []
    for b in json.loads(raw):
        if not first <= (b["act"], b["scene"]) <= last:
            continue
        if out and b["kind"] in ("cast", "prose") and out[-1]["kind"] == b["kind"]:
            out[-1]["calls"] += [[len(out[-1]["lines"]) + i, c] for i, c in b["calls"]]
            out[-1]["lines"] += b["lines"]
        else:
            out.append(b)
    return out


def read_english(path):
    blocks, cur = [], []
    for raw in path.read_text(encoding="utf-8").split("\n"):
        line = raw.strip()
        if line:
            cur.append(line)
        elif cur:
            blocks.append(cur)
            cur = []
    if cur:
        blocks.append(cur)
    return blocks


def fmt_en(text):
    text = e(text, quote=False)
    text = re.sub(r"\[([^\]]+)\]", r'<span class="ref">[\1]</span>', text)
    text = re.sub(r"\s*\{(\d+)\}", r'<a class="ed" href="#e\1" id="c\1" title="the editor\'s note \1">\1</a>', text)
    return re.sub(r"\s*⚠(\d+)", r'<a class="warn" href="#n\1" id="r\1" title="uncertain rendering">⚠\1</a>', text)


def page_of(text):
    text = unicodedata.normalize("NFC", text)
    for p, start in list(C.PAGES.items()) + list(EXTRA["pages"].items()):
        if text.startswith(unicodedata.normalize("NFC", start)):
            return p
    return None


def part_page(num, ed_he, ed_en):
    title, subtitle, first, last = C.PARTS[num]
    stem = f"part-{num:02d}"
    hb = hebrew_blocks(first, last)
    en = read_english(ROOT / "data" / f"{stem}.en.txt")
    notes = json.loads((ROOT / "data" / f"{stem}.notes.json").read_text(encoding="utf-8"))
    bad = len(hb) != len(en)
    if bad:
        print(f"block count: Hebrew {len(hb)}, English {len(en)}")
    for i, (h, x) in enumerate(zip(hb, en)):
        if len(h["lines"]) != len(x):
            bad = True
            print(f"block {i} ({h['kind']}): Hebrew {len(h['lines'])} lines, English {len(x)} lines: {x[0][:50]}")
    text = "\n".join(l for x in en for l in x)
    he_calls = sorted(c for h in hb for _, c in h["calls"])
    en_calls = sorted(int(c) for c in re.findall(r"\{(\d+)\}", text))
    if he_calls != en_calls:
        bad = True
        print(f"editor's note calls differ: Hebrew {he_calls}, English {en_calls}")
    for c in he_calls:
        if str(c) not in ed_he or str(c) not in ed_en:
            bad = True
            print(f"editor's note {c}: no Hebrew or no English")
    warn = re.findall(r"⚠(\d+)", text)
    if sorted(warn) != sorted(notes):
        bad = True
        print(f"⚠ marks {warn} and notes {list(notes)} differ")
    if bad:
        sys.exit("alignment errors; no page written")

    rows, n, page, act, scene = [], 0, None, 0, 0
    # the printed page on which this part starts: the last page start before its first block
    before = hebrew_blocks((0, 0), C.PARTS[num][3])
    for b in before[:len(before) - len(hb)]:
        for hl in b["lines"]:
            page = page_of(hl) or page
    first_row = True
    for h, x in zip(hb, en):
        kind = h["kind"]
        calls = {}
        for i, c in h["calls"]:
            calls.setdefault(i, []).append(c)
        if kind == "scene":
            rows.append(f'<span id="a{h["act"]}s{h["scene"]}"></span>')
        rows.append(f'<section class="blk {kind}{" head" if kind in HEADS else ""}">')
        for i, (hl, xl) in enumerate(zip(h["lines"], x)):
            p = page_of(hl)
            pg = ""
            if p:
                page = p
            if p or (first_row and page):
                pg = (f'<a class="pg" href="{C.SCAN.format(page + C.PDF_OFFSET)}" data-scan-img="scans/p{page:02d}.jpg" '
                      f'data-scan-label="p. {page}" title="page {page} of the 1927 edition: show the scan">p. {page}</a>')
            first_row = False
            if kind in ("act", "scene") and i == 0 and (h["act"], h["scene"]) in C.BY_ANCHORS:
                what = "scene" if kind == "scene" else "act"
                pg += (f'<a class="by self" href="https://benyehuda.org/read/{C.BY_ID}#ch{C.BY_ANCHORS[(h["act"], h["scene"])]}" '
                       f'title="this {what} on Project Ben-Yehuda">Ben-Yehuda ↗</a>')
            hcall = "".join(f'<a class="ed" href="#e{c}">{c}</a>' for c in calls.get(i, []))
            if kind == "verse":
                n += 1
                rid, ln = f"l{n}", f'<a class="ln" href="#l{n}">{n}</a>'
                label = f"Act {h['act']}, scene {h['scene']}, line {n} (p. {page})"
            else:
                rid = f"h{len(rows)}"
                ln = '<span class="ln"></span>'
                label = (f"Act {h['act']}, scene {h['scene']}, {kind} (p. {page})" if h["act"]
                         else f"The speakers (p. {page})")
            rows.append(f'<div class="row" id="{rid}" data-label="{e(label)}">{ln}'
                        f'<p class="en">{fmt_en(xl)}</p>'
                        f'<p class="he" lang="he" dir="rtl">{e(hl, quote=False)}{hcall}{pg}</p></div>')
        rows.append("</section>")
    note_rows = "\n".join(
        f'<li id="n{k}" data-label="note ⚠{k}"><a href="#r{k}">⚠{k}</a> <span lang="he" dir="rtl" class="he-inline">'
        f'{e(v["he"])}</span> — {e(v["note"], quote=False)}</li>' for k, v in notes.items())
    ed_lead = ("<p>From note 18 on, the number here is one higher than the number in the 1927 edition: the typed text "
               "counts a note of the Project Ben-Yehuda team as note 17.</p>"
               if any(int(c) >= 17 for c in he_calls) else "")
    ed_rows = "\n".join(
        f'<li id="e{c}" data-label="the editor\'s note {c}"><a class="back" href="#c{c}" title="back to the text"><b>{c}</b> ↑</a> {e(ed_en[str(c)], quote=False)}'
        f'<p class="ed-he" lang="he" dir="rtl">{e(ed_he[str(c)], quote=False)}</p></li>' for c in he_calls)
    keys = sorted(C.PARTS)
    i = keys.index(num)
    a0 = C.BY_ANCHORS.get(tuple(C.PARTS[num][2]))
    by_start = f"#ch{a0}" if a0 else ""
    prev = f'<a href="part-{keys[i - 1]:02d}.html" rel="prev">← Part {keys[i - 1]}</a>' if i > 0 else ""
    nxt = f'<a href="part-{keys[i + 1]:02d}.html" rel="next">Part {keys[i + 1]} →</a>' if i + 1 < len(keys) else ""
    pn = f'<span class="pn">{prev}{nxt}</span>' if prev or nxt else ""
    page_html = HEAD.format(title=f"{e(title)} — Luzzatto, Ma'aseh Shimshon") + f"""<header class="chapter">
<nav class="crumb" aria-label="Parts"><span><a href="index.html">All parts</a> · Part {num}</span>{pn}</nav>
<p class="title-he" lang="he" dir="rtl">{C.TITLE_HE}</p>
<h1>{e(title)}</h1>
<p class="sub">{e(subtitle)}</p>
<p class="srclink"><a href="https://benyehuda.org/read/{C.BY_ID}{by_start}">The Hebrew text of this part on Project Ben-Yehuda ↗</a></p>
<details class="about"><summary>About this text</summary>
<p class="meta">{n} lines of verse. One row is one line of verse; the names of the speakers and the stage directions
have rows of their own. References in <span class="ref">[gray brackets]</span> are the translator's identifications of
biblical phrases, each checked against the verse. <a class="warn" href="#notes">⚠</a> marks an uncertain rendering.
A small number is the call of a note of the editor, S. Ginzburg (1927). Angle brackets ⟨ ⟩ are the square brackets
of the edition. "p. 5" is the start of a page of the edition, with a link to the scan.</p>
</details>
</header>
<main>
{chr(10).join(rows)}
</main>
<footer id="notes">
<h2>Uncertain renderings</h2>
<ul class="notes">
{note_rows}
</ul>
<h2>The editor's notes (S. Ginzburg, 1927)</h2>
{ed_lead}
<ul class="notes ednotes">
{ed_rows}
</ul>
<nav class="crumb foot" aria-label="Parts"><span><a href="index.html">All parts</a></span>{pn}</nav>
</footer>
</body>
</html>
"""
    (ROOT / "docs" / f"{stem}.html").write_text(page_html, encoding="utf-8")
    print(f"wrote docs/{stem}.html: {len(hb)} blocks, {n} lines of verse, {len(notes)} ⚠ notes, "
          f"{len(he_calls)} editor's notes")
    return n


def index_page():
    sys.path.insert(0, str(ROOT.parent / "openseforim-site" / "tools"))
    import toc
    items = [{"href": f"part-{k:02d}.html", "n": k, "title": e(v[0])} for k, v in sorted(C.PARTS.items())]
    contents = toc.render([{"title": None, "sections": [{"label": "", "items": items}]}], note=C.PLAN or None)
    page = HEAD.format(title="Moses Ḥayyim Luzzatto, Ma'aseh Shimshon: Hebrew and English") + f"""<header class="home">
<h1>Moses Ḥayyim Luzzatto, <i>Ma'aseh Shimshon</i></h1>
<p class="sub">The Story of Samson: a Hebrew play in verse, with an English translation line by line · <span lang="he" dir="rtl">{C.TITLE_HE}</span></p>
</header>
<article>
{'<p class="about-link"><a href="background.html">Background for the reader →</a></p>' if (ROOT / "BACKGROUND.md").exists() else ""}
{contents}

<details class="os-edition"><summary>About this edition: the work, the Hebrew text, the method</summary>
<p class="meta">{C.ABOUT}</p>
{C.INDEX_BODY}
</details>
</article>
</body>
</html>
"""
    (ROOT / "docs" / "index.html").write_text(page, encoding="utf-8")
    print("wrote docs/index.html")


def background_page():
    """docs/background.html from BACKGROUND.md, if the file is there."""
    src = ROOT / "BACKGROUND.md"
    if not src.exists():
        return
    import markdown
    md = re.sub(r"^# .*\n", "", src.read_text(encoding="utf-8"), count=1)
    body = markdown.markdown(md, extensions=["extra"])
    page = HEAD.format(title="Background for the reader — Luzzatto, Ma'aseh Shimshon") + f"""<header class="chapter">
<nav class="crumb" aria-label="Parts"><span><a href="index.html">All parts</a> · Background</span></nav>
<p class="title-he" lang="he" dir="rtl">{C.TITLE_HE}</p>
<h1>Background for the reader</h1>
<p class="sub">Ramḥal and his play on Samson: the author, the form, the plot, the manuscript and the edition</p>
</header>
<article class="bgnote">
{body}
</article>
<footer><nav class="crumb foot" aria-label="Parts"><span><a href="index.html">All parts</a></span></nav></footer>
</body>
</html>
"""
    (ROOT / "docs" / "background.html").write_text(page, encoding="utf-8")
    print("wrote docs/background.html")


def main():
    (ROOT / "docs").mkdir(exist_ok=True)
    background_page()
    ed_he = json.loads((ROOT / "data" / "ed_notes.he.json").read_text(encoding="utf-8"))
    ed_en = json.loads((ROOT / "data" / "ed_notes.en.json").read_text(encoding="utf-8"))
    ed_en.update(EXTRA["ed"])
    if len(sys.argv) > 2 and sys.argv[1] == "--show":
        return show_part(int(sys.argv[2]))
    if len(sys.argv) > 2 and sys.argv[1] == "--check":  # one part only: counts, note calls; writes its page
        return part_page(int(sys.argv[2]), ed_he, ed_en)
    for k in list(C.PARTS):
        if (ROOT / "data" / f"part-{k:02d}.en.txt").exists():
            part_page(k, ed_he, ed_en)
        else:
            print(f"part {k}: no English yet, left out")
            del C.PARTS[k]
    index_page()
    (ROOT / "docs" / "work.json").write_text(json.dumps(C.WORK, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tool = ROOT.parent / "openseforim-site" / "tools" / "postbuild.py"
    if not tool.exists():
        sys.exit(f"Open Seforim postbuild not found: {tool} (clone openseforim-site beside this repo)")
    subprocess.run([sys.executable, str(tool), C.SLUG, str(ROOT / "docs")], check=True)


if __name__ == "__main__":
    main()
