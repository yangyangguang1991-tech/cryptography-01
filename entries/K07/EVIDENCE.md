# CRY-01-K07 · Evidence and page map

The [reading copy](K07.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](K07.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–5](K07.pdf#page=3) | [122 · Separating one copy and eliminating local coins on blocks](papers/private-coins/main.pdf) | [TeX](papers/private-coins/main.tex) |

## Separating deterministic and randomized binarizations

[Statement and model](K07.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Separating one copy and eliminating local coins on blocks](papers/private-coins/main.pdf) · [Source](papers/private-coins/main.tex)

   [1 The four-letter source](K07.pdf#page=3) · [2 Arbitrary finite memoryless sources](K07.pdf#page=4)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`separation`](repro/separation/) · [Saved output](repro/receipts/separation/)

## Scope

The length 125 is sufficient. No minimum length or positive key rate is claimed. The local program verifies the integer inequalities, including the perturbation margin. For each fixed channel the perturbation bound averages over its outputs. A rare individual slice can have much larger error.
