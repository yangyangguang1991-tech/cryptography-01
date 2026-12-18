# CRY-01-Q33 · Evidence and page map

The [reading copy](Q33.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](Q33.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–5](Q33.pdf#page=2) | [127 · An explicit counterexample to the anticommuting monogamy bound](papers/rational-reflections/main.pdf) | [TeX](papers/rational-reflections/main.tex) |
| [6–11](Q33.pdf#page=6) | [026 · Two complementary sources give a joint guessing probability of 17/32 for Clifford encryption](papers/complementary-labels/main.pdf) | [TeX](papers/complementary-labels/main.tex) |
| [12–16](Q33.pdf#page=12) | [038 · Direct Clifford splitting and an exact memory curve for coherent branch states](papers/direct-encoding/main.pdf) | [TeX](papers/direct-encoding/main.tex) |
| [17–20](Q33.pdf#page=17) | [010 · Sparse matrices between Boolean layers and the spectral profile of Johnson graphs](papers/boolean-layers/main.pdf) | [TeX](papers/boolean-layers/main.tex) |

## Rational reflections on the original ciphertext

[Statement and model](Q33.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [An explicit counterexample to the anticommuting monogamy bound](papers/rational-reflections/main.pdf) · [Source](papers/rational-reflections/main.tex)

   [1 Statement and encoding](Q33.pdf#page=2) · [2 The label test](Q33.pdf#page=2) · [3 Two rational reflections](Q33.pdf#page=3) · [4 A short finite correction](Q33.pdf#page=4)

2. [Two complementary sources give a joint guessing probability of 17/32 for Clifford encryption](papers/complementary-labels/main.pdf) · [Source](papers/complementary-labels/main.tex)

   [1 Statement](Q33.pdf#page=6) · [2 A small guessing problem](Q33.pdf#page=7) · [3 Many peripheral systems](Q33.pdf#page=8) · [4 A stronger finite-size estimate](Q33.pdf#page=9) · [5 Legal channel and operator witness](Q33.pdf#page=10)

3. [Direct Clifford splitting and an exact memory curve for coherent branch states](papers/direct-encoding/main.pdf) · [Source](papers/direct-encoding/main.tex)

   [1 An encoding with one spin register](Q33.pdf#page=12) · [2 A family with two branch labels](Q33.pdf#page=13) · [3 Two local memory budgets](Q33.pdf#page=14) · [4 More general states and earlier certificates](Q33.pdf#page=15)

4. [Sparse matrices between Boolean layers and the spectral profile of Johnson graphs](papers/boolean-layers/main.pdf) · [Source](papers/boolean-layers/main.tex)

   [1 The profile](Q33.pdf#page=17) · [2 From the cube to a single step](Q33.pdf#page=18) · [3 Proof of Theorem 1](Q33.pdf#page=18) · [4 Quantitative form and boundaries](Q33.pdf#page=20)

## Verification

[S044](proofs/layers.py) · Repeat the 6,186 finite restrictions in Q31 using a self-contained local copy.

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`benchmark`](repro/benchmark/) · [Saved output](repro/receipts/benchmark/)
- [`reflection`](repro/reflection/) · [Saved output](repro/receipts/reflection/)
- [`memory`](repro/memory/) · [Saved output](repro/receipts/memory/)
- [`basis`](repro/basis/) · [Saved output](repro/receipts/basis/)

## Scope

This is a shorter realization of the same candidate counterexample family. The block order 48 excludes the ciphertext and other registers. The refined inequality here does not account for the distinct 179-key witness.
