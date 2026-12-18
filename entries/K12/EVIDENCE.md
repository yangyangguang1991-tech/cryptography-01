# CRY-01-K12 · Evidence and page map

The [reading copy](K12.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](K12.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–5](K12.pdf#page=2) | [021 · Which three-dimensional spaces of rules admit a common erasing channel on the four-letter source?](papers/common-subspaces/main.pdf) | [TeX](papers/common-subspaces/main.tex) |
| [6–8](K12.pdf#page=6) | [170 · Uniform approximate erasure by a single channel for every binary rule on the four-letter source](papers/uniform-approximation/main.pdf) | [TeX](papers/uniform-approximation/main.tex) |

## Classifying subspaces for a common processing channel

[Statement and model](K12.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Which three-dimensional spaces of rules admit a common erasing channel on the four-letter source?](papers/common-subspaces/main.pdf) · [Source](papers/common-subspaces/main.tex)

   Existence and the obstruction · Exact costs for separated shared labels · An output-rank obstruction for arbitrary joint channels

2. [Uniform approximate erasure by a single channel for every binary rule on the four-letter source](papers/uniform-approximation/main.pdf) · [Source](papers/uniform-approximation/main.tex)

   Upper bounds · Lower bounds

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`manuscript-tests`](repro/manuscript-tests/) · [Saved output](repro/receipts/manuscript-tests/)

## Scope

A zero product does not count as a sign change. This is a common-channel test. Choosing a separate channel for each individual function weakens the task.
