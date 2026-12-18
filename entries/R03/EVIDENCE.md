# CRY-01-R03 · Evidence and page map

The [reading copy](R03.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](R03.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–4](R03.pdf#page=3) | [118 · From positive rate to finite rectangles](papers/positive-rectangles/main.pdf) | [TeX](papers/positive-rectangles/main.tex) |

## A covariance criterion for positive two-way key rates

[Statement and model](R03.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [From positive rate to finite rectangles](papers/positive-rectangles/main.pdf) · [Source](papers/positive-rectangles/main.tex)

   [1 The binary test](R03.pdf#page=3) · [2 The critical source](R03.pdf#page=4)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`tangent`](repro/tangent/) · [Saved output](repro/receipts/tangent/)

## Scope

The blocklength is existential. A finite negative search cannot decide zero rate in general. For a fixed rational rectangle the real-score test is a rational symmetric-matrix sign test.
