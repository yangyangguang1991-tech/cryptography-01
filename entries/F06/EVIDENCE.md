# CRY-01-F06 · Evidence and page map

The [reading copy](F06.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](F06.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–8](F06.pdf#page=3) | [145 · Optimal simulation error for statistical zero knowledge in distribution farness verification](papers/simulation-exponents/main.pdf) | [TeX](papers/simulation-exponents/main.tex) |
| [9–11](F06.pdf#page=9) | [051 · Feasibility, simulation and a dyadic converse for private farness verification](papers/feasibility/main.pdf) | [TeX](papers/feasibility/main.tex) |
| [12–15](F06.pdf#page=12) | [102 · Exact optimal simulation error at finite sample budgets for positive near thresholds](papers/optimum-error/main.pdf) | [TeX](papers/optimum-error/main.tex) |
| [16–22](F06.pdf#page=16) | [174 · A variational formula and certified linear programs for optimal finite-sample zero-knowledge error](papers/variational-formula/main.pdf) | [TeX](papers/variational-formula/main.tex) |
| [23–29](F06.pdf#page=23) | [115 · Polynomial communication for private verification of distribution farness with entangled soundness](papers/polynomial-table/main.pdf) | [TeX](papers/polynomial-table/main.tex) |
| [30–32](F06.pdf#page=30) | [023 · Commuting-operator soundness and a separation for two-exchange farness verification](papers/commuting-soundness/main.pdf) | [TeX](papers/commuting-soundness/main.tex) |

## Best simulation error at a finite sample budget

[Statement and model](F06.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Optimal simulation error for statistical zero knowledge in distribution farness verification](papers/simulation-exponents/main.pdf) · [Source](papers/simulation-exponents/main.tex)

   [1 Experiment and statements](F06.pdf#page=3) · [2 Converse by monotonicity of the simulator's score](F06.pdf#page=4) · [3 Attaining the bound to relative error tending to zero](F06.pdf#page=5) · [4 Joint exponents](F06.pdf#page=7)

2. [Feasibility, simulation and a dyadic converse for private farness verification](papers/feasibility/main.pdf) · [Source](papers/feasibility/main.tex)

   [1 Combined statement](F06.pdf#page=9) · [2 A tangent obstruction](F06.pdf#page=10) · [3 Why shared randomness cannot attain equality](F06.pdf#page=10)

3. [Exact optimal simulation error at finite sample budgets for positive near thresholds](papers/optimum-error/main.pdf) · [Source](papers/optimum-error/main.tex)

   [1 Model and statement](F06.pdf#page=12) · [2 A far family with hidden markers](F06.pdf#page=13) · [3 A test of the full view](F06.pdf#page=13) · [4 Matching construction and range](F06.pdf#page=14)

4. [A variational formula and certified linear programs for optimal finite-sample zero-knowledge error](papers/variational-formula/main.pdf) · [Source](papers/variational-formula/main.tex)

   [1 Scope and notation](F06.pdf#page=16) · [2 The game](F06.pdf#page=17) · [3 Lower bound from a hidden finite population](F06.pdf#page=18) · [4 Upper bound by a privately chosen table](F06.pdf#page=19) · [5 Certified finite linear programs](F06.pdf#page=21)

5. [Polynomial communication for private verification of distribution farness with entangled soundness](papers/polynomial-table/main.pdf) · [Source](papers/polynomial-table/main.tex)

   [1 Statement and conventions](F06.pdf#page=23) · [2 Samples and a masked comparison](F06.pdf#page=23) · [3 An encoding of a secret threshold](F06.pdf#page=24) · [4 Messages and honest simulation](F06.pdf#page=25) · [5 Soundness with entangled provers](F06.pdf#page=26) · [6 Resources and scope](F06.pdf#page=28)

6. [Commuting-operator soundness and a separation for two-exchange farness verification](papers/commuting-soundness/main.pdf) · [Source](papers/commuting-soundness/main.tex)

   [1 The boundary of soundness for the polynomial protocol](F06.pdf#page=30)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`manuscript-tests`](repro/manuscript-tests/) · [Saved output](repro/receipts/manuscript-tests/)

## Scope

The simulator distribution precedes the choice of reliability law. The table may depend on that law. Exact rational programs require rational input parameters. A finite protocol need not attain the infimum. For context, at $`a=0`$, $`0<e<1`$ and sufficiently large fixed $`m`$, the separate CRY-01-F05 theorem gives equality to its thinning benchmark for $`s/c>1/2`$ and a strict improvement for $`s/c\le1/2`$. Strict improvement at zero near distance requires a far threshold below one. The disjoint endpoint permits exact simulation in the stated example.
