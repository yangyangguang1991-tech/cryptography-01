# CRY-01-F08 · Evidence and page map

The [reading copy](F08.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](F08.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–4](F08.pdf#page=3) | [062 · Linear simulation cost for a fixed verifier budget](papers/fixed-budget/main.pdf) | [TeX](papers/fixed-budget/main.tex) |
| [5–10](F08.pdf#page=5) | [145 · Optimal simulation error for statistical zero knowledge in distribution farness verification](papers/simulation-exponents/main.pdf) | [TeX](papers/simulation-exponents/main.tex) |
| [11–13](F08.pdf#page=11) | [051 · Feasibility, simulation and a dyadic converse for private farness verification](papers/feasibility/main.pdf) | [TeX](papers/feasibility/main.tex) |
| [14–20](F08.pdf#page=14) | [115 · Polynomial communication for private verification of distribution farness with entangled soundness](papers/polynomial-table/main.pdf) | [TeX](papers/polynomial-table/main.tex) |
| [21–27](F08.pdf#page=21) | [174 · A variational formula and certified linear programs for optimal finite-sample zero-knowledge error](papers/variational-formula/main.pdf) | [TeX](papers/variational-formula/main.tex) |
| [28–30](F08.pdf#page=28) | [023 · Commuting-operator soundness and a separation for two-exchange farness verification](papers/commuting-soundness/main.pdf) | [TeX](papers/commuting-soundness/main.tex) |
| [31–34](F08.pdf#page=31) | [102 · Exact optimal simulation error at finite sample budgets for positive near thresholds](papers/optimum-error/main.pdf) | [TeX](papers/optimum-error/main.tex) |

## Fixed verifier budgets and large-budget limits

[Statement and model](F08.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Linear simulation cost for a fixed verifier budget](papers/fixed-budget/main.pdf) · [Source](papers/fixed-budget/main.tex)

   [1 Statement and construction](F08.pdf#page=3) · [2 A prior with variable block masses](F08.pdf#page=3) · [3 Removing the bias](F08.pdf#page=4)

2. [Optimal simulation error for statistical zero knowledge in distribution farness verification](papers/simulation-exponents/main.pdf) · [Source](papers/simulation-exponents/main.tex)

   [1 Experiment and statements](F08.pdf#page=5) · [2 Converse by monotonicity of the simulator's score](F08.pdf#page=6) · [3 Attaining the bound to relative error tending to zero](F08.pdf#page=7) · [4 Joint exponents](F08.pdf#page=9)

3. [Feasibility, simulation and a dyadic converse for private farness verification](papers/feasibility/main.pdf) · [Source](papers/feasibility/main.tex)

   [1 Combined statement](F08.pdf#page=11) · [2 A tangent obstruction](F08.pdf#page=12) · [3 Why shared randomness cannot attain equality](F08.pdf#page=12)

4. [Polynomial communication for private verification of distribution farness with entangled soundness](papers/polynomial-table/main.pdf) · [Source](papers/polynomial-table/main.tex)

   [1 Statement and conventions](F08.pdf#page=14) · [2 Samples and a masked comparison](F08.pdf#page=14) · [3 An encoding of a secret threshold](F08.pdf#page=15) · [4 Messages and honest simulation](F08.pdf#page=16) · [5 Soundness with entangled provers](F08.pdf#page=17) · [6 Resources and scope](F08.pdf#page=19)

5. [A variational formula and certified linear programs for optimal finite-sample zero-knowledge error](papers/variational-formula/main.pdf) · [Source](papers/variational-formula/main.tex)

   [1 Scope and notation](F08.pdf#page=21) · [2 The game](F08.pdf#page=22) · [3 Lower bound from a hidden finite population](F08.pdf#page=23) · [4 Upper bound by a privately chosen table](F08.pdf#page=24) · [5 Certified finite linear programs](F08.pdf#page=26)

6. [Commuting-operator soundness and a separation for two-exchange farness verification](papers/commuting-soundness/main.pdf) · [Source](papers/commuting-soundness/main.tex)

   [1 The boundary of soundness for the polynomial protocol](F08.pdf#page=28)

## Supporting derivations

These additional local papers supply arguments used by the primary proofs or their corollaries. Their hypotheses and conclusions are listed separately in the [mathematical review](REVIEW.md). Only the claims under the entry statement and scope are attributed to this entry.

- [Exact optimal simulation error at finite sample budgets for positive near thresholds](papers/optimum-error/main.pdf) · [TeX](papers/optimum-error/main.tex)

   [1 Model and statement](F08.pdf#page=31) · [2 A far family with hidden markers](F08.pdf#page=32) · [3 A test of the full view](F08.pdf#page=32) · [4 Matching construction and range](F08.pdf#page=33)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`fixed-verifier`](repro/fixed-verifier/) · [Saved output](repro/receipts/fixed-verifier/)
- [`manuscript-tests`](repro/manuscript-tests/) · [Saved output](repro/receipts/manuscript-tests/)

## Scope

The two budgets belong to different parties. Joint growth can be sublinear even when a fixed verifier budget forces a linear simulator. With a forced equal split between sampling ports only the stated exponential comparison persists.
