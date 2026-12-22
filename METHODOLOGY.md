# Methodology

How problems are selected, how each dimension is measured, and how sources are recorded. Column definitions are in [`DATA_DICTIONARY.md`](DATA_DICTIONARY.md).

## Dimensions

| Group | Measures | Axis |
|---|---|---|
| Logical | arithmetical-hierarchy level, Busy Beaver / Beeping Busy Beaver size | complexity |
| Lean statement | token count, compressed size (Kolmogorov upper bound) | complexity |
| Lean proof | lines, compressed size, lemmas, new definitions, dependency depth in Mathlib | difficulty |
| History | year posed, years open, prize | difficulty |
| AI effort | cost, time, attempts (when published) | difficulty |
| Empirical | benchmark membership | difficulty |

Important caveats:

- **Busy Beaver size is an upper bound** from the smallest *known* machine, and measures the statement, not the proof. It applies directly only to Π₁/Σ₁ statements; Π₂ statements are marked BBB, and higher levels are marked "–".
- **Statement measures are currently surface measures.** Only the theorem's own text is measured, not the Mathlib or local definitions it uses. A statement that names a large Mathlib definition (the Riemann hypothesis is the single token `RiemannHypothesis`) therefore looks smaller than one written out in elementary terms. A full measure over the definitional closure is planned.
- **Kolmogorov complexity is uncomputable.** Compressed size is an upper bound and depends on the compressor; one fixed method is used for all entries (see the data dictionary).
- **Lean proof size depends on the version.** The version measured is always recorded.
- **Logical level** is taken from the Erdős problems database where available, otherwise assigned by the curator with a short justification.

## Inclusion criteria

Milestones is an atlas: every problem is described with the same dimensions, whether it was resolved with AI, solved by humans, or is still open. How a problem was solved is data (`solved_by`, `autonomy`, `novelty`), not a reason to include or exclude it.

A problem is eligible if:

1. it is stated as a **precise mathematical statement** (from any field, including logic, theoretical computer science and mathematical physics),
2. it is **notable**: on a recognised problem list (Millennium, Hilbert, Smale, Erdős, …), widely regarded as a landmark, or the subject of a public AI-assisted result,
3. its basic dimensions (identification, status, logical level, history) can be filled **with sources**.

Problems resolved with AI are added with priority, since comparing them with human-solved and open problems is the main use of the atlas. Results are included whatever their acceptance: `status` (`open`, `accepted`, `under review`, `claimed`, `disputed`, `withdrawn`) describes acceptance by the mathematical community, and `verification` describes how correctness was checked, so a Lean-verified proof can still be `under review`. Open problems are milestones still ahead.

## Provenance

Every value has a source. To keep the table readable, sources are recorded **per group** (for example, one `solution_source` for all solution fields); a field gets its own source column only when it comes from elsewhere. Sources are of three kinds:

- **external**: a URL to a paper, announcement or catalogue entry,
- **measured**: produced by a script on a specific commit of a Lean repository,
- **curator**: a judgement by the maintainers, always with a one-line justification.

Multiple sources are separated by ` | `.
