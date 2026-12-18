# CRY-01-F25 · Evidence and page map

The [reading copy](F25.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](F25.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–7](F25.pdf#page=2) | [003 · Compressing a hidden subset test without changing its value](papers/affine-games/main.pdf) | [TeX](papers/affine-games/main.tex) |
| [8–13](F25.pdf#page=8) | [156 · Two exchanges for private verification of distribution farness](papers/staged-test/main.pdf) | [TeX](papers/staged-test/main.tex) |

## Linear question length for Hamming balls of fixed radius

[Statement and model](F25.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Compressing a hidden subset test without changing its value](papers/affine-games/main.pdf) · [Source](papers/affine-games/main.tex)

   [1 Preservation of the verification probability](F25.pdf#page=2) · [2 All sparse sets](F25.pdf#page=3) · [3 Hamming balls with fixed radius](F25.pdf#page=4) · [4 A smaller realization at radius one](F25.pdf#page=5)

2. [Two exchanges for private verification of distribution farness](papers/staged-test/main.pdf) · [Source](papers/staged-test/main.tex)

   [1 Model and result](F25.pdf#page=8) · [2 A table game with an exact value](F25.pdf#page=9) · [3 Hidden labels and quantisation](F25.pdf#page=9) · [4 First answers: a masked comparison](F25.pdf#page=10) · [5 Second exchange: opening one intersection](F25.pdf#page=11) · [6 Completeness, soundness and privacy](F25.pdf#page=12) · [7 Costs and limits](F25.pdf#page=13)

## Verification

[S037](proofs/planes.py) · Compare all 255 nonempty three-bit subfamilies with the affine spans over the binary field.

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`affine`](repro/affine/) · [Saved output](repro/receipts/affine/)
- [`manuscript-tests`](repro/manuscript-tests/) · [Saved output](repro/receipts/manuscript-tests/)

## Scope

The matrix may be chosen separately for each length. This is a nonuniform statement with constants depending on the radius. For $`m\ge4`$ at radius one the exact minimum is left undetermined. The minimum four counts coordinates over the extension field. The question bit length is the dimension times the extension degree.
