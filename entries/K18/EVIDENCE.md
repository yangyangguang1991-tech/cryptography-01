# CRY-01-K18 · Evidence and page map

The [reading copy](K18.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](K18.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–4](K18.pdf#page=2) | [170 · Uniform approximate erasure by a single channel for every binary rule on the four-letter source](papers/uniform-approximation/main.pdf) | [TeX](papers/uniform-approximation/main.tex) |

## Approximation error with a common channel

[Statement and model](K18.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Uniform approximate erasure by a single channel for every binary rule on the four-letter source](papers/uniform-approximation/main.pdf) · [Source](papers/uniform-approximation/main.tex)

   Upper bounds · Lower bounds

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`manuscript-tests`](repro/manuscript-tests/) · [Saved output](repro/receipts/manuscript-tests/)

## Scope

The metrics measure approximate independence using a fixed processing. They are distinct from the rank-one decomposition loss $`C_n`$. A decaying upper bound at increasing noise does not give an exact zero at finite noise. The normalized covariance bounds apply to four letters and nonconstant rules. The denominator uses unconditional standard deviations.
