# CRY-01-Q32 · Evidence and page map

The [reading copy](Q32.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](Q32.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–7](Q32.pdf#page=3) | [038 · Direct Clifford splitting and an exact memory curve for coherent branch states](papers/direct-encoding/main.pdf) | [TeX](papers/direct-encoding/main.tex) |
| [8–13](Q32.pdf#page=8) | [026 · Two complementary sources give a joint guessing probability of 17/32 for Clifford encryption](papers/complementary-labels/main.pdf) | [TeX](papers/complementary-labels/main.tex) |
| [14–17](Q32.pdf#page=14) | [010 · Sparse matrices between Boolean layers and the spectral profile of Johnson graphs](papers/boolean-layers/main.pdf) | [TeX](papers/boolean-layers/main.tex) |

## Direct Clifford encoding and storage for coherent branches

[Statement and model](Q32.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Direct Clifford splitting and an exact memory curve for coherent branch states](papers/direct-encoding/main.pdf) · [Source](papers/direct-encoding/main.tex)

   [1 An encoding with one spin register](Q32.pdf#page=3) · [2 A family with two branch labels](Q32.pdf#page=4) · [3 Two local memory budgets](Q32.pdf#page=5) · [4 More general states and earlier certificates](Q32.pdf#page=6)

2. [Two complementary sources give a joint guessing probability of 17/32 for Clifford encryption](papers/complementary-labels/main.pdf) · [Source](papers/complementary-labels/main.tex)

   [1 Statement](Q32.pdf#page=8) · [2 A small guessing problem](Q32.pdf#page=9) · [3 Many peripheral systems](Q32.pdf#page=10) · [4 A stronger finite-size estimate](Q32.pdf#page=11) · [5 Legal channel and operator witness](Q32.pdf#page=12)

3. [Sparse matrices between Boolean layers and the spectral profile of Johnson graphs](papers/boolean-layers/main.pdf) · [Source](papers/boolean-layers/main.tex)

   [1 The profile](Q32.pdf#page=14) · [2 From the cube to a single step](Q32.pdf#page=15) · [3 Proof of Theorem 1](Q32.pdf#page=15) · [4 Quantitative form and boundaries](Q32.pdf#page=17)

## Verification

[S043](proofs/layers.py) · Repeat the 6,186 finite restrictions in Q31 using a self-contained local copy.

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`collective`](repro/collective/) · [Saved output](repro/receipts/collective/)
- [`basis`](repro/basis/) · [Saved output](repro/receipts/basis/)
- [`memory`](repro/memory/) · [Saved output](repro/receipts/memory/)

## Scope

At $`x=1/2`$ the limiting expression is exactly $`17/32`$. The finite-key strict gain may tend to zero. This is a storage curve for the fixed representation and decoder, counted on full-rank spin input.
