# CRY-01-A06 · Evidence and page map

The [reading copy](A06.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](A06.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–3](A06.pdf#page=2) | [049 · Antipodal pairing on observed faces](papers/face-edits/main.pdf) | [TeX](papers/face-edits/main.tex) |

## Optimal perturbation by one opposite-sign swap of majority

[Statement and model](A06.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Antipodal pairing on observed faces](papers/face-edits/main.pdf) · [Source](papers/face-edits/main.tex)

   [1 A sharp two-input edit](A06.pdf#page=2) · [2 The erasure implication for affine thresholds](A06.pdf#page=2)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`edits`](repro/edits/) · [Saved output](repro/receipts/edits/)

## Scope

Gopi's boundary construction and the five-dimensional counterexample of Ivanisvili and Xie precede this comparison. It concerns exactly one exchange. It does not optimize arbitrary balanced truth tables. The finite program also compares small dimensions to a larger majority.
