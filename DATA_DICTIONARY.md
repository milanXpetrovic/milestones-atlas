# Data dictionary

Definitions for every column in [`data/dataset.csv`](data/dataset.csv). Each entry says exactly which value goes into the column, so that two people filling the same row write the same thing.

## Conventions

- **Empty cell** means *not known or not yet recorded*. It never means zero, "no" or "not applicable".
- **`-`** means *not applicable*: the question has no answer for this problem (for example `autonomy` of an open problem). It is used only in columns that list it as an allowed value.
- **Zero** is a real measured or documented value, never a placeholder.
- **Multiple values** in one cell (several sources, several MSC classes) are separated by ` | ` (space, vertical bar, space).
- **Dates** are ISO 8601: `YYYY-MM-DD`, or `YYYY-MM` / `YYYY` when the source gives no exact day.
- **Sources.** `*_source` columns cover all fields of their group unless a field has its own source column. Allowed forms: a URL; `measured: <script> @ <repository> <commit>`; or `curator: <one-line justification>`.
- **Bounds.** Every measure states what kind of value it is: an *upper bound* (the true value is at most this, because a concrete object of this size is known), a *lower bound* (the true value is at least this), or *exact* (a documented fact). See `METHODOLOGY.md`.
- **Reported versus measured.** A column described as measured contains only values produced by our scripts. Figures quoted from publications go into `notes`, never into a measured column.

## Identification

| Column | Type | Description |
|---|---|---|
| `id` | string | Unique slug, lowercase with hyphens (`erdos-728`, `riemann-hypothesis`, `fc-<collection>-<name>` for other Formal Conjectures imports). Never changes once assigned. |
| `name` | string | Common name of the problem, as used in its main source. |
| `alt_ids` | string | Other identifiers, ` | `-separated: `Erdős #728`, OEIS A-number, `Hilbert 8`, `Smale 1`, `Clay Millennium`. |
| `area_name` | string | Readable name of the first area in `area_msc` (e.g. `Number theory`). |
| `area_msc` | string | MSC2020 codes, ` | `-separated. Curated rows use the most specific code known (`11M26`); rows imported from Formal Conjectures use the two-digit classes of the theorem's `AMS` attribute, in the order given there (Formal Conjectures does not mark a primary class). |
| `problem_url` | URL | Canonical statement of the problem (problem database entry, original paper or encyclopedia page). |
| `wikipedia_url` | URL | English Wikipedia article about this problem, if one exists. Used for the link in the README table; falls back to `problem_url`. |

## Links to existing catalogues

| Column | Type | Description |
|---|---|---|
| `erdosproblems_id` | integer | Problem number on erdosproblems.com, if the problem is an Erdős problem. |
| `ai_math_catalogue_entry` | URL | Matching entry in icyklop/ai-math-catalogue. *Reserved: not yet populated.* |

## Resolution (source: `solution_source`)

| Column | Type | Description |
|---|---|---|
| `status` | enum | Acceptance by the mathematical community, independent of formal verification. `open`: no accepted resolution. `accepted`: published in a refereed venue, or listed as solved by the curated database of its collection (erdosproblems.com, Formal Conjectures category `research solved`). `under review`: announced and checked by some experts or formally, acceptance pending. `claimed`: announced, not yet examined. `disputed`: substantive objections to correctness have been raised (not mere priority disputes). `withdrawn`: retracted by its authors. |
| `verification` | string | How correctness was checked, independent of `status`. Components from the fixed list `Lean`, `Coq`, `Isabelle`, `HOL Light`, `experts`, joined by ` + ` in that order (e.g. `Lean + experts`), or `none` when nothing is reported. Qualifications (who checked, partial checks) go into `notes`. |
| `solved_date` | date | Date of the first public announcement of the resolution. Empty for open problems. |
| `solved_by` | string | Short credit line for display: AI system and/or people (`GPT-5.2 Pro + Aristotle`, `Claude (internal) + L. Alpöge`, `A. Wiles`). Empty for open problems and when not yet recorded. |
| `ai_system` | string | Exact model and version as reported (`GPT-5.2 Pro`), plus tools (`+ Aristotle (Harmonic)`). If the developer did not name the model: `<developer> internal model, not disclosed`. Never guessed. `-` when no AI was involved. |
| `organization` | string | People or organisation behind the result. |
| `autonomy` | enum | `AI`: the resolution is credited to an AI system, with people only prompting or checking. `human+AI`: people and AI are both credited with mathematical contributions. `human`: no AI involved. `-`: problem is open. Empty: not yet recorded. |
| `result_type` | enum | `proof`, `disproof`, `counterexample`, `construction`, `independence`, `partial`. Append ` (claimed)` while `status` is `claimed`. |
| `novelty` | enum | Whether the resolution was new when announced. `new`; `similar prior work`: a closely related argument already existed; `prior solution found`: the problem turned out to be already solved. Empty for open problems and when not yet checked. |
| `solution_url` | URL | Main paper, manuscript, repository or announcement of the resolution. |

