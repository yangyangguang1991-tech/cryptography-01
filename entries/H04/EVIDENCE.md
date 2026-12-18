# CRY-01-H04 · Evidence and page map

The [reading copy](H04.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](H04.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–3](H04.pdf#page=2) | [126 · Adaptive lists for a single forced port](papers/ranked-lists/main.pdf) | [TeX](papers/ranked-lists/main.tex) |

## Adaptive lists for one hidden anomaly position

[Statement and model](H04.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Adaptive lists for a single forced port](papers/ranked-lists/main.pdf) · [Source](papers/ranked-lists/main.tex)

   [1 Exact finite decision problem](H04.pdf#page=2) · [2 A message as a point target](H04.pdf#page=3)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`lists`](repro/lists/) · [Saved output](repro/receipts/lists/)

## Scope

For a message reporting the sole exceptional index, the optimal simulation distance is one minus the value at $`d=1`$. This equality concerns that first message. Additional messages can carry further distinguishing information.
