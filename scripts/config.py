"""Settings of the Ma'aseh Shimshon reader, used by build_site.py."""

SLUG = "maaseh-shimshon"
TITLE_HE = "מעשה שמשון"
BY_ID = 7800
# Anchors of the acts and scenes on the Project Ben-Yehuda page (read 10-Dec-2026): (act, scene) -> id
BY_ANCHORS = {
    (1, 0): 54, (1, 1): 56, (1, 2): 126, (1, 3): 170, (1, 4): 242, (1, 5): 298, (1, 6): 336, (1, 7): 383,
    (1, 8): 428, (1, 9): 486, (1, 10): 558, (1, 11): 946, (1, 12): 1068, (1, 13): 1187, (1, 14): 1213,
    (1, 15): 1272, (2, 0): 1350, (2, 1): 1353, (2, 2): 1476, (2, 3): 1567, (2, 4): 1641, (2, 5): 1678,
    (2, 6): 1747, (2, 7): 1834, (3, 0): 1883, (3, 1): 1885, (3, 2): 1953, (3, 3): 1976, (3, 4): 2021,
    (3, 5): 2116, (3, 6): 2516, (3, 7): 2602,
}
FIRST_PAGE, LAST_PAGE = 4, 49   # printed pages of the play (the list of speakers is on p. 4)
SCAN = "https://hebrewbooks.org/pdfpager.aspx?req=44075&pgnum={}"
PDF_OFFSET = 10  # file page of the HebrewBooks PDF = printed page + 10 (the text begins on printed p. 5 = file page 15)

# number: (title, subtitle, first (act, scene), last (act, scene)). Act 0 is the list of speakers and the author's
# description of the figures.
PARTS = {
    1: ("The speakers, and Act 1, scenes 1–4",
        "The list of speakers and the figures of the allegory; Samson calls on Might in the camp of Dan; Desire "
        "aims at Samson's heart; Samson sees the woman of Timnah and asks his father for her",
        (0, 0), (1, 4)),
    2: ("Act 1, scenes 5–10",
        "The lion on the way to Timnah; Samson and the woman of Timnah; the honey in the lion; the wedding feast and "
        "the riddle; the Philistines threaten the woman; Deceit and Desire come to her",
        (1, 5), (1, 10)),
    3: ("Act 1, scenes 11–15",
        "The woman weeps and presses Samson, and he tells her the answer; she tells the Philistines; they answer the "
        "riddle; Samson pays the wager and speaks against the deceit of women",
        (1, 11), (1, 15)),
    4: ("Act 2",
        "Samson goes back to his wife; her father has given her to another; the fire in the fields; the men of Judah "
        "bind Samson; the jawbone of the ass; the gates of Gaza",
        (2, 0), (2, 7)),
    5: ("Act 3, scenes 1–5",
        "The Philistines and Delilah; the palace of Bribery; Delilah binds Samson three times and learns his secret",
        (3, 0), (3, 5)),
    6: ("Act 3, scenes 6–7",
        "Samson in the prison; the feast of the Philistines and the death of Samson",
        (3, 6), (3, 7)),
}
PLAN = ""

# Printed page -> the first words of the row on which the page starts (checked on the scan).
PAGES = {
    4: "[ואלה",
    5: "ראש א",
    6: "יָפִיץ עֲנַן",
    7: "אַךְ מֵיְיָ",
    8: "וְתַאֲוַת לִבִּי",
    9: "הָעֲרֵלִים",
}

# Typing faults of the Project Ben-Yehuda text, corrected after the scan (wrong, right). Each must be found once.
FIXES = [
    ("חוֹתן שִׁמְשׁוֹן", "חוֹתֵן שִׁמְשׁוֹן"),
    ("כנפיים ככנפי", "כנפים ככנפי"),
    ("הוֹי אַשֶׁת חָיִל", "הוֹי אֵשֶׁת חָיִל"),
    ("קַשְׂקַשּׂים", "קַשְׂקַשִּׂים"),
    ("יִתְחַדֵּש כָּעֵת", "יִתְחַדֵּשׁ כָּעֵת"),
    ("עוּרו שְׂעִפַּי", "עוּרוּ שְׂעִפַּי"),
    ("שׁמְשׁוֹן מוֹדָע", "שִׁמְשׁוֹן מוֹדָע"),
    ("אִם מִשּׁמֵי", "אִם מִשְּׁמֵי"),
    ("יִשּׁח לִפְנֵי", "יִשַּׁח לִפְנֵי"),
    ("תִּשּׂא תְשׁוּאוֹת", "תִּשָּׂא תְשׁוּאוֹת"),
    ("לַשּׁבִי", "לַשְּׁבִי"),
    ("אֶשּׂא רַגְלַי", "אֶשָּׂא רַגְלַי"),
    ("רָצוֹא וָשוֹב", "רָצוֹא וָשׁוֹב"),
    ("אֶדְרשָׁה", "אֶדְרֹשָׁה"),
    ("בַּל תּמְנַע", "בַּל תִּמְנַע"),
    ("יַשּׂיגוּ", "יַשִּׂיגוּ"),
]

