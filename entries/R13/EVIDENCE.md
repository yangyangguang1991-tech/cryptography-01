# CRY-01-R13 · Evidence and page map

The [reading copy](R13.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](R13.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–6](R13.pdf#page=3) | [066 · Pair thresholds and critical moment certificates](papers/flagged-states/main.pdf) | [TeX](papers/flagged-states/main.tex) |

## Critical zero-rate certificates and a five-symbol obstruction

[Statement and model](R13.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Pair thresholds and critical moment certificates](papers/flagged-states/main.pdf) · [Source](papers/flagged-states/main.tex)

   [1 Model and estimator](R13.pdf#page=3) · [2 Exact pair criterion under a cut representation](R13.pdf#page=3) · [3 Arbitrary critical sources](R13.pdf#page=4) · [4 A five-letter obstruction](R13.pdf#page=5)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`flags`](repro/flags/) · [Saved output](repro/receipts/flags/)
- [`critical`](repro/critical/) · [Saved output](repro/receipts/critical/)

## Scope

The five-letter source and every positive finite tensor power of it fail this certificate test. Each four-letter restriction has a certificate, which also tensors on that restriction. It does not establish positive distillable key for the five-letter example. The error flags must be mutually orthogonal and perpendicular to every matching state. Pairwise orthogonality alone leaves the model underspecified.
