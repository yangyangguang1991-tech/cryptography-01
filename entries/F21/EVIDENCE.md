# CRY-01-F21 · Evidence and page map

The [reading copy](F21.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](F21.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–10](F21.pdf#page=3) | [080 · Hiding a comparison tree in one round of distribution verification](papers/hidden-tree/main.pdf) | [TeX](papers/hidden-tree/main.tex) |

## Additional communication in one-round farness verification

[Statement and model](F21.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Hiding a comparison tree in one round of distribution verification](papers/hidden-tree/main.pdf) · [Source](papers/hidden-tree/main.tex)

   [1 Verification task and bound](F21.pdf#page=3) · [2 A hidden decision tree](F21.pdf#page=3) · [3 The signed test](F21.pdf#page=4) · [4 Farness and the cost of comparison](F21.pdf#page=5) · [5 Proof of Proposition 3](F21.pdf#page=6) · [6 Checks and comparison with related work](F21.pdf#page=10)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`tree`](repro/tree/) · [Saved output](repro/receipts/tree/)

## Scope

General distributions and an honest verifier. The overhead excludes the sample names. Its degree depends on $`m`$. The two-stage construction achieves a smaller overhead under a different round constraint. Individual simulation is for a specified role. A common simulator is given the role explicitly.