## Logical complexity

| Column | Type | Description |
|---|---|---|
| `logical_level` | enum | Position of the statement in the arithmetical hierarchy: `Sigma1`, `Pi1`, `Sigma2`, `Pi2`, `higher` (three or more alternating quantifier blocks), `non-arithmetical` (provably not a statement about natural numbers), `unknown` (no arithmetical reformulation is known). Empty: not yet classified. Upper bound: a simpler equivalent formulation may exist. |
| `logical_level_source` | source | Classification of erdosproblems.com where available, otherwise `curator:` with the quantifier prefix as justification. |
| `bb_type` | enum | Which Busy Beaver measure applies, determined by `logical_level`: `BB` (Σ₁/Π₁), `BBB` (Σ₂/Π₂), `-` (any other level). Empty when `logical_level` is empty. |
| `bb_states` | integer | Number of states of the smallest **known** Turing machine that halts if and only if the statement fails. Upper bound. |
| `bb_source` | source | Paper or repository containing that machine. |

## Formal statement (source: `statement_source`)

All values in this group come from one pinned snapshot of Formal Conjectures. Measures 1–2 are produced in `code-atlas` (see its `CLAUDE.md`); surface measures by `scripts/measure_statements.py`.

| Column | Type | Description |
|---|---|---|
| `lean_statement` | URL | Theorem in Formal Conjectures at the pinned commit: `https://github.com/google-deepmind/formal-conjectures/blob/<commit>/<file>#L<line>`. |
| `statement_tokens` | integer | Tokens in the normalised surface statement (binders and type of the theorem only). Upper bound on statement length. |
| `statement_kolmogorov_bytes` | integer | Compressed size of the normalised surface statement, in bytes. Upper bound. |
| `statement_closure_constants` | integer | Number of constants in the definitional closure D(s): the theorem's type and, recursively, the types and bodies of every definition, structure and instance it uses, never the proofs of theorems; Lean core (`Init`, `Std`, `Lean`) excluded. Upper bound. |
| `statement_closure_expr_nodes` | integer | Total number of expression nodes over the types and followed bodies of D(s). Upper bound. |
| `statement_closure_kolmogorov_bytes` | integer | Compressed size of the normalised source text of all declarations in D(s), concatenated in sorted name order. Constants without source text (see next column) are missing from it. |
| `constants_without_source` | integer | Constants in D(s) that have no source text (compiler-generated auxiliaries such as `match_N`, `_proof_N`). Exact. |
| `statement_def_depth` | integer | Length, in edges, of the longest chain of uses in D(s) starting at the statement; constants with no non-excluded dependencies have depth 0. Upper bound. |

## Formal proof (source: `proof_source`)

Measured in `code-atlas` from proof repositories published by their authors. P(t), *the proof's own declarations*, are the constants reachable from the main theorem, following proofs, that are defined in the proof repository's own source files; the closure stops at Mathlib, Batteries, every other Lake dependency and Lean core.

