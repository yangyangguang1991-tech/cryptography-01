# CRY-01-A08 · Evidence and page map

The [reading copy](A08.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](A08.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–4](A08.pdf#page=3) | [049 · Antipodal pairing on observed faces](papers/face-edits/main.pdf) | [TeX](papers/face-edits/main.tex) |

## A conditional spectral bound for affine threshold functions

[Statement and model](A08.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Antipodal pairing on observed faces](papers/face-edits/main.pdf) · [Source](papers/face-edits/main.tex)

   [1 A sharp two-input edit](A08.pdf#page=3) · [2 The erasure implication for affine thresholds](A08.pdf#page=3)

## Verification

[S036](proofs/lifts.py) · Check the lift coefficients for twenty threshold functions and sixty exact erasure comparisons.

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`chow`](repro/chow/) · [Saved output](repro/receipts/chow/)

## Scope

The singleton weight alone does not determine the full erasure curve. The finite spectral comparison is restricted to the specified classes and cannot be used as a nine-variable optimum over all balanced signs. The executable examples check 20 affine lifts and 60 erasure comparisons. The implication is proved analytically and assumes the revised conjecture.
