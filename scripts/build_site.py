"""Build the Ma'aseh Shimshon reader: docs/part-NN.html, docs/index.html, docs/work.json.

Usage: py -3.13 -I scripts/build_site.py              the whole reader
       py -3.13 -I scripts/build_site.py --show NN    print the Hebrew of part NN as the build sees it
       py -3.13 -I scripts/build_site.py --check NN   check part NN (counts, note calls, ⚠ marks); writes no file
The builder is in the build kit (openseforim/kit, module oskit.play: its first lines describe the files in data/
and the settings). The settings of this reader are in scripts/config.py.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config as C  # noqa: E402
from oskit import play  # noqa: E402


class Builder(play.Builder):
    def ed_lead(self, calls):
        return ("<p>From note 18 on, the number here is one higher than the number in the 1927 edition: the typed text "
                "counts a note of the Project Ben-Yehuda team as note 17.</p>"
                if any(int(c) >= 17 for c in calls) else "")


B = Builder(ROOT, C)
hebrew_blocks = B.hebrew_blocks

if __name__ == "__main__":
    B.run()
