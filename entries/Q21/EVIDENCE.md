# CRY-01-Q21 · Evidence and page map

The [reading copy](Q21.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](Q21.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–8](Q21.pdf#page=2) | [099 · An exact odd-polynomial dual for anticommuting monogamy-of-entanglement games](papers/odd-dual/main.pdf) | [TeX](papers/odd-dual/main.tex) |

## Odd-polynomial duality with one receiver fixed

[Statement and model](Q21.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

The finite example compares a compressed cubic word with the product of its compressed factors and checks the scalar Cayley identity. The variational proof treats the optimization over all opposite responses.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [An exact odd-polynomial dual for anticommuting monogamy-of-entanglement games](papers/odd-dual/main.pdf) · [Source](papers/odd-dual/main.tex)

   [1 Definition](Q21.pdf#page=2) · [2 Proof](Q21.pdf#page=3) · [3 Scope](Q21.pdf#page=4) · [4 Explicit test and error estimate](Q21.pdf#page=4) · [5 A sharp obstruction to a large class of odd parameters](Q21.pdf#page=4) · [6 A dimension-free inversion estimate for the first odd term](Q21.pdf#page=5) · [7 Rigidity of the zero-compression example](Q21.pdf#page=6) · [8 Reproducibility](Q21.pdf#page=7) · [9 Generic tuples recover the full dual](Q21.pdf#page=7)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`example`](repro/example/) · [Saved output](repro/receipts/example/)

## Scope

The order of fixing, optimizing and compressing is part of the statement. The recovery on a nondegenerate locus does not imply continuity at every degenerate representation.
