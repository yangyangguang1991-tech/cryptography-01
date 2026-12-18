# CRY-01-F20 · Evidence and page map

The [reading copy](F20.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](F20.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–5](F20.pdf#page=2) | [025 · Optimal testing risk for two coordinate priors](papers/comparison-risk/main.pdf) | [TeX](papers/comparison-risk/main.tex) |

## Optimal risk for a fixed comparison prior

[Statement and model](F20.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

Start with the exact likelihood after port standardization. The two scripts test the endpoint recurrence and dense examples. The limit proofs require the scaling assumptions stated separately in the paper.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Optimal testing risk for two coordinate priors](papers/comparison-risk/main.pdf) · [Source](papers/comparison-risk/main.tex)

   [1 Experiment and exact likelihood](F20.pdf#page=2) · [2 Disjoint endpoint and the sparse transition](F20.pdf#page=2) · [3 Weak signals at arbitrary occupancy](F20.pdf#page=3) · [4 Moderate deviations](F20.pdf#page=4) · [5 Dense fixed budgets](F20.pdf#page=4) · [6 Interpretation for distribution testing](F20.pdf#page=5)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`risk`](repro/risk/) · [Saved output](repro/receipts/risk/)

## Scope

The proof specifies a fixed equal-prior experiment with retained independent signs. The risk is for this experiment only. The finite calculations test its formulas. No unrestricted minimax or priority claim is made.
