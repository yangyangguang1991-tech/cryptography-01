# CRY-01-K01 · Evidence and page map

The [reading copy](K01.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](K01.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–6](K01.pdf#page=3) | [100 · The sharp universal one-letter threshold against the full opposite letter](papers/one-letter/main.pdf) | [TeX](papers/one-letter/main.tex) |
| [7–15](K01.pdf#page=7) | [053 · Binary filtering of the Renner–Wolf source and conditional independence](papers/filtering/main.pdf) | [TeX](papers/filtering/main.tex) |

## KTV Conjecture 7.5 for the four-letter source

[Statement and model](K01.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [The sharp universal one-letter threshold against the full opposite letter](papers/one-letter/main.pdf) · [Source](papers/one-letter/main.tex)

   Lower bounds for the family · Constructions attaining the bounds · Why the universal threshold is exact

2. [Binary filtering of the Renner–Wolf source and conditional independence](papers/filtering/main.pdf) · [Source](papers/filtering/main.tex)

   [1 Source and statement](K01.pdf#page=7) · [2 Proof of the filtering theorem](K01.pdf#page=7) · [3 The unfiltered claim and the zero rows](K01.pdf#page=9) · [4 Arbitrary block length with a rank condition](K01.pdf#page=10) · [5 A single shared diagonal](K01.pdf#page=11) · [6 Line transformations and composition](K01.pdf#page=13) · [7 Scope and reproducibility](K01.pdf#page=15)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`transfer`](repro/transfer/) · [Saved output](repro/receipts/transfer/)
- [`manuscript-tests`](repro/manuscript-tests/) · [Saved output](repro/receipts/manuscript-tests/)

## Scope

Candidate answer to Khesin, Tung and Vedula, Conjecture 7.5. The grid contains 625 binary rules at each of four rational parameter pairs. The analytic construction covers the exact boundary and all real parameters in the stated range.
