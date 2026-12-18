# CRY-01-R06 · Evidence and page map

The [reading copy](R06.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](R06.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–4](R06.pdf#page=3) | [148 · Exact score tests for a common six-word set](papers/six-word-forms/main.pdf) | [TeX](papers/six-word-forms/main.tex) |
| [5–8](R06.pdf#page=5) | [178 · Word supports, exact column bounds and finite reductions](papers/word-filters/main.pdf) | [TeX](papers/word-filters/main.tex) |
| [9–10](R06.pdf#page=9) | [118 · From positive rate to finite rectangles](papers/positive-rectangles/main.pdf) | [TeX](papers/positive-rectangles/main.tex) |

## Further exclusions using codewords, weights and small supports

[Statement and model](R06.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

Use the word-filter reduction and then the six-word forms. See the separate C++ reproduction instructions. The books, five and affine checks give shorter or restricted comparisons.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Exact score tests for a common six-word set](papers/six-word-forms/main.pdf) · [Source](papers/six-word-forms/main.tex)

   [1 Reduction to two positive semidefinite tests](R06.pdf#page=3) · [2 Finite proof by exhaustion](R06.pdf#page=3)

2. [Word supports, exact column bounds and finite reductions](papers/word-filters/main.pdf) · [Source](papers/word-filters/main.tex)

   [1 Normalization and deletion](R06.pdf#page=5) · [2 Thresholds for bounded support](R06.pdf#page=6) · [3 Packing and the singleton case](R06.pdf#page=6) · [4 Finite certificates and conclusions](R06.pdf#page=7)

3. [From positive rate to finite rectangles](papers/positive-rectangles/main.pdf) · [Source](papers/positive-rectangles/main.tex)

   [1 The binary test](R06.pdf#page=9) · [2 The critical source](R06.pdf#page=10)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations. Add `--deep` to include the extended reconstructions.

- [`packing`](repro/packing/) · [Saved output](repro/receipts/packing/)
- [`six`](repro/six/)
- [`tangent`](repro/tangent/) · [Saved output](repro/receipts/tangent/)
- [`books`](repro/books/) · [Saved output](repro/receipts/books/)
- [`five`](repro/five/) · [Saved output](repro/receipts/five/)
- [`affine`](repro/affine/) · [Saved output](repro/receipts/affine/)

## Scope

The enumeration excludes positive quadratic directions at the tested rectangles with equal weights on a common set of six words. Nonpositive curvature there leaves finite-amplitude overlapping witnesses undecided. Unequal weights, different supports and unbounded codebooks remain outside that enumeration. No unrestricted zero-rate inference follows.
