# Brief for the translator of one part

Work: Moses Ḥayyim Luzzatto (Ramḥal), *Ma'aseh Shimshon* ("The Story of Samson"), a Hebrew verse drama, written
about 1724. First printed by Simon Ginzburg (Tel Aviv: Dvir, 1927) from the manuscript. The reader is at
https://openseforim.org/maaseh-shimshon/ . Part 1 (the speakers, Act 1 scenes 1–4) is the model: read
`data\part-01.en.txt`, `data\part-01.notes.json` and `data\ed_notes.en.json` before you start.

Project folder: `C:\Users\ezrab\Ezra Brandt\Claude\judaica\maaseh-shimshon\`. Run all commands from it.
Python: `py -3.13`. Each script already sets UTF-8 output. Write files with the Write tool, not with shell heredocs.

## Your output: three files for part NN (NN = 02 … 06), and nothing else

Do not change any other file. Do not run git. Do not run `build_site.py` without `--show` or `--check`
(other translators work in this folder at the same time).

1. `data\part-NN.en.txt`: the English, one line for each Hebrew line, a blank line between blocks.
2. `data\part-NN.notes.json`: the ⚠ notes: `{"1": {"he": "the Hebrew words", "note": "English note"}, …}`.
   If there is no ⚠ note, write `{}`.
3. `data\part-NN.ed.en.json`: English of the editor's notes that are called in your part: `{"15": "…", …}`.
4. `data\part-NN.fixes.json`: `{"fixes": [["wrong Hebrew", "right Hebrew"], …], "pages": {"10": "first words of the row"}}`
   (see "The Hebrew and the scan"). (So four files when there are fixes or page starts; there are always page starts.)

## The Hebrew

- `py -3.13 scripts\build_site.py --show NN` prints the blocks of your part as the builder sees them. Each block has
  a kind (act, scene, speaker, stage, verse, prose), its lines, and the calls of the editor's notes
  (index of the line inside the block, number of the note).
- The English file must have the same number of blocks, and each block the same number of lines. One English line
  for one Hebrew line, in the same order. Do not join or split lines. When English word order needs a word from the
  next line, keep the change as small as possible.
- `py -3.13 scripts\build_site.py --check NN` checks the counts, the note calls and the ⚠ marks, and writes only
  the page of your part. Run it until it passes.
- `py -3.13 scripts\show_notes.py 15 16 17` prints the Hebrew of the editor's notes with those numbers.

## Translation rules (the owner's rules)

- Close, literal, academic English. No rhyme, no metre, no added ornament. Plain modern English, not King James
  ("you", not "thou"). Keep the image of the Hebrew; do not explain it inside the line.
- Ramḥal writes in biblical phrases. When a line takes a phrase from a verse, put the reference in square brackets
  at the end of the phrase or the line: `[Judg 14:3]`, `[Ps 149:8; Ps 107:10]`. The page shows these in gray, and a
  reader can open the verse.
  - **Check every reference against the Tanakh on disk, never from memory:**
    `py -3.13 scripts\verses.py show "Judg 14:3"` prints the verse; `py -3.13 scripts\verses.py find "כפיר אריות"`
    searches a phrase (without vowel points) in the whole Tanakh; `py -3.13 scripts\verses.py check data\part-NN.en.txt`
    checks that each reference in the file exists. The verse numbers are those of the Hebrew Bible (Sefaria's count).
  - Use `find` often: for each line, search its marked phrases. A reference is right only when the words of the
    line are in the verse (two or more words in the same form, or one rare word). A shared common word is not a
    reference. Do not mark the plain narrative of Judges 13–16 line by line when the words are not from it; do mark
    it when the line quotes it.
  - The short names of the books are those in part 1 (Gen, Exod, Lev, Num, Deut, Josh, Judg, 1 Sam, 2 Sam, 1 Kgs,
    2 Kgs, Isa, Jer, Ezek, Hos, Joel, Amos, Obad, Jonah, Mic, Nah, Hab, Zeph, Hag, Zech, Mal, Ps, Prov, Job, Song,
    Ruth, Lam, Eccl, Esth, Dan, Ezra, Neh, 1 Chr, 2 Chr). `verses.py check` refuses a name it does not know.
  - When the line uses a verse, translate the phrase close to the verse's plain sense, in your own words.
- Rabbinic allusions (Mishnah, Talmud, Midrash on Samson, for example Sotah 9b–10a) can be noted in a ⚠ note only
  when you found the words in `C:\Users\ezrab\Ezra Brandt\Claude\judaica\corpora\sefaria\` (Bavli: `Bavli\Sotah.json`). Do not cite
  from memory.
- **Uncertain rendering:** put `⚠n` at the end of the line (n = 1, 2, 3 … in your part) and add note n to the
  notes file: the Hebrew words, the reading you chose, the other possible reading. Use it when the syntax or a word
  is really doubtful, or when Ginzburg says the manuscript is faulty. Not for ordinary choices. Part 1 has 5 in 102 lines.
- **The editor's notes:** where the Hebrew block has a call of note n on line i, put `{n}` at the end of the
  English line i (after the references). Translate each of these notes into English in `part-NN.ed.en.json`: close and
  plain, Hebrew words that the note discusses in simple transliteration (as in part 1), verse references of the
  note kept as the note gives them (in English form). Note 17 is not Ginzburg's: it is by the Project Ben-Yehuda
  team (the sign `}` shows that two speak at the same time); say so in its English.
- `⟨ ⟩` for words that the edition has in square brackets (Ginzburg's additions). Round brackets of the
  edition stay round brackets.
- Headings: `חלק ה` → `Scene 5`; `ראש ב` → `Act 2` (Ramḥal's words are rosh and ḥelek; the reader says Act and Scene).
  A line under a scene heading that lists who is on stage ("שמשון ותמנית.") is translated as it is
  ("Samson and the woman of Timnah.").
- Names, fixed: שמשון Samson; חשק Desire; גבורה Might (as a figure; "might" or "strength" as a plain noun);
  מרמה Deceit; שחד Bribery (the typed text has one speaker heading "שחר": a typing fault for שחד, check the scan and
  add it to fixes); תמנית the woman of Timnah; אביו Samson's father; חותנו Samson's father-in-law; פלשתים Philistines;
  שרים / שרי פלשתים the chiefs of the Philistines; סרני פלשתים the lords of the Philistines; יהודה Judah (the men of
  Judah); מגיד A messenger; עזתים Men of Gaza; דלילה Delilah; שליח An envoy; שניהם Both. A speaker heading with `}`
  (two speak together): write the name and ` }`, as the Hebrew has it. God's name: "the Lord"; אלהים "God".
  Places as in standard English Bibles (Timnah, Gaza, Ashkelon, Lehi, Etam, Sorek).
- The speech of each speaker is one block or more; a stage direction is its own block.

## The Hebrew and the scan

The Hebrew on the site is the typed text of Project Ben-Yehuda. It has typing faults in the vowel points. Compare
your part with the scan of the 1927 edition:
`D:\Claude\judaica\openseforim-scans\scans\ramhal-maaseh-shimshon\hebrewbooks_44075_ginzburg_dvir1927.pdf`
(read pages with the Read tool, parameter `pages`, a few pages at a time; printed page number = PDF page − 10;
the play starts on PDF page 15; part 1 ended on PDF page 19; the play has 1,030 verse lines up to PDF page 63, so
about 21 lines for each page; find your first page from that).

- Read each page of your part. Compare words and line division with the typed text. Record a difference only when
  you see it clearly in the scan: a wrong or missing letter, a wrong word, a clear fault in the points that changes
  the word. Do not record doubtful points.
- `fixes`: `["wrong", "right"]`, both with the vowel points copied from the `--show` output (copy enough of the line
  so that the wrong string is in the whole play exactly one time; the build stops when it is not found one time).
- `pages`: for each printed page that starts inside your part: the printed page number (PDF page − 10) and the first
  3–4 words of the first verse line (or other row) of that page, copied exactly from the `--show` output. If the page
  starts in the middle of a line, use the next line.
- If the scan and the typed text differ in the division of lines, do not change it; write it in your report.

## Report (your last message, short)

Lines translated; number of references and the result of `verses.py check`; result of `--check`; number of ⚠ notes;
fixes found (count); pages covered; anything that you could not solve; decisions that the owner must take.
