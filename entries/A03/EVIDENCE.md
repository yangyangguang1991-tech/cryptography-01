# CRY-01-A03 · Evidence and page map

The [reading copy](A03.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](A03.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–5](A03.pdf#page=3) | [158 · An exhaustive support obstruction for threshold sharing](papers/ternary-obstruction/main.pdf) | [TeX](papers/ternary-obstruction/main.tex) |

## Four-party thresholds under weak privacy and binary classification

[Statement and model](A03.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

Read the reduction before inspecting the tree. Verify every leaf and every split. The four-symbol construction supplies the upper bound.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [An exhaustive support obstruction for threshold sharing](papers/ternary-obstruction/main.pdf) · [Source](papers/ternary-obstruction/main.tex)

   [Open the proof on page 3](A03.pdf#page=3)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`sharing`](repro/sharing/) · [Saved output](repro/receipts/sharing/)

## Scope

Bogdanov and Chen, Theorem 1, give the four-symbol upper bound. Here the exclusion uses ordered supports without anonymity. Equal supports do not require equal probabilities. We claim no priority.

## Comparison with the full preprint

The [source comparison](COMPARISON.md) identifies the applicable theorems and the direction of the restriction argument. The [independent ordered search](repro/sharing/support_search.py) and [its output](repro/receipts/sharing/support_search.py.txt) supplement the proof-tree verification. Both computations are explained in the [technical manuscript](papers/ternary-obstruction/main.pdf#page=2).
