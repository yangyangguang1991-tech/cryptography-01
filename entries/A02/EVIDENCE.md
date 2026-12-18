# CRY-01-A02 · Evidence and page map

The [reading copy](A02.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](A02.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2](A02.pdf#page=2) | [175 · The two classical optima in dimension three](papers/walsh-three/main.pdf) | [TeX](papers/walsh-three/main.tex) |
| [3–7](A02.pdf#page=3) | [048 · Exact Worst-Case Security of One-Bit Inner-Product Extraction with an Independent Biased Public Seed at One Bit of Conditional Min-Entropy Deficit](papers/extraction/main.pdf) | [TeX](papers/extraction/main.tex) |
| [8–10](A02.pdf#page=8) | [146 · A Single Qubit Attains the Exact Three-Bit Inner-Product Extraction Bound](papers/single-qubit/main.pdf) | [TeX](papers/single-qubit/main.tex) |

## Classical and quantum gaps in three-bit privacy amplification

[Statement and model](A02.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

The three-bit Walsh paper proves the two classical bounds by classifying every affine type. The quantum optimization uses the local matrix papers.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [The two classical optima in dimension three](papers/walsh-three/main.pdf) · [Source](papers/walsh-three/main.tex)

   [1 Random seed and posterior bias](A02.pdf#page=2) · [2 Exact vertex calculation](A02.pdf#page=2) · [3 Attainment in each model](A02.pdf#page=2)

2. [Exact Worst-Case Security of One-Bit Inner-Product Extraction with an Independent Biased Public Seed at One Bit of Conditional Min-Entropy Deficit](papers/extraction/main.pdf) · [Source](papers/extraction/main.tex)

   [1 Model and conventions](A02.pdf#page=3) · [2 The exact fixed-seed-distribution formula](A02.pdf#page=4) · [3 Optimizing over a seed min-entropy constraint](A02.pdf#page=5) · [4 Scope, limitations, and prior methods](A02.pdf#page=6)

3. [A Single Qubit Attains the Exact Three-Bit Inner-Product Extraction Bound](papers/single-qubit/main.pdf) · [Source](papers/single-qubit/main.tex)

   [1 Statement and conventions](A02.pdf#page=8) · [2 A dimension-independent upper bound](A02.pdf#page=8) · [3 An explicit one-qubit construction](A02.pdf#page=9) · [4 Minimality of the dimension](A02.pdf#page=10) · [5 Verification and provenance](A02.pdf#page=10)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`walsh`](repro/walsh/) · [Saved output](repro/receipts/walsh/)
- [`qubit`](repro/qubit/) · [Saved output](repro/receipts/qubit/)

## Scope

The Walsh program checks the two classical statements. The independent quantum argument has separate hypotheses. The three numerical optima refer to this dimension and this entropy budget.
