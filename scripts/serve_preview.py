"""Local preview of this reader at /maaseh-shimshon/ (the shared tool openseforim-site/tools/serve_reader.py).
Not used by the build.   py -3.13 scripts/serve_preview.py [port]"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "openseforim-site" / "tools"))
import serve_reader  # noqa: E402

serve_reader.serve("maaseh-shimshon", ROOT / "docs", int(sys.argv[1]) if len(sys.argv) > 1 else 8771)
