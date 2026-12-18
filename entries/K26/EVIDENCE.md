# CRY-01-K26 · Evidence and page map

The [reading copy](K26.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](K26.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–8](K26.pdf#page=3) | [160 · A strict three-copy improvement over the best one-copy mixture for absolute conditional products](papers/three-copies/main.pdf) | [TeX](papers/three-copies/main.tex) |

## A strict advantage of three-copy mixtures over products

[Statement and model](K26.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [A strict three-copy improvement over the best one-copy mixture for absolute conditional products](papers/three-copies/main.pdf) · [Source](papers/three-copies/main.tex)

   [1 Statement](K26.pdf#page=3) · [2 The one-copy lower bound](K26.pdf#page=4) · [3 The one-copy support and the active tests](K26.pdf#page=4) · [4 A change of decomposition](K26.pdf#page=6) · [5 Strict improvement](K26.pdf#page=6) · [6 Verifying the average](K26.pdf#page=7)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`triple`](repro/triple/) · [Saved output](repro/receipts/triple/)

## Scope

This proof gives no two-copy strict inequality. It concerns the decomposition functional and leaves the all-blocklength binary source conjecture unresolved.
