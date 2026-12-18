# CRY-01-K08 · Evidence and page map

The [reading copy](K08.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](K08.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–4](K08.pdf#page=2) | [122 · Separating one copy and eliminating local coins on blocks](papers/private-coins/main.pdf) | [TeX](papers/private-coins/main.tex) |

## Eliminating private randomness across all blocklengths

[Statement and model](K08.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

The example exhausts all deterministic choices of the auxiliary table through three binary coordinates. It checks unbiasedness and the collision-probability variance formula.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Separating one copy and eliminating local coins on blocks](papers/private-coins/main.pdf) · [Source](papers/private-coins/main.tex)

   [1 The four-letter source](K08.pdf#page=2) · [2 Arbitrary finite memoryless sources](K08.pdf#page=3)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`example`](repro/example/) · [Saved output](repro/receipts/example/)

## Scope

The blocklength changes. The equivalence is consistent with strict separation at a given length.
