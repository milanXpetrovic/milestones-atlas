"""Surface measures of Lean statements: token count and a Kolmogorov upper bound.

Usage:
    python scripts/measure_statements.py PATH_TO_FORMAL_CONJECTURES [--write]

For every row whose `lean_statement` points to a Formal Conjectures file and line
(`.../blob/<commit>/<path>#L<line>`), the script reads the theorem starting at that line,
checks that the local checkout is at the same commit, and computes:

- statement_tokens: number of tokens in the normalised statement,
- statement_kolmogorov_bytes: min over raw LZMA2 (preset 9e) and raw DEFLATE (level 9)
  of the compressed size of the normalised statement, in bytes,
- area_msc / area_name, only for rows where area_name is empty: the theorem's
  `AMS` attribute (MSC2020 top-level codes, as listed, separated by " | "), and the
  name of the first code. Curated areas are never overwritten.

"Surface" means only the theorem's own binders and type are measured, not the definitions
it refers to (see METHODOLOGY.md). With --write, results are written back to the CSV.
"""
import csv
import lzma
import re
import subprocess
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "data/dataset.csv"
LINK = re.compile(r"formal-conjectures/blob/(?P<commit>[0-9a-f]+)/(?P<path>[^#]+)#L(?P<line>\d+)")
END = re.compile(r":=\s*(by\b|sorry\b)")
TOKEN = re.compile(r"[^\W\d][\w'.]*|\d+|\S", re.UNICODE)
AMS = re.compile(r"\bAMS((?:\s+\d+)+)")
# MSC2020 top-level classes that occur in the dataset, with short names used as area_name.
MSC_NAMES = {
    "03": "Mathematical logic", "05": "Combinatorics", "06": "Order and lattices", "08": "General algebraic systems",
    "11": "Number theory", "12": "Field theory", "13": "Commutative algebra",
    "14": "Algebraic geometry", "15": "Linear algebra", "16": "Associative rings and algebras", "17": "Nonassociative rings and algebras",
    "18": "Category theory", "19": "K-theory", "20": "Group theory", "22": "Topological groups and Lie groups", "26": "Real functions",
    "28": "Measure and integration", "30": "Complex functions", "31": "Potential theory", "32": "Several complex variables", "33": "Special functions",
    "35": "Partial differential equations", "37": "Dynamical systems",
    "39": "Difference and functional equations", "40": "Sequences and series", "41": "Approximations and expansions",
    "42": "Harmonic analysis", "46": "Functional analysis", "47": "Operator theory", "49": "Calculus of variations and optimal control",
    "51": "Geometry", "52": "Discrete geometry", "54": "General topology",
    "57": "Geometric topology", "58": "Global analysis", "60": "Probability theory", "70": "Mechanics of particles and systems", "78": "Optics and electromagnetic theory", "68": "Theoretical computer science", "81": "Quantum theory",
    "91": "Game theory and social sciences", "94": "Information and communication theory",
}


def extract(text, line):
    """Return the binders and type of the theorem declared at `line` (1-based)."""
    lines = text.splitlines()
    rest = "\n".join(lines[line - 1:])
    m = re.match(r"\s*(theorem|lemma)\s+\S+", rest)
    if not m:
        raise ValueError(f"no theorem at line {line}")
    body = rest[m.end():]
    end = END.search(body)
    if not end:
        raise ValueError(f"no ':= by' after line {line}")
    return body[:end.start()]


def ams_codes(text, line):
    """Return the MSC codes in the `AMS` attribute of the theorem declared at `line` (1-based)."""
    before = "\n".join(text.splitlines()[:line - 1])
    start = before.rfind("@[")
    block = before[start:].strip() if start >= 0 else ""
    if not block.endswith("]"):
        raise ValueError(f"no attribute block directly above line {line}")
    m = AMS.search(block)
    if not m:
        raise ValueError(f"no AMS tag above line {line}")
    return [f"{int(c):02d}" for c in m.group(1).split()]


def normalise(statement):
    statement = re.sub(r"/-.*?-/", " ", statement, flags=re.S)
    statement = re.sub(r"--[^\n]*", " ", statement)
    return re.sub(r"\s+", " ", statement).strip()


def kolmogorov_bytes(s):
    data = s.encode("utf-8")
    lz = lzma.compress(data, format=lzma.FORMAT_RAW,
                       filters=[{"id": lzma.FILTER_LZMA2, "preset": 9 | lzma.PRESET_EXTREME}])
    co = zlib.compressobj(9, zlib.DEFLATED, -15)
    df = co.compress(data) + co.flush()
    return min(len(lz), len(df))


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    fc = Path(sys.argv[1])
    head = subprocess.run(["git", "-C", str(fc), "rev-parse", "HEAD"],
                          capture_output=True, text=True, check=True).stdout.strip()
    rows = list(csv.DictReader(open(CSV_PATH, encoding="utf-8")))
    for r in rows:
        m = LINK.search(r["lean_statement"])
        if not m:
            continue
        if not head.startswith(m["commit"]):
            sys.exit(f'{r["id"]}: checkout is at {head[:7]}, CSV expects {m["commit"]}')
        text = (fc / m["path"]).read_text(encoding="utf-8")
        s = normalise(extract(text, int(m["line"])))
        r["statement_tokens"] = str(len(TOKEN.findall(s)))
        r["statement_kolmogorov_bytes"] = str(kolmogorov_bytes(s))
        codes = ams_codes(text, int(m["line"]))
        unknown = [c for c in codes if c not in MSC_NAMES]
        if unknown:
            sys.exit(f'{r["id"]}: add MSC class {unknown} to MSC_NAMES')
        area = ""
        if not r["area_name"]:
            r["area_msc"] = " | ".join(codes)
            r["area_name"] = MSC_NAMES[codes[0]]
            area = f'  area {r["area_msc"]} -> {r["area_name"]}'
        print(f'{r["id"]:28} {r["statement_tokens"]:>4} tokens {r["statement_kolmogorov_bytes"]:>4} bytes{area}')
    if "--write" in sys.argv:
        with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=rows[0].keys())
            w.writeheader()
            w.writerows(rows)


if __name__ == "__main__":
    main()
