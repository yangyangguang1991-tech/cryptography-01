# CRY-01-A09 · Evidence and page map

The [reading copy](A09.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](A09.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–6](A09.pdf#page=2) | [048 · Exact Worst-Case Security of One-Bit Inner-Product Extraction with an Independent Biased Public Seed at One Bit of Conditional Min-Entropy Deficit](papers/extraction/main.pdf) | [TeX](papers/extraction/main.tex) |

## Biased-seed extraction with quantum side information of arbitrary dimension

[Statement and model](A09.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

The example constructs signed permutation Clifford generators, verifies all pair relations and computes the transformed coefficients at two nonuniform seed laws.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Exact Worst-Case Security of One-Bit Inner-Product Extraction with an Independent Biased Public Seed at One Bit of Conditional Min-Entropy Deficit](papers/extraction/main.pdf) · [Source](papers/extraction/main.tex)

   [1 Model and conventions](A09.pdf#page=2) · [2 The exact fixed-seed-distribution formula](A09.pdf#page=3) · [3 Optimizing over a seed min-entropy constraint](A09.pdf#page=4) · [4 Scope, limitations, and prior methods](A09.pdf#page=5)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`example`](repro/example/) · [Saved output](repro/receipts/example/)

## Scope

Uniform seeds give $`1/(2\sqrt{2^n-1})`$. The three-bit instance is $`1/(2\sqrt7)`$. The entropy assumption varies with dimension. Fixed entropy two for an unassisted source defines a different optimization. The upper bound holds in every finite dimension. Its optimum allows the dimension to vary and need not be attained in a prescribed dimension.
