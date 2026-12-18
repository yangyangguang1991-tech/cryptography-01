# CRY-01-F19 · Evidence and page map

The [reading copy](F19.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](F19.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–3](F19.pdf#page=2) | [157 · Subset bounds and upper tails for two parallel tests](papers/subset-tails/main.pdf) | [TeX](papers/subset-tails/main.tex) |

## Threshold tails for independent finite-field challenges

[Statement and model](F19.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

The example enumerates all one-coordinate response pairs and verifies the Walsh sums for one and two field challenges.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Subset bounds and upper tails for two parallel tests](papers/subset-tails/main.pdf) · [Source](papers/subset-tails/main.tex)

   [1 The probabilistic step](F19.pdf#page=2) · [2 Anticommuting questions](F19.pdf#page=2) · [3 Independent challenges over eight elements](F19.pdf#page=2)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`example`](repro/example/) · [Saved output](repro/receipts/example/)

## Scope

For arbitrary nonsignalling answers the conclusion fails. Draw the first answer string uniformly and set the second to the coordinatewise target minus the first. Both marginals are uniform for every question pair, yet every coordinate wins.
