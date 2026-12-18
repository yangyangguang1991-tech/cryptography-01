# CRY-01-R07 · Evidence and page map

The [reading copy](R07.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](R07.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–6](R07.pdf#page=3) | [178 · Word supports, exact column bounds and finite reductions](papers/word-filters/main.pdf) | [TeX](papers/word-filters/main.tex) |
| [7–8](R07.pdf#page=7) | [118 · From positive rate to finite rectangles](papers/positive-rectangles/main.pdf) | [TeX](papers/positive-rectangles/main.tex) |

## Computability of the critical noise for a fixed number of words

[Statement and model](R07.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

Use the threshold section of word filters together with positive rectangles. The fixed-size checks concern specified classes and do not establish the general threshold argument by enumeration.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Word supports, exact column bounds and finite reductions](papers/word-filters/main.pdf) · [Source](papers/word-filters/main.tex)

   [1 Normalization and deletion](R07.pdf#page=3) · [2 Thresholds for bounded support](R07.pdf#page=4) · [3 Packing and the singleton case](R07.pdf#page=4) · [4 Finite certificates and conclusions](R07.pdf#page=5)

2. [From positive rate to finite rectangles](papers/positive-rectangles/main.pdf) · [Source](papers/positive-rectangles/main.tex)

   [1 The binary test](R07.pdf#page=7) · [2 The critical source](R07.pdf#page=8)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations. Add `--deep` to include the extended reconstructions.

- [`compress`](repro/compress/) · [Saved output](repro/receipts/compress/)
- [`books`](repro/books/) · [Saved output](repro/receipts/books/)
- [`five`](repro/five/) · [Saved output](repro/receipts/five/)
- [`affine`](repro/affine/) · [Saved output](repro/receipts/affine/)

## Scope

The finite reduction is needed before elimination. The unrestricted endpoint is $`\sup_m\xi_m`$, since any finite witness uses finitely many words. Computability or algebraicity of the supremum does not follow.
