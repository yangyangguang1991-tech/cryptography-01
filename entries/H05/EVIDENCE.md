# CRY-01-H05 · Evidence and page map

The [reading copy](H05.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](H05.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–3](H05.pdf#page=2) | [139 · Exact simulation with four stopping rules](papers/sequential-experiments/main.pdf) | [TeX](papers/sequential-experiments/main.tex) |

## Exact simulation of full views from finite statistical experiments

[Statement and model](H05.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

Use the four rows of the theorem separately. For each row check the stopped-path necessity argument and the constructive allocation proving sufficiency.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Exact simulation with four stopping rules](papers/sequential-experiments/main.pdf) · [Source](papers/sequential-experiments/main.tex)

   [1 Setting and statement](H05.pdf#page=2) · [2 Inverting a finite classification experiment](H05.pdf#page=2) · [3 Unbounded ratios and repeated trials](H05.pdf#page=3)

## Verification

[S034](proofs/example.py) · For two point masses, enumerate the ordered support inclusions. Check one-sample copying and the failure of mutual absolute continuity on the off-diagonal pairs. This finite example tests the stated boundary and has no force beyond it.

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`experiments`](repro/experiments/) · [Saved output](repro/receipts/experiments/)

## Scope

The four resource classes are ordered. The constructive proof assumes free independent randomness and arbitrary output kernels. Identical supports alone do not guarantee a deterministic cap.
