# Moses Ḥayyim Luzzatto (Ramḥal), *Ma'aseh Shimshon*

Hebrew text with an English translation line by line, for [Open Seforim](https://openseforim.org).
Site: <https://openseforim.org/maaseh-shimshon/>. Pilot published 10-Dec-2026; the rest of the play is next.

## Status

| Part | Contents | Verse lines | State |
|---|---|---|---|
| 1 | The speakers; Act 1, scenes 1–4 (pp. 4–9 of the edition) | 102 | Hebrew compared with the scan; translated; built |
| — | Act 1, scenes 5–15 | 446 | not started |
| — | Act 2, scenes 1–7 | 202 | not started |
| — | Act 3, scenes 1–7 | 310 | not started |

The whole play: 1,030 lines of verse, 288 other rows (headings, speakers, stage directions, the front matter),
19,670 Hebrew letters, 62 notes of the editor.

## Sources

- **Edition:** the first edition, ed. Simon Ginzburg (Tel Aviv: Dvir, 5687 = 1927), from the manuscript. 63 pages in
  the scan: title, the publisher's note, Ginzburg's introduction (Roman page numbers), then the play (Hebrew page
  numbers; printed page = file page of the PDF − 10). Ginzburg died in 1944.
- **Scan:** [HebrewBooks 44075](https://hebrewbooks.org/44075) (1-bit). It is not on disk: the pages of the pilot
  were read in the site's viewer. HebrewBooks blocks the app's browser pane (Cloudflare); the Chrome DevTools browser
  opens it. Not found on archive.org.
- **Typed text:** Project Ben-Yehuda work 7800 (`txt/p167/m7800.txt` of the public-domain dump), vocalized, with the
  editor's notes. Kept in `source/` (not in git).
- **Source survey:** `RESEARCH.md` (10-Dec-2026, by a research agent, with a check of GPT's answer in
  `GPT-SEARCH-ANSWER-10-Dec-2026.md`; the prompt is `GPT-SEARCH-PROMPT.md`). Main points: the Ben-Yehuda page names
  Schirmann's anthology (Berlin 1934) as its source, which reprints the 1927 text with Ginzburg's notes; the
  manuscript is reported at Frankfurt UB, Ms. Oct. 15, with a digital copy
  (<https://nbn-resolving.de/urn:nbn:de:hebis:30:2-8092>), not verified: Frankfurt and Ktiv stop automated browsers,
  so a person must open the links; later editions (Habermann 1949/50, Jonah David 1967) are in copyright; no
  complete translation is known.
- **Background page:** `BACKGROUND.md`, built as `docs/background.html`.
- **Not translated here:** Ginzburg's introduction (pp. V ff. of the edition).

## Method

- `scripts/extract_hebrew.py` splits the typed text into blocks (title, cast, prose, act, scene, speaker, stage, verse)
  and takes out the editor's note calls: `data/he_all.json`, `data/ed_notes.he.json`.
- The pilot's Hebrew was compared with the scan line by line (pp. 4–9). The words and the lines agree. The typed
  text has typing faults in the vowel points (a missing vowel under shin or sin, mostly): 16 are corrected in
  `scripts/config.py` (`FIXES`). The start of each printed page is in `PAGES`.
- `data/part-NN.en.txt`: one English line for each Hebrew line. `[Judg 14:3]` a Bible reference, `⚠n` an uncertain
  rendering (`part-NN.notes.json`), `{n}` the editor's note n (`data/ed_notes.en.json`), `⟨ ⟩` the square brackets of
  the edition.
- `scripts/verses.py`: `show`, `find` and `check` against `..\corpora\sefaria\Tanakh`. Every reference of the pilot
  (86 different verses) was read in the Hebrew before it was written.
- `scripts/build_site.py` checks the counts and the note calls and writes `docs/`; it ends with the shared
  `openseforim-site/tools/postbuild.py`. Preview: `py -3.13 scripts/serve_preview.py` (port 8771), then
  <http://localhost:8771/maaseh-shimshon/>.

## Names used in the English

Might (הגבורה), Desire (החשק), Deceit (המרמה), Bribery (השחד); Act (ראש), Scene (חלק); the woman of Timnah (תמנית).

## Licence

Text and translation: CC BY-SA 4.0. Translation by Claude (Anthropic), directed and reviewed by Ezra Brand.
