# CRY-01-R12 · Evidence and page map

The [reading copy](R12.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](R12.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–5](R12.pdf#page=3) | [039 · Cycle products for a common match flag](papers/directed-cycles/main.pdf) | [TeX](papers/directed-cycles/main.tex) |

## A directed-cycle criterion for asymmetric flags

[Statement and model](R12.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Cycle products for a common match flag](papers/directed-cycles/main.pdf) · [Source](papers/directed-cycles/main.tex)

   [1 The zero certificate](R12.pdf#page=3) · [2 A strict short cycle](R12.pdf#page=4)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`cycles`](repro/cycles/) · [Saved output](repro/receipts/cycles/)

## Scope

On at most three symbols the short cycles exhaust simple cycles. On four cyclic labels take weights $`1,1/2,4,4`$ by displacement. All short tests pass and the forward four-cycle has product $`1/16`$. The longer-cycle positive-key question is left open. The equivalence uses one common matching flag and distinct ordered error flags. Other disclosures need a separate analysis.
