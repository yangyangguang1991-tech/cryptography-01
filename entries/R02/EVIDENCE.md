# CRY-01-R02 · Evidence and page map

The [reading copy](R02.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](R02.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–6](R02.pdf#page=3) | [084 · Latin-square sources, information and communication](papers/latin-sources/main.pdf) | [TeX](papers/latin-sources/main.tex) |

## Closed form for intrinsic information of Latin-square sources

[Statement and model](R02.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Latin-square sources, information and communication](papers/latin-sources/main.pdf) · [Source](papers/latin-sources/main.tex)

   [1 Normalization](R02.pdf#page=3) · [2 One-way key and simulation of the marginal channel](R02.pdf#page=3) · [3 Arbitrary class-preserving partitions](R02.pdf#page=4) · [4 Normal subgroups and operational equivalence](R02.pdf#page=5) · [5 A transcript bound after merging the light indices](R02.pdf#page=6)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`latin`](repro/latin/) · [Saved output](repro/receipts/latin/)

## Scope

For four letters at $`x\ge1`$ the answer is $`1/[2(1+x)]`$. This is a key-rate upper bound. Its strict positivity cannot decide distillability.
