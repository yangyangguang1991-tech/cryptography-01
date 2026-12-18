# CRY-01-A01 · Evidence and page map

The [reading copy](A01.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](A01.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–7](A01.pdf#page=3) | [048 · Exact Worst-Case Security of One-Bit Inner-Product Extraction with an Independent Biased Public Seed at One Bit of Conditional Min-Entropy Deficit](papers/extraction/main.pdf) | [TeX](papers/extraction/main.tex) |

## Worst-case inner-product extraction with biased seeds in four regimes

[Statement and model](A01.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The entry note proves the four classical branches, including their crossings and attainment. The separate paper below covers the quantum entropy-deficit model. Its entropy hypothesis differs from the four-point cap. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Exact Worst-Case Security of One-Bit Inner-Product Extraction with an Independent Biased Public Seed at One Bit of Conditional Min-Entropy Deficit](papers/extraction/main.pdf) · [Source](papers/extraction/main.tex)

   [1 Model and conventions](A01.pdf#page=3) · [2 The exact fixed-seed-distribution formula](A01.pdf#page=4) · [3 Optimizing over a seed min-entropy constraint](A01.pdf#page=5) · [4 Scope, limitations, and prior methods](A01.pdf#page=6)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`walsh`](repro/walsh/) · [Saved output](repro/receipts/walsh/)

## Scope

Independence is imposed throughout the optimization. A pointwise bound on the largest posterior atom implies the same bound on average guessing probability. The reverse need not hold. A distance bound proved under the pointwise hypothesis need not extend to the average constraint alone. The finite check enumerates all quadruples for three and four bits.
