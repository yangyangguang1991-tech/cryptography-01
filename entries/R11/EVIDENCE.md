# CRY-01-R11 · Evidence and page map

The [reading copy](R11.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](R11.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–5](R11.pdf#page=2) | [066 · Pair thresholds and critical moment certificates](papers/flagged-states/main.pdf) | [TeX](papers/flagged-states/main.tex) |

## A pairwise criterion for multiletter sources with quantum side information

[Statement and model](R11.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Pair thresholds and critical moment certificates](papers/flagged-states/main.pdf) · [Source](papers/flagged-states/main.tex)

   [1 Model and estimator](R11.pdf#page=2) · [2 Exact pair criterion under a cut representation](R11.pdf#page=2) · [3 Arbitrary critical sources](R11.pdf#page=3) · [4 A five-letter obstruction](R11.pdf#page=4)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`flags`](repro/flags/) · [Saved output](repro/receipts/flags/)

## Scope

The stated structural hypotheses suffice for the converse. We assume positive diagonal masses for the tested letters and do not claim necessity of each condition. The external zero-rate criterion and its application here have distinct scopes. An arbitrary Gram matrix need not have a cut representation.
