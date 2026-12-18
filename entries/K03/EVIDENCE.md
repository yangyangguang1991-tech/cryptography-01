# CRY-01-K03 · Evidence and page map

The [reading copy](K03.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](K03.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–10](K03.pdf#page=2) | [053 · Binary filtering of the Renner–Wolf source and conditional independence](papers/filtering/main.pdf) | [TeX](papers/filtering/main.tex) |

## Three interpretations of KTV Conjecture 7.11

[Statement and model](K03.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Binary filtering of the Renner–Wolf source and conditional independence](papers/filtering/main.pdf) · [Source](papers/filtering/main.tex)

   [1 Source and statement](K03.pdf#page=2) · [2 Proof of the filtering theorem](K03.pdf#page=2) · [3 The unfiltered claim and the zero rows](K03.pdf#page=4) · [4 Arbitrary block length with a rank condition](K03.pdf#page=5) · [5 A single shared diagonal](K03.pdf#page=6) · [6 Line transformations and composition](K03.pdf#page=8) · [7 Scope and reproducibility](K03.pdf#page=10)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`lines`](repro/lines/) · [Saved output](repro/receipts/lines/)

## Scope

The third reading of Conjecture 7.11 requires each factor to preserve the probability cube. With positive weights a nonidentity stochastic step spreads some off-target point to at least three positions. Later steps cannot restore its point mass. This obstruction is compatible with real composition.
