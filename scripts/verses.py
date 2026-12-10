"""Check Bible references against the Tanakh on disk: show, find, check (see the shared tool for the usage).
py -3.13 scripts/verses.py show "Judg 14:3"  |  find "כפיר אריות"  |  check data/part-01.en.txt"""
import runpy
from pathlib import Path

runpy.run_path(str(Path(__file__).resolve().parents[2] / "openseforim-site" / "tools" / "verses.py"), run_name="__main__")
