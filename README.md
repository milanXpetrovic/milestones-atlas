# Milestones

**The Great Atlas of Mathematical Problems, their Difficulty and Complexity**

![status](https://img.shields.io/badge/status-early%20draft-orange)
![problems](https://img.shields.io/badge/problems%20in%20atlas-30-blue)
![data license](https://img.shields.io/badge/data-CC%20BY%204.0-green)
![code license](https://img.shields.io/badge/code-MIT-green)

Milestones is an atlas of mathematical problems. Each problem, whether resolved with AI, solved by humans or still open, gets the same **profile of independent dimensions** of complexity and difficulty, with a source for every value.

AI now resolves open problems every month, from minor Erdős problems to the Riemann hypothesis. Existing catalogues record *what* was solved and *by whom*. Milestones records **how hard it was**, and places those results on the same map as the classics, without collapsing anything into a single score or leaderboard.

## Two axes

- **Complexity** of the statement: how hard the problem is to *ask* (logical level, Busy Beaver size, Kolmogorov upper bound of the Lean statement).
- **Difficulty** of the resolution: how hard it was to *answer* (proof size, Mathlib dependency depth, years open, AI effort).

The two can be far apart: the Riemann hypothesis fits in a 744-state Turing machine, while its compact Lean proof runs to about 76,000 lines.

## Featured problems

<!-- FEATURED:START -->
| # | Problem | Area (MSC) | Resolved | Years open | Logical level | Solved by | Verification | Status | Autonomy |
|---|---|---|---|---|---|---|---|---|---|
| 1 | [Riemann hypothesis](https://en.wikipedia.org/wiki/Riemann_hypothesis) | Number theory (11M26) | 2026-11 | 167 | Π₁ | Claude (internal) + L. Alpöge | Lean | under review | human+AI |
| 2 | [Navier–Stokes existence and smoothness](https://en.wikipedia.org/wiki/Navier%E2%80%93Stokes_existence_and_smoothness) | Partial differential equations (35Q30) | 2026-09 | 26 | unknown | OpenAI internal model | Lean (released by OpenAI) | under review | AI |
| 3 | [Yang–Mills existence and mass gap](https://en.wikipedia.org/wiki/Yang%E2%80%93Mills_existence_and_mass_gap) | Mathematical physics / quantum field theory (81T13) | 2026-10 (partial) | 26 | unknown | OpenAI internal model | Lean + expert committee (chair D. Gross) | under review | AI |
| 4 | [Birch and Swinnerton-Dyer conjecture](https://en.wikipedia.org/wiki/Birch_and_Swinnerton-Dyer_conjecture) | Number theory / arithmetic geometry (11G40) | 2026-10 (partial) | – | unknown | OpenAI internal model | not independently verified | claimed | AI |
| 5 | [P versus NP](https://en.wikipedia.org/wiki/P_versus_NP_problem) | Theoretical computer science (68Q15) | – | 55 | Π₂ | – | – | open | – |
| 6 | [Hodge conjecture](https://en.wikipedia.org/wiki/Hodge_conjecture) | Algebraic geometry (14C30) | – | 76 | unknown | – | – | open | – |
| 7 | [Poincaré conjecture](https://en.wikipedia.org/wiki/Poincar%C3%A9_conjecture) | Geometric topology (57K30) | 2003 | 99 | unknown | G. Perelman | experts | accepted | human |
| 8 | [Jacobian conjecture (dimension ≥ 3)](https://en.wikipedia.org/wiki/Jacobian_conjecture) | Algebraic geometry (14R15) | 2026-07 | 87 | Σ₁ | Claude Fable 5 + L. Alpöge | Isabelle/HOL + Lean + experts | accepted | human+AI |
| 9 | [Hopf problem (complex structure on S⁶)](https://en.wikipedia.org/wiki/Hopf_problem) | Complex geometry (32J17) | 2026-08 | 79 | unknown | Claude (internal) + L. Alpöge | experts (independent reconstructions) + partial Lean | under review | human+AI |
| 10 | [Erdős unit distance conjecture](https://en.wikipedia.org/wiki/Unit_distance_graph) | Discrete geometry (52C10) | 2026-05 | 80 | higher | OpenAI internal model | experts | accepted | AI |
| 11 | [Exponential Time Hypothesis](https://en.wikipedia.org/wiki/Exponential_time_hypothesis) | Theoretical computer science (68Q17) | 2026-10 | 27 | higher | OpenAI internal model | Lean (OpenAI) | under review | AI |
| 12 | [Erdős problem #1196 (primitive sets)](https://www.erdosproblems.com/1196) | Number theory | 2026-04 | 60 | higher | GPT-5.4 Pro (prompted by L. Price) | experts + Lean | accepted | AI |
| 13 | [Erdős problem #728 (factorial divisibility gap)](https://www.erdosproblems.com/728) | Number theory (11B65) | 2026-01 | – | Π₂ | GPT-5.2 Pro + Aristotle | Lean + experts | accepted | AI |
| 14 | [Fermat's Last Theorem](https://en.wikipedia.org/wiki/Fermat%27s_Last_Theorem) | Number theory (11D41) | 1994 | 357 | Π₁ | A. Wiles (with R. Taylor) | experts | accepted | human |
| 15 | [Four colour theorem](https://en.wikipedia.org/wiki/Four_color_theorem) | Graph theory (05C15) | 1976 | 124 | Π₁ | K. Appel & W. Haken (computer-assisted) | Coq + experts | accepted | human |
| 16 | [Kepler conjecture](https://en.wikipedia.org/wiki/Kepler_conjecture) | Discrete geometry (52C17) | 1998 | 387 | unknown | T. Hales (computer-assisted) | HOL Light + Isabelle (Flyspeck) + experts | accepted | human |
| 17 | [Continuum hypothesis](https://en.wikipedia.org/wiki/Continuum_hypothesis) | Set theory / logic (03E50) | 1963 | 85 | non-arithmetical | K. Gödel (1940), P. Cohen (1963) | experts | accepted | human |
| 18 | [Goldbach's conjecture](https://en.wikipedia.org/wiki/Goldbach%27s_conjecture) | Number theory (11P32) | – | 284 | Π₁ | – | – | open | – |
| 19 | [Twin prime conjecture](https://en.wikipedia.org/wiki/Twin_prime) | Number theory (11N05) | – | 177 | Π₂ | – | – | open | – |
| 20 | [Collatz conjecture](https://en.wikipedia.org/wiki/Collatz_conjecture) | Number theory / dynamical systems | – | 89 | Π₂ | – | – | open | – |
<!-- FEATURED:END -->

## Key resources

- [AI contributions to Erdős problems](https://github.com/teorth/erdosproblems/wiki/AI-contributions-to-Erd%C5%91s-problems): community wiki of AI results on Erdős problems, linked to erdosproblems.com
- [ai-math-catalogue](https://github.com/icyklop/ai-math-catalogue): ongoing catalogue of AI-assisted results across mathematics
- [erdosproblems.com](https://www.erdosproblems.com/): status and logical classification of Erdős problems
- [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures): Lean statements of open conjectures
- [Determination of the fifth Busy Beaver value](https://arxiv.org/abs/2509.12337): the Busy Beaver scale and its current limits
- [MathlibGraph](https://huggingface.co/datasets/MathNetwork/MathlibGraph): dependency graph of Mathlib, used for proof-dependency measures

## More

- [`data/dataset.csv`](data/dataset.csv): all problems, all columns, with sources
- [`DATA_DICTIONARY.md`](DATA_DICTIONARY.md): what each column means
- [`METHODOLOGY.md`](METHODOLOGY.md): inclusion criteria, measurement caveats, provenance rules
- [`CONTRIBUTING.md`](CONTRIBUTING.md): how to add or correct a problem (every change needs a source)
- [`CITATION.cff`](CITATION.cff): how to cite

The table shows the first 20 problems of `data/dataset.csv` and is generated by `scripts/build_readme.py`.
