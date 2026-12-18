# CRY-01-Q29 · Evidence and page map

The [reading copy](Q29.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](Q29.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–7](Q29.pdf#page=3) | [108 · An exact parity representation of the Pauli guessing game and a constant gap for bounded-degree Majorana products](papers/parity-representation/main.pdf) | [TeX](papers/parity-representation/main.tex) |
| [8–13](Q29.pdf#page=8) | [026 · Two complementary sources give a joint guessing probability of 17/32 for Clifford encryption](papers/complementary-labels/main.pdf) | [TeX](papers/complementary-labels/main.tex) |

## Two parity representations and bounded-degree Majorana products

[Statement and model](Q29.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [An exact parity representation of the Pauli guessing game and a constant gap for bounded-degree Majorana products](papers/parity-representation/main.pdf) · [Source](papers/parity-representation/main.tex)

   [1 Exact transfer](Q29.pdf#page=3) · [2 Sparse incidence representations](Q29.pdf#page=5) · [3 Consequences and limits](Q29.pdf#page=6) · [4 A limit on sparse representations](Q29.pdf#page=7)

2. [Two complementary sources give a joint guessing probability of 17/32 for Clifford encryption](papers/complementary-labels/main.pdf) · [Source](papers/complementary-labels/main.tex)

   [1 Statement](Q29.pdf#page=8) · [2 A small guessing problem](Q29.pdf#page=9) · [3 Many peripheral systems](Q29.pdf#page=10) · [4 A stronger finite-size estimate](Q29.pdf#page=11) · [5 Legal channel and operator witness](Q29.pdf#page=12)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`incidence`](repro/incidence/) · [Saved output](repro/receipts/incidence/)
- [`basis`](repro/basis/) · [Saved output](repro/receipts/basis/)

## Scope

Algebraic representation does not alone control the row weights. The advantage claim requires that additional bound and does not classify every Pauli ensemble.
