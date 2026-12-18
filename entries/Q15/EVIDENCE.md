# CRY-01-Q15 · Evidence and page map

The [reading copy](Q15.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](Q15.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–4](Q15.pdf#page=2) | [119 · Two sharp bias regions for anticommuting measurements](papers/prediction-balls/main.pdf) | [TeX](papers/prediction-balls/main.tex) |

## Signed prediction regions for a single receiver

[Statement and model](Q15.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Two sharp bias regions for anticommuting measurements](papers/prediction-balls/main.pdf) · [Source](papers/prediction-balls/main.tex)

   [1 One receiver](Q15.pdf#page=2) · [2 Several receivers without signalling](Q15.pdf#page=4)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`graphs`](repro/graphs/) · [Saved output](repro/receipts/graphs/)
- [`weighted`](repro/weighted/) · [Saved output](repro/receipts/weighted/)

## Scope

The dimension of the full output and the Schmidt number impose different constraints. To preserve the maximally mixed marginal, mix the orthogonal Pauli planes with their dimension weights and send the plane index. The bias region is marginal and gives no product formula for joint success.
