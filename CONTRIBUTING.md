# Contributing to Milestones

Thank you for helping. Milestones is only as good as its sources, so every change needs one.

## Proposing a new problem

Open an issue or pull request with:

1. the problem and a link to its statement,
2. the AI-assisted result and a link to it,
3. evidence that the problem was open before the result,
4. at least the required columns (see `DATA_DICTIONARY.md`): identification, solution group with `solution_source`, `logical_level` with its source, and history.

Other columns can be left empty and filled later.

## Featured table

The README table is generated. After changing `data/dataset.csv`, run `python scripts/build_readme.py` and commit both files. The table shows the first 20 rows of the CSV, so row order decides what appears on the front page. Then run `python scripts/build_site.py` to embed the updated CSV into `site/index.html`.

## Correcting a value

Change the cell in `data/dataset.csv`, update the matching `*_source` column, set `date_checked` to today, and explain the change in the pull request.

## Rules

- No value without a source. Curator judgements must start with `curator:` and give a one-line reason.
- Do not delete a disputed or withdrawn result; change its `status` instead.
- Do not add an overall score or ranking column. Milestones records profiles, not leaderboards.
- Keep `id` values stable once published.
