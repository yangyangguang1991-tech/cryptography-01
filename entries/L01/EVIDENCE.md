# CRY-01-L01 · Evidence and page map

The [reading copy](L01.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](L01.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–10](L01.pdf#page=2) | [009 · Binary local simultaneous state discrimination for any number of players](papers/binary-guesses/main.pdf) | [TeX](papers/binary-guesses/main.tex) |

## Binary local simultaneous state discrimination for any number of players

[Statement and model](L01.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Binary local simultaneous state discrimination for any number of players](papers/binary-guesses/main.pdf) · [Source](papers/binary-guesses/main.tex)

   [1 The binary guessing problem](L01.pdf#page=2) · [2 Exact optimization and a second proof](L01.pdf#page=3) · [3 Guessing the parity of independent secrets](L01.pdf#page=4) · [4 Quantifying departures from marginal independence](L01.pdf#page=5) · [5 An exact value at every repetition for additive signals](L01.pdf#page=6) · [6 Finite-time equality for general noisy sources](L01.pdf#page=7) · [7 Noncommuting quantum signals](L01.pdf#page=8) · [8 Full-rank joint quantum inputs](L01.pdf#page=8)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`cuts`](repro/cuts/) · [Saved output](repro/receipts/cuts/)

## Scope

Candidate answer to the arbitrary-player question in Section 1.2 of the cited work. For each fixed answer the players' threshold intervals are nested. The two unanimous outcomes are disjoint. The argument requires one common binary target and classical questions.
