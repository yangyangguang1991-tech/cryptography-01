# CRY-01-K10 · Evidence and page map

The [reading copy](K10.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](K10.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–5](K10.pdf#page=2) | [104 · Two copies of the three-letter source under every deterministic binary map](papers/paired-channels/main.pdf) | [TeX](papers/paired-channels/main.tex) |

## The 512 deterministic binary maps of a three-letter source

[Statement and model](K10.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Two copies of the three-letter source under every deterministic binary map](papers/paired-channels/main.pdf) · [Source](papers/paired-channels/main.tex)

   [1 Statement](K10.pdf#page=2) · [2 Finite proof](K10.pdf#page=3) · [3 Reproduction](K10.pdf#page=4)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`paired`](repro/paired/) · [Saved output](repro/receipts/paired/)

## Scope

The calculation permits those deterministic two-copy maps. Taking convex combinations of rules with different channels need not give one channel for every stochastic rule.
