# CRY-01-Q31 · Evidence and page map

The [reading copy](Q31.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](Q31.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–5](Q31.pdf#page=2) | [010 · Sparse matrices between Boolean layers and the spectral profile of Johnson graphs](papers/boolean-layers/main.pdf) | [TeX](papers/boolean-layers/main.tex) |

## Sparse matrices between Boolean layers and Johnson graphs

[Statement and model](Q31.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Sparse matrices between Boolean layers and the spectral profile of Johnson graphs](papers/boolean-layers/main.pdf) · [Source](papers/boolean-layers/main.tex)

   [1 The profile](Q31.pdf#page=2) · [2 From the cube to a single step](Q31.pdf#page=3) · [3 Proof of Theorem 1](Q31.pdf#page=3) · [4 Quantitative form and boundaries](Q31.pdf#page=5)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`boolean`](repro/boolean/) · [Saved output](repro/receipts/boolean/)

## Scope

Whole-cube spectral estimates are prior inputs. If either entropy rate is zero, only the normalized leading term vanishes. The argument does not address growing distances or lower-order terms. On the lower branch the inverse binary entropy is convex. The spectral composite is concave. The distance is fixed in the limit.
