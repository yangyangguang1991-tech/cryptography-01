# CRY-01-K09 · Evidence and page map

The [reading copy](K09.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](K09.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–8](K09.pdf#page=2) | [008 · An exact conic test for vanishing intrinsic information with a binary terminal](papers/binary-cones/main.pdf) | [TeX](papers/binary-cones/main.tex) |

## Vanishing intrinsic information when one side is binary

[Statement and model](K09.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [An exact conic test for vanishing intrinsic information with a binary terminal](papers/binary-cones/main.pdf) · [Source](papers/binary-cones/main.tex)

   [1 Setting](K09.pdf#page=2) · [2 A closed cone and sparse generators](K09.pdf#page=3) · [3 Explicit semidefinite blocks](K09.pdf#page=4) · [4 Sharpness and irrational outputs](K09.pdf#page=6) · [5 A checkable certificate of strict positivity](K09.pdf#page=7) · [6 Reproducible verification](K09.pdf#page=8)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`cones`](repro/cones/) · [Saved output](repro/receipts/cones/)

## Scope

The test decides vanishing. It does not evaluate an arbitrary positive infimum. A rational input may require irrational transition probabilities.
