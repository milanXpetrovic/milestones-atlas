"""Embed data/dataset.csv into site/index.html.

Usage: python scripts/build_site.py
site/index.html is self-contained: styles, page code and the dataset sit in
one file, so it works when opened from disk or served from anywhere. This
script replaces the single `const EMBEDDED_CSV = ...;` line with the current
CSV. Run it after every change to the dataset.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "data" / "dataset.csv"
HTML = ROOT / "site" / "index.html"
LINE = re.compile(r"^const EMBEDDED_CSV = .*;$", re.M)


def main():
    text = CSV.read_text(encoding="utf-8")
    html = HTML.read_text(encoding="utf-8")
    # json.dumps gives a valid JS string literal; escape "</" so the CSV cannot close the <script> tag.
    literal = json.dumps(text, ensure_ascii=False).replace("</", "<\\/")
    new, n = LINE.subn(lambda _: f"const EMBEDDED_CSV = {literal};", html)
    if n != 1:
        raise SystemExit(f"expected one EMBEDDED_CSV line in {HTML}, found {n}")
    HTML.write_text(new, encoding="utf-8")
    rows = text.count("\n") - 1
    print(f"Embedded {rows} rows from {CSV.relative_to(ROOT)} into {HTML.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
