# CRY-01-R04 · Evidence and page map

The [reading copy](R04.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](R04.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–3](R04.pdf#page=2) | [118 · From positive rate to finite rectangles](papers/positive-rectangles/main.pdf) | [TeX](papers/positive-rectangles/main.tex) |

## Reducing the high-noise zero-rate question to a uniform 14-cell source

[Statement and model](R04.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [From positive rate to finite rectangles](papers/positive-rectangles/main.pdf) · [Source](papers/positive-rectangles/main.tex)

   [1 The binary test](R04.pdf#page=2) · [2 The critical source](R04.pdf#page=3)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`two-copy`](repro/two-copy/) · [Saved output](repro/receipts/two-copy/)

## Scope

The reduction preserves the quantifier over all finite blocklengths. Monotonicity gives an initial interval of positivity. It does not by itself decide membership at a boundary or the uniform source's rate.
