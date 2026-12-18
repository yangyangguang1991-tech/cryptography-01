# CRY-01-R08 · Evidence and page map

The [reading copy](R08.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](R08.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–5](R08.pdf#page=2) | [084 · Latin-square sources, information and communication](papers/latin-sources/main.pdf) | [TeX](papers/latin-sources/main.tex) |

## Information revealed by a public interactive transcript

[Statement and model](R08.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Latin-square sources, information and communication](papers/latin-sources/main.pdf) · [Source](papers/latin-sources/main.tex)

   [1 Normalization](R08.pdf#page=2) · [2 One-way key and simulation of the marginal channel](R08.pdf#page=2) · [3 Arbitrary class-preserving partitions](R08.pdf#page=3) · [4 Normal subgroups and operational equivalence](R08.pdf#page=4) · [5 A transcript bound after merging the light indices](R08.pdf#page=5)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`discussion`](repro/discussion/) · [Saved output](repro/receipts/discussion/)
- [`coarse`](repro/coarse/) · [Saved output](repro/receipts/coarse/)

## Scope

The complete letters may be reused at extraction. The restriction applies to public discussion. The interval $`1/8\le a<\sqrt2/8`$ admits an unrestricted positive-rate witness.
