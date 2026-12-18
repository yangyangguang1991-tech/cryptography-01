# CRY-01-R10 · Evidence and page map

The [reading copy](R10.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](R10.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–3](R10.pdf#page=2) | [015 · A coherent lift and all class-preserving line deletions](papers/class-projections/main.pdf) | [TeX](papers/class-projections/main.tex) |

## Coherent quantum lifts of four-letter sources and local dimension reduction

[Statement and model](R10.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [A coherent lift and all class-preserving line deletions](papers/class-projections/main.pdf) · [Source](papers/class-projections/main.tex)

   [1 The state](R10.pdf#page=2) · [2 Entanglement and partial transpose](R10.pdf#page=2) · [3 All permitted three-dimensional projections](R10.pdf#page=3)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`project`](repro/project/) · [Saved output](repro/receipts/project/)

## Scope

The projection removes one complex line lying entirely within either class on one side. Lines mixing the two classes are outside the result. The quantum statement gives no classical zero-key conclusion. Both matching vectors have squared norm three. The mixture uses their unnormalized outer products.
