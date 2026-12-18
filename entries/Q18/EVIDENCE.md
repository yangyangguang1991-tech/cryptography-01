# CRY-01-Q18 · Evidence and page map

The [reading copy](Q18.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](Q18.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–4](Q18.pdf#page=2) | [177 · Weighted moment optima and the exact scope of a square comparison](papers/weighted-squares/main.pdf) | [TeX](papers/weighted-squares/main.tex) |
| [5–9](Q18.pdf#page=5) | [111 · A Sharp Anticommuting Tradeoff with a Classical Receiver and Exact Obstructions to a Stronger MoE Penalty](papers/penalty/main.pdf) | [TeX](papers/penalty/main.tex) |

## Exact scope of the quadratic comparison

[Statement and model](Q18.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

The row-operator inequality proves the weighted characterization. The final conjugate example evaluates the failed step on an explicit physical vector.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Weighted moment optima and the exact scope of a square comparison](papers/weighted-squares/main.pdf) · [Source](papers/weighted-squares/main.tex)

   [1 The first moment matrix](Q18.pdf#page=2) · [2 Sharp operator criterion](Q18.pdf#page=3) · [3 The adverse prior at fixed collision probability](Q18.pdf#page=3) · [4 A conjugate pair giving a physical obstruction](Q18.pdf#page=4)

2. [A Sharp Anticommuting Tradeoff with a Classical Receiver and Exact Obstructions to a Stronger MoE Penalty](papers/penalty/main.pdf) · [Source](papers/penalty/main.tex)

   [1 The proposed strengthening and its status](Q18.pdf#page=5) · [2 Exact tradeoff with one classical receiver](Q18.pdf#page=5) · [3 Specification of the exact K=5 witness](Q18.pdf#page=7) · [4 Exact positivity and expectation calculations](Q18.pdf#page=8) · [5 Projective measurements in the same dimensions](Q18.pdf#page=8) · [6 Reproduction and limitations](Q18.pdf#page=9)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`square`](repro/square/) · [Saved output](repro/receipts/square/)
- [`penalty`](repro/penalty/) · [Saved output](repro/receipts/penalty/)

## Scope

Invalidating this intermediate comparison alone does not disprove the original monogamy inequality. A physical counterexample to the game must compare its actual joint winning probability with the benchmark.
