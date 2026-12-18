# CRY-01-K05 · Evidence and page map

The [reading copy](K05.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](K05.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–5](K05.pdf#page=2) | [173 · Exact linear feasibility for equal bit rules and an unrestricted lower bound on the noise threshold](papers/unrestricted-tests/main.pdf) | [TeX](papers/unrestricted-tests/main.tex) |
| [6–10](K05.pdf#page=6) | [114 · A monotone polynomial dual for two stochastic bits and an asymmetric obstruction for the four-letter source](papers/polynomial-dual/main.pdf) | [TeX](papers/polynomial-dual/main.tex) |

## A uniform necessary lower bound for randomized bits on both sides

[Statement and model](K05.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Exact linear feasibility for equal bit rules and an unrestricted lower bound on the noise threshold](papers/unrestricted-tests/main.pdf) · [Source](papers/unrestricted-tests/main.tex)

   A symmetric linear programme at any length · A rational one-letter certificate

2. [A monotone polynomial dual for two stochastic bits and an asymmetric obstruction for the four-letter source](papers/polynomial-dual/main.pdf) · [Source](papers/polynomial-dual/main.tex)

   Duality for arbitrary finite labelled sources · A family of finite transportation tests · A finite test for any proposed price certificate · Two rational certificates

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`manuscript-tests`](repro/manuscript-tests/) · [Saved output](repro/receipts/manuscript-tests/)

## Scope

The decimal $`1.0434299580`$ is a sufficient point for the specific rule, not an upper bound on the universal threshold. The proof supplies directed comparisons and separates the earlier same-rule transport estimate.
