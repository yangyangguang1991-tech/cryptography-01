# CRY-01-Q20 · Evidence and page map

The [reading copy](Q20.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](Q20.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–4](Q20.pdf#page=2) | [055 · Transport of a guessing game to finite groups and matrix cubes](papers/finite-models/main.pdf) | [TeX](papers/finite-models/main.tex) |
| [5–9](Q20.pdf#page=5) | [155 · An exact small-block reduction for equiangular spinor strategies in anticommuting monogamy games](papers/spinor/main.pdf) | [TeX](papers/spinor/main.tex) |

## Finite groups, alternating groups and matrix cubes

[Statement and model](Q20.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

Use the finite-models proof for all three transports. The finite permutation calculations illustrate the representation checks.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Transport of a guessing game to finite groups and matrix cubes](papers/finite-models/main.pdf) · [Source](papers/finite-models/main.tex)

   [1 Three equivalent suprema](Q20.pdf#page=2) · [2 From arbitrary menus to a common permutation menu](Q20.pdf#page=2) · [3 Exterior square](Q20.pdf#page=3) · [4 A cube with positive matrix weights](Q20.pdf#page=3)

2. [An exact small-block reduction for equiangular spinor strategies in anticommuting monogamy games](papers/spinor/main.pdf) · [Source](papers/spinor/main.tex)

   [1 Physical family and scope](Q20.pdf#page=5) · [2 Exact child-coordinate transform](Q20.pdf#page=6) · [3 Complete permutation reduction](Q20.pdf#page=6) · [4 The reduced physical matrix](Q20.pdf#page=7) · [5 An exactly solvable endpoint](Q20.pdf#page=8) · [6 Checks, finite searches, and open obligations](Q20.pdf#page=9)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`matrix-cube`](repro/matrix-cube/) · [Saved output](repro/receipts/matrix-cube/)
- [`pauli`](repro/pauli/) · [Saved output](repro/receipts/pauli/)
- [`exterior`](repro/exterior/) · [Saved output](repro/receipts/exterior/)

## Scope

The optimization remains a supremum over growing representations. No uniform finite dimension, convergence rate for all strategies or finite stopping algorithm is inferred. The bits range over the full cube and are independent under uniform counting. Optimized vertex weights can correlate them. For odd $`K`$ the induced signs have product one at every vertex. The exterior-square map intertwines the winning operator.
