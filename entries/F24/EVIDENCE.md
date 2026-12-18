# CRY-01-F24 · Evidence and page map

The [reading copy](F24.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](F24.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–7](F24.pdf#page=2) | [003 · Compressing a hidden subset test without changing its value](papers/affine-games/main.pdf) | [TeX](papers/affine-games/main.tex) |
| [8–13](F24.pdf#page=8) | [156 · Two exchanges for private verification of distribution farness](papers/staged-test/main.pdf) | [TeX](papers/staged-test/main.tex) |

## An affine criterion for preserving table-game values under all priors

[Statement and model](F24.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Compressing a hidden subset test without changing its value](papers/affine-games/main.pdf) · [Source](papers/affine-games/main.tex)

   [1 Preservation of the verification probability](F24.pdf#page=2) · [2 All sparse sets](F24.pdf#page=3) · [3 Hamming balls with fixed radius](F24.pdf#page=4) · [4 A smaller realization at radius one](F24.pdf#page=5)

2. [Two exchanges for private verification of distribution farness](papers/staged-test/main.pdf) · [Source](papers/staged-test/main.tex)

   [1 Model and result](F24.pdf#page=8) · [2 A table game with an exact value](F24.pdf#page=9) · [3 Hidden labels and quantisation](F24.pdf#page=9) · [4 First answers: a masked comparison](F24.pdf#page=10) · [5 Second exchange: opening one intersection](F24.pdf#page=11) · [6 Completeness, soundness and privacy](F24.pdf#page=12) · [7 Costs and limits](F24.pdf#page=13)

## Verification

[S029](proofs/example.py) · For singleton sets, distinct normalized columns are necessary and sufficient. Check every ordered five-column assignment in dimension two over the four-element field and exhibit five distinct columns in dimension three. This finite example tests the stated boundary and has no force beyond it.

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`affine`](repro/affine/) · [Saved output](repro/receipts/affine/)
- [`manuscript-tests`](repro/manuscript-tests/) · [Saved output](repro/receipts/manuscript-tests/)

## Scope

The dimension lower bound concerns this column model only. Checking pairwise intersections misses the condition on arbitrary subfamilies. For fixed $`q`$ and $`L=1`$ the exact dimension is $`1+\lceil\log_q N\rceil`$. Over the four-element field five labels therefore need three coordinates. The restriction on coefficients at support size twice the list length assumes the full intersection criterion.
