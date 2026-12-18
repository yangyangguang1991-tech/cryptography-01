# CRY-01-R05 · Evidence and page map

The [reading copy](R05.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](R05.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–6](R05.pdf#page=3) | [178 · Word supports, exact column bounds and finite reductions](papers/word-filters/main.pdf) | [TeX](papers/word-filters/main.tex) |
| [7–8](R05.pdf#page=7) | [118 · From positive rate to finite rectangles](papers/positive-rectangles/main.pdf) | [TeX](papers/positive-rectangles/main.tex) |

## Minimum size of a positive-rate witness at high noise

[Statement and model](R05.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

Use positive rectangles for the underlying reduction and word filters for packing, deletion and the small cases. The books and five suites cover the two-copy case and the three-position five-row obstruction. The affine test is separate.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Word supports, exact column bounds and finite reductions](papers/word-filters/main.pdf) · [Source](papers/word-filters/main.tex)

   [1 Normalization and deletion](R05.pdf#page=3) · [2 Thresholds for bounded support](R05.pdf#page=4) · [3 Packing and the singleton case](R05.pdf#page=4) · [4 Finite certificates and conclusions](R05.pdf#page=5)

2. [From positive rate to finite rectangles](papers/positive-rectangles/main.pdf) · [Source](papers/positive-rectangles/main.tex)

   [1 The binary test](R05.pdf#page=7) · [2 The critical source](R05.pdf#page=8)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations. Add `--deep` to include the extended reconstructions.

- [`two-copy`](repro/two-copy/) · [Saved output](repro/receipts/two-copy/)
- [`compress`](repro/compress/) · [Saved output](repro/receipts/compress/)
- [`books`](repro/books/) · [Saved output](repro/receipts/books/)
- [`five`](repro/five/) · [Saved output](repro/receipts/five/)
- [`affine`](repro/affine/) · [Saved output](repro/receipts/affine/)

## Scope

Both deterministic sides of a prospective witness must use at least six words and at least three copies under these exclusions. Neither a three-copy witness nor the same five-word exclusion for every weighted presentation follows. The case enumeration is included with its orbit data and verification code.