ABOUT = """Moses Ḥayyim Luzzatto (Ramḥal; Padua 1707 – Acre 1746), the author of <i>Mesillat Yesharim</i>, wrote
<i>Ma'aseh Shimshon</i> ("The Story of Samson") in his youth, at about seventeen. It is a play in three acts on
Judges 13–16, in unrhymed Hebrew verse on the Italian model, with rhymed lines at the end of each scene. Beside
Samson, his father, the woman of Timnah, Delilah and the Philistines, four figures of allegory speak: Might, Desire,
Deceit and Bribery. Luzzatto wrote the play as an example for his book on rhetoric, <i>Leshon Limmudim</i>. It stayed
in manuscript for two hundred years, until Simon Ginzburg printed it in 1927."""

INDEX_BODY = """<h2>The Hebrew text</h2>
<ul>
<li><b>Base text:</b> the first edition, by Simon Ginzburg (Tel Aviv: Dvir, 1927), made from the manuscript. Scan:
<a href="https://hebrewbooks.org/44075">HebrewBooks 44075</a>. Ginzburg died in 1944.</li>
<li><b>Typed text:</b> <a href="https://benyehuda.org/read/7800">Project Ben-Yehuda, work 7800</a> (public domain),
with the vowel points and the editor's notes. Its page names as its source the anthology of Ḥ. Schirmann (Berlin:
Schocken, 1934), which reprints the text and the notes of the 1927 edition. It was compared with the scan line by line, and its typing faults were
corrected after the scan.</li>
<li><b>The editor's notes:</b> Ginzburg's notes (readings of the manuscript, explanations of hard lines) are given
after the text in Hebrew and English, with their numbers. A small number in the text is the call of such a note.</li>
</ul>

<h2>Method</h2>
<ul>
<li><b>Rows.</b> One row is one line of verse. The names of the speakers, the headings of the acts and scenes, and the
stage directions have rows of their own. Ramḥal calls an act <i>rosh</i> ("head") and a scene <i>ḥelek</i> ("part").</li>
<li><b>English.</b> Close to the Hebrew, line for line; the meter and the rhymes at the ends of the scenes are not
kept.</li>
<li><b>Biblical phrases.</b> The verse is built from phrases of the Bible. References in gray brackets identify them;
each was checked against the Hebrew text of the verse. Verse numbers are those of the Hebrew Bible.</li>
<li><b>Angle brackets</b> ⟨ ⟩ stand for the square brackets of the edition: words that the editor added.</li>
<li><b>Uncertain renderings</b> have the mark ⚠ and a note at the end of the page.</li>
<li><b>Translator.</b> The translation is by Claude (Anthropic), directed and reviewed by Ezra Brand.</li>
</ul>"""

WORK = {"schema": 1, "slug": SLUG, "order": 26, "kind": "translation",
        "title": "Moses Ḥayyim Luzzatto, *Ma'aseh Shimshon*", "short_title": "*Ma'aseh Shimshon*",
        "title_he": TITLE_HE, "author": "Moses Ḥayyim Luzzatto (Ramḥal, 1707–1746)", "source_lang": "Hebrew",
        "status_label": "Complete · 3 acts, 1,030 lines of verse",
        "start": "part-01.html", "start_label": "Act 1",
        "summary": "Ramḥal's play on Samson, written in his youth: Hebrew verse with an English translation line "
                   "by line.",
        "base_edition": {"label": "Tel Aviv: Dvir, 1927 (ed. S. Ginzburg); text from Project Ben-Yehuda",
                         "scan_url": "https://hebrewbooks.org/44075"},
        "method": "Line-aligned Hebrew and English; the typed Hebrew text compared with the scan.",
        "cite": "Moses Ḥayyim Luzzatto, *Ma'aseh Shimshon*, Hebrew text with English translation, ed. Ezra Brand. "
                "Open Seforim",
        "url": "https://openseforim.org/maaseh-shimshon/", "repo": "https://github.com/openseforim/maaseh-shimshon", "doi": "10.5281/zenodo.25419285",
        "licence": {"name": "CC BY-SA 4.0", "url": "https://creativecommons.org/licenses/by-sa/4.0/"}}

# --- the names and lines of the pages (read by the build kit's play builder, oskit.play) ---
SHORT = "Luzzatto, Ma'aseh Shimshon"
TITLE_HTML = "Moses Ḥayyim Luzzatto, <i>Ma'aseh Shimshon</i>"
SUBTITLE = 'The Story of Samson: a Hebrew play in verse, with an English translation line by line'
BACKGROUND_BLURB = 'Ramḥal and his play on Samson: the author, the form, the plot, the manuscript and the edition'
ED_NOTE = "the editor's note {n}"   # the name of one note of the edition
ED_HEAD = "The editor's notes (S. Ginzburg, 1927)"
# "About this text" of a part page; {n} is the number of verse lines
PART_ABOUT = """{n} lines of verse. One row is one line of verse; the names of the speakers and the stage directions
have rows of their own. References in <span class="ref">[gray brackets]</span> are the translator's identifications of
biblical phrases, each checked against the verse. <a class="warn" href="#notes">⚠</a> marks an uncertain rendering.
A small number is the call of a note of the editor, S. Ginzburg (1927). Angle brackets ⟨ ⟩ are the square brackets
of the edition. "p. 5" is the start of a page of the edition, with a link to the scan."""
