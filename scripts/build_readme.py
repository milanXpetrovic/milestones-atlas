"""Regenerate the featured-problems table in README.md from data/dataset.csv.

Usage: python scripts/build_readme.py
The first 20 rows of the CSV are shown, in file order.
"""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAX_FEATURED = 20
START, END = "<!-- FEATURED:START -->", "<!-- FEATURED:END -->"
LEVELS = {"Sigma1": "Σ₁", "Pi1": "Π₁", "Sigma2": "Σ₂", "Pi2": "Π₂"}


def short(text):
    text = text.split(";")[0].strip()
    text = re.sub(r"\s*\(described[^)]*\)", "", text)
    return text


def dash(v):
    return "–" if v in ("", "-") else v


def cell(r):
    url = r["wikipedia_url"] or r["problem_url"]
    name = f'[{r["name"]}]({url})' if url else r["name"]
    area = f'{r["area_name"]} ({r["area_msc"]})' if r["area_msc"] else r["area_name"]
    resolved = r["solved_date"][:7] if r["solved_date"] else "–"
    if r["result_type"].startswith("partial"):
        resolved += " (partial)"
    return [dash(v) for v in (
        name, area, resolved, r["years_open"],
        LEVELS.get(r["logical_level"], r["logical_level"]),
        r["solved_by"], short(r["verification"]), r["status"],
        r["autonomy"],
    )]


def main():
    rows = list(csv.DictReader(open(ROOT / "data/dataset.csv", encoding="utf-8")))
    featured = rows[:MAX_FEATURED]
    head = ["#", "Problem", "Area (MSC)", "Resolved", "Years open", "Logical level",
            "Solved by", "Verification", "Status", "Autonomy"]
    lines = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    lines += ["| " + " | ".join([str(i)] + cell(r)) + " |" for i, r in enumerate(featured, 1)]
    block = START + "\n" + "\n".join(lines) + "\n" + END
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    readme = re.sub(re.escape(START) + ".*?" + re.escape(END), block, readme, flags=re.S)
    badge = f"![problems](https://img.shields.io/badge/problems%20in%20atlas-{len(rows)}-blue)"
    readme = re.sub(r"!\[problems\]\([^)]*\)", badge, readme, count=1)
    (ROOT / "README.md").write_text(readme, encoding="utf-8")
    print(f"{len(featured)} featured rows written")


if __name__ == "__main__":
    main()
