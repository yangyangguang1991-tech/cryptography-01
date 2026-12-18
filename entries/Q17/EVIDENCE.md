# CRY-01-Q17 · Evidence and page map

The [reading copy](Q17.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](Q17.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–4](Q17.pdf#page=3) | [031 · Two disagreement bounds and a partial-transpose test](papers/correlation-tests/main.pdf) | [TeX](papers/correlation-tests/main.tex) |
| [5–7](Q17.pdf#page=5) | [043 · An entanglement lower bound from correlations with anticommuting measurements](papers/entanglement/main.pdf) | [TeX](papers/entanglement/main.tex) |
| [8–11](Q17.pdf#page=8) | [153 · Spectral Stability of Sharp Clifford Overlap and a Three-Dimensional Memory Obstruction](papers/spectral-stability/main.pdf) | [TeX](papers/spectral-stability/main.tex) |

## Partial transpose and entanglement needed for violations

[Statement and model](Q17.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Two disagreement bounds and a partial-transpose test](papers/correlation-tests/main.pdf) · [Source](papers/correlation-tests/main.tex)

   [1 The game](Q17.pdf#page=3) · [2 Referee support and local dimensions](Q17.pdf#page=3) · [3 A positive partial transpose on either marginal](Q17.pdf#page=4)

2. [An entanglement lower bound from correlations with anticommuting measurements](papers/entanglement/main.pdf) · [Source](papers/entanglement/main.tex)

   [1 Statement and relation to known quantities](Q17.pdf#page=5) · [2 A moment estimate allowing correlations within each side](Q17.pdf#page=5) · [3 Proof of Theorem 1](Q17.pdf#page=6) · [4 Consequence for the Clifford monogamy game](Q17.pdf#page=7)

3. [Spectral Stability of Sharp Clifford Overlap and a Three-Dimensional Memory Obstruction](papers/spectral-stability/main.pdf) · [Source](papers/spectral-stability/main.tex)

   [1 Statement and scope](Q17.pdf#page=8) · [2 Two overlap identities](Q17.pdf#page=8) · [3 A sharp largest-eigenvalue bound](Q17.pdf#page=9) · [4 Quantitative rank-two stability](Q17.pdf#page=9) · [5 An exact obstruction from a three-dimensional memory](Q17.pdf#page=10) · [6 Validation and remaining questions](Q17.pdf#page=11)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`rains`](repro/rains/) · [Saved output](repro/receipts/rains/)
- [`partial`](repro/partial/) · [Saved output](repro/receipts/partial/)
- [`stability`](repro/stability/) · [Saved output](repro/receipts/stability/)

## Scope

The converse implication from two negative partial transposes to a winning strategy is unavailable. Entanglement of formation, relative entropy and regularized Rains quantities are separate measures with separate hypotheses. The fourth-power inequality holds without a prior. Uniformity enters when deducing a bound in terms of the uniform joint score. No corresponding fourth-power bound for the regularized Rains quantity is asserted.
