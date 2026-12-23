# Changelog

All notable changes to the dataset and its schema are recorded here.

## [Unreleased]

Initial development. The first public release will be `0.1.0`.

- 30 problems: AI-resolved, human-solved and open, described with the same dimensions.
- Schema of about 50 columns with sources per group; see `DATA_DICTIONARY.md`.
- Methodology, inclusion criteria and provenance rules in `METHODOLOGY.md`.
- README table generated from the first 5 rows of `data/dataset.csv` by `scripts/build_readme.py`.
- Area (`area_msc`, `area_name`) for 300 imported problems, taken from the `AMS` attribute in Formal Conjectures @ 4f79480.
- Web page `site/index.html`, self-contained with the dataset embedded by `scripts/build_site.py`: one filter row for every view, AI resolutions by month and developer, statement and proof measures, data completeness by collection, the FrontierMath: Erdős selection, a scatter plot with chosen axes, a sortable table and a profile panel for each problem.
- First measurements: surface statement tokens and Kolmogorov upper bound for 16 problems with Lean statements in Formal Conjectures (`scripts/measure_statements.py`).
- Logical level filled for all 30 problems.
- Removed the reserved column `irt_difficulty`: published per-problem, per-model results are too sparse to estimate it; `benchmark` and `empirical_source` remain.
- Results of the OpenAI math release (openai/math @ 25d68c0) matched to 52 rows, with sources from Formal Conjectures @ c92e9b90 and ai-math-catalogue:
  - credit corrected on 34 rows already counted as solved (for example `erdos-3`, previously credited to Bloom and Sisask);
  - 2 rows marked solved after Formal Conjectures changed their category (`erdos-416`, `fc-greensopenproblems-77`);
  - 15 new claims, 7 under review and 8 claimed (among them abc, credited to Claude and L. Alpöge as the first announcement, Schanuel, Beal and the Erdős sunflower problem);
  - `birch-swinnerton-dyer` moved to under review for the rank part.
  - The notes of `riemann-hypothesis` record OpenAI's independent claim.
