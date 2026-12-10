"""Build the Ma'aseh Shimshon reader: docs/part-NN.html, docs/index.html, docs/work.json.

Usage: py -3.13 scripts/build_site.py              the whole reader
       py -3.13 scripts/build_site.py --show NN    print the Hebrew of part NN as the build sees it
       py -3.13 scripts/build_site.py --check NN   check part NN (counts, note calls, ⚠ marks); writes no file
The parts that the verse readers share are in openseforim-site/tools/oslib.py ("line-aligned readers").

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
import unicodedata
import sys
from pathlib import Path

import config as C

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent
e = html.escape
HEADS = {"title", "act", "scene", "speaker", "stage"}

sys.path.insert(0, str(ROOT.parent / "openseforim-site" / "tools"))
import oslib  # noqa: E402  (the shared build library: openseforim-site/tools/oslib.py)
HEAD, read_english = oslib.HEAD_LINES, oslib.read_lines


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


def fmt_en(text):
    text = oslib.fmt_ref(text)
    text = re.sub(r"\s*\{(\d+)\}", r'<a class="ed" href="#e\1" id="c\1" title="the editor\'s note \1">\1</a>', text)
    return oslib.fmt_warn(text)


def page_of(text):
    text = unicodedata.normalize("NFC", text)
    for p, start in list(C.PAGES.items()) + list(EXTRA["pages"].items()):
        if text.startswith(unicodedata.normalize("NFC", start)):
            return p
    return None


def part_page(num, ed_he, ed_en, write=True):
    title, subtitle, first, last = C.PARTS[num]
    stem = f"part-{num:02d}"
    hb = hebrew_blocks(first, last)
    en = read_english(ROOT / "data" / f"{stem}.en.txt")
    notes = json.loads((ROOT / "data" / f"{stem}.notes.json").read_text(encoding="utf-8"))
    bad = oslib.count_check([h["lines"] for h in hb], en, [h["kind"] for h in hb])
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
    bad = oslib.warn_check(en, notes) or bad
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
    note_rows = oslib.warn_rows(notes, label=True)
    ed_lead = ("<p>From note 18 on, the number here is one higher than the number in the 1927 edition: the typed text "
               "counts a note of the Project Ben-Yehuda team as note 17.</p>"
               if any(int(c) >= 17 for c in he_calls) else "")
    ed_rows = "\n".join(
        f'<li id="e{c}" data-label="the editor\'s note {c}"><a class="back" href="#c{c}" title="back to the text"><b>{c}</b> ↑</a>'
        f'<p class="ed-he" lang="he" dir="rtl">{e(ed_he[str(c)], quote=False)}</p>'   # the source text first
        f'<p class="ed-en">{e(ed_en[str(c)], quote=False)}</p></li>' for c in he_calls)
    a0 = C.BY_ANCHORS.get(tuple(C.PARTS[num][2]))
    by_start = f"#ch{a0}" if a0 else ""
    pn = oslib.pager(sorted(C.PARTS), num, lambda k: f"part-{k:02d}.html", lambda k: f"Part {k}")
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
    if write:
        (ROOT / "docs" / f"{stem}.html").write_text(page_html, encoding="utf-8")
    print(f"{'wrote' if write else 'checked, not written:'} docs/{stem}.html: {len(hb)} blocks, {n} lines of verse, {len(notes)} ⚠ notes, "
          f"{len(he_calls)} editor's notes")
    return n


def index_page():
    items = [{"href": f"part-{k:02d}.html", "n": k, "title": e(v[0])} for k, v in sorted(C.PARTS.items())]
    contents = oslib.toc_flat(items, C.PLAN or None)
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
    oslib.background_lines(ROOT, ROOT / "docs", "Luzzatto, Ma'aseh Shimshon", C.TITLE_HE,
                           "Ramḥal and his play on Samson: the author, the form, the plot, the manuscript and "
                           "the edition")


def main():
    (ROOT / "docs").mkdir(exist_ok=True)
    ed_he = json.loads((ROOT / "data" / "ed_notes.he.json").read_text(encoding="utf-8"))
    ed_en = json.loads((ROOT / "data" / "ed_notes.en.json").read_text(encoding="utf-8"))
    ed_en.update(EXTRA["ed"])
    if len(sys.argv) > 2 and sys.argv[1] == "--show":
        return show_part(int(sys.argv[2]))
    if len(sys.argv) > 2 and sys.argv[1] == "--check":  # one part only: counts, note calls; writes no file
        return part_page(int(sys.argv[2]), ed_he, ed_en, write=False)
    background_page()
    for k in list(C.PARTS):
        if (ROOT / "data" / f"part-{k:02d}.en.txt").exists():
            part_page(k, ed_he, ed_en)
        else:
            print(f"part {k}: no English yet, left out")
            del C.PARTS[k]
    index_page()
    oslib.work_json(ROOT / "docs", C.WORK)
    oslib.postbuild(C.SLUG, ROOT / "docs")


if __name__ == "__main__":
    main()
