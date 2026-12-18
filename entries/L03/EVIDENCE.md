# CRY-01-L03 · Evidence and page map

The [reading copy](L03.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](L03.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–4](L03.pdf#page=2) | [107 · Simultaneous parity guesses with classical and quantum signals](papers/parity-cutoffs/main.pdf) | [TeX](papers/parity-cutoffs/main.tex) |

## Simultaneous parity guessing for arbitrary player and copy counts

[Statement and model](L03.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Simultaneous parity guesses with classical and quantum signals](papers/parity-cutoffs/main.pdf) · [Source](papers/parity-cutoffs/main.tex)

   [1 Binary coupling](L03.pdf#page=2) · [2 Additive noise](L03.pdf#page=2) · [3 Arbitrary finite classical observations](L03.pdf#page=3) · [4 Full-rank joint quantum states](L03.pdf#page=3)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`orbit`](repro/orbit/) · [Saved output](repro/receipts/orbit/)

## Scope

For two players with independent flips of probability $`1/10`$, use $`\max(1/2,(1+(4/5)^n)^2/4)`$. The first exact half is at four copies. Guessing every individual bit is a different payoff.
