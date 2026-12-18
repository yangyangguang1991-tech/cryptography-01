# CRY-01-Q09 · Evidence and page map

The [reading copy](Q09.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](Q09.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–9](Q09.pdf#page=2) | [016 · An exact monogamy bound for arbitrary Clifford directions at one receiver](papers/clifford-directions/main.pdf) | [TeX](papers/clifford-directions/main.tex) |
| [10–14](Q09.pdf#page=10) | [006 · An exact bound for every Clifford rank for sufficiently many questions](papers/arbitrary-rank/main.pdf) | [TeX](papers/arbitrary-rank/main.tex) |

## Arbitrary-rank Clifford directions on one side

[Statement and model](Q09.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [An exact monogamy bound for arbitrary Clifford directions at one receiver](papers/clifford-directions/main.pdf) · [Source](papers/clifford-directions/main.tex)

   [1 Notation and elementary cases](Q09.pdf#page=2) · [2 An adjustable congruence](Q09.pdf#page=3) · [3 Covariance and diagonal comparison](Q09.pdf#page=3) · [4 A finite scalar criterion](Q09.pdf#page=4) · [5 Exact certificate for (5) and (8)](Q09.pdf#page=6) · [6 Scope](Q09.pdf#page=7) · [7 Arbitrary weights on scalar labels](Q09.pdf#page=7) · [8 Algebra and limitations](Q09.pdf#page=7) · [9 A sufficient condition on arbitrary Bob tuples](Q09.pdf#page=8)

2. [An exact bound for every Clifford rank for sufficiently many questions](papers/arbitrary-rank/main.pdf) · [Source](papers/arbitrary-rank/main.tex)

   [1 Notation and elementary cases](Q09.pdf#page=10) · [2 An adjustable congruence](Q09.pdf#page=10) · [3 Covariance and diagonal comparison](Q09.pdf#page=11) · [4 Near a pure covariance](Q09.pdf#page=12) · [5 A common comparison for the remaining cases](Q09.pdf#page=12) · [6 What remains](Q09.pdf#page=14)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`manuscript-tests`](repro/manuscript-tests/) · [Saved output](repro/receipts/manuscript-tests/)

## Scope

The common decomposition is an assumption. General higher-dimensional reflections need not have that representation. Weighted variants require the additional hypotheses in the proof.