| Column | Type | Description |
|---|---|---|
| `lean_proof` | URL | File of the formal proof at a pinned commit: `https://github.com/<owner>/<repo>/blob/<commit>/<path>`. `reported` if a formal proof is announced but not located. Empty if none. |
| `proved_theorem` | string | Fully qualified name of the theorem actually proved. May differ from the statement in `lean_statement` (a variant or a special case); the difference is explained in `notes`. |
| `proof_version` | string | What was measured: `commit <hash>, <path>, Lean <version>`, plus the edition when several exist (e.g. `compact edition`). Required whenever any proof measure is filled. |
| `axioms` | string | Axioms the main theorem depends on (output of `#print axioms`), ` | `-separated. Any axiom beyond `propext`, `Classical.choice`, `Quot.sound` is flagged in `notes`; `sorryAx` invalidates all proof measures of the row. |
| `proof_own_modules` | integer | Number of distinct modules of the proof repository that contain declarations in P(t). Exact. |
| `proof_lines` | integer | Non-blank, non-comment source lines of all declarations in P(t). Measured only; upper bound on the length of a proof. |
| `proof_tokens` | integer | Tokens of the normalised source of P(t), tokenised as for statements. Upper bound. |
| `proof_kolmogorov_bytes` | integer | Compressed size of the normalised source of P(t). Upper bound; 8 × this value is also the base-2 logarithm of an upper bound on the cost of finding the proof by blind search. |
| `proof_lemmas` | integer | Number of theorems and lemmas in P(t), including the main theorem. |
| `proof_new_defs` | integer | Number of non-theorem constants in P(t): definitions, structures, inductives, instances. |
| `proof_mathlib_constants` | integer | Distinct library constants (Mathlib, Batteries and other dependencies) used directly by declarations in P(t). |
| `dependency_depth` | integer | Length, in edges, of the longest chain of uses starting at the main theorem, over P(t) and the library constants it uses (library constants expanded by the closure rules of `statement_closure_constants`). |

## Verification cost (source: `proof_source`)

Machine-independent only; depend on the Lean version recorded in `proof_version`. Hardware measures (time, memory, instruction counts) are deliberately not recorded.

| Column | Type | Description |
|---|---|---|
| `proof_check_heartbeats` | integer | Heartbeats consumed while elaborating the declarations of P(t), dependencies prebuilt, `maxHeartbeats 0`. Median of three runs, rounded to the nearest thousand. |
| `proof_check_heartbeats_spread` | integer | Maximum minus minimum of the three unrounded run totals, in heartbeats. |
| `proof_term_tree_nodes` | integer | Sum over P(t) of the size of each proof term counted as a tree (every occurrence of a shared subterm counted). May be very large. |
| `proof_term_dag_nodes` | integer | The same terms counted as directed acyclic graphs: each distinct subterm counted once per declaration, then summed over P(t). |

## History and effort (source: `history_source`)

| Column | Type | Description |
|---|---|---|
| `year_posed` | integer | Year the problem was first stated in the form recorded in `name`. |
| `years_open` | integer | Year of `solved_date` minus `year_posed`; for open problems, year of `date_checked` minus `year_posed` (a lower bound). Context only: duration reflects attention as much as difficulty. |
| `prize` | string | Prize attached to the problem, with currency (`USD 500`). |

## AI effort (source: `effort_source`)

Only figures published by the developers or by independent reports. Never estimated.

| Column | Type | Description |
|---|---|---|
| `ai_time` | string | Reported wall-clock time, with unit (`~80 min`). |
| `ai_cost` | string | Reported cost or compute, with unit. *Reserved: not yet populated.* |
| `ai_attempts` | string | Reported runs, attempts or agents. |

## Empirical difficulty (source: `empirical_source`)

*Reserved: not yet populated.*

| Column | Type | Description |
|---|---|---|
| `benchmark` | string | Benchmarks containing the problem, ` | `-separated. |

## Maintenance

| Column | Type | Description |
|---|---|---|
| `notes` | string | Free text: caveats, variants, disputes, reported figures, reasons why a measure is missing. |
| `date_added` | date | When the row was added. |
| `date_checked` | date | When the row was last checked against its sources. |

## Measurement methods

**Surface statement:** the binders and type of the theorem, from its name up to `:= by` / `:= sorry`. Definitions the statement refers to are not included.

**Normalisation:** remove comments, collapse all whitespace to single spaces.

**Tokens:** identifiers (Unicode letters, digits, `_`, `'`, `.`), numbers, and every other non-space character as one token.

**Kolmogorov upper bound:** minimum of raw LZMA2 (preset 9e) and raw DEFLATE (level 9) compressed size, in bytes. Raw streams are used because container headers would dominate short inputs. The same method is used for statements, closures and proofs; changing it means re-measuring every row.

**Closures and proof measures:** defined precisely in `code-atlas/CLAUDE.md`; results are recorded with the toolchain, library version and commits used.