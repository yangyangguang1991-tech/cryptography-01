# CRY-01-L05 · Evidence and page map

The [reading copy](L05.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](L05.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–4](L05.pdf#page=2) | [107 · Simultaneous parity guesses with classical and quantum signals](papers/parity-cutoffs/main.pdf) | [TeX](papers/parity-cutoffs/main.tex) |

## Finite cutoffs for noncommuting or entangled quantum inputs

[Statement and model](L05.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Simultaneous parity guesses with classical and quantum signals](papers/parity-cutoffs/main.pdf) · [Source](papers/parity-cutoffs/main.tex)

   [1 Binary coupling](L05.pdf#page=2) · [2 Additive noise](L05.pdf#page=2) · [3 Arbitrary finite classical observations](L05.pdf#page=3) · [4 Full-rank joint quantum states](L05.pdf#page=3)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`signals`](repro/signals/) · [Saved output](repro/receipts/signals/)

## Scope

Full-rank marginals alone do not imply the required joint support. The constant strategy uses the fair prior and only one parity bit.
