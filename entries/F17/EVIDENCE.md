# CRY-01-F17 · Evidence and page map

The [reading copy](F17.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](F17.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–5](F17.pdf#page=2) | [105 · What single-test acceptance probabilities determine in classical parallel verification](papers/parallel-outcomes/main.pdf) | [TeX](papers/parallel-outcomes/main.tex) |

## Single-prover parallel repetition and arbitrary rewards

[Statement and model](F17.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [What single-test acceptance probabilities determine in classical parallel verification](papers/parallel-outcomes/main.pdf) · [Source](papers/parallel-outcomes/main.tex)

   [1 Outcomes of independent private-coin tests](F17.pdf#page=2) · [2 A density threshold for joint success](F17.pdf#page=3) · [3 An independently checkable 160-test example](F17.pdf#page=4)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`payoffs`](repro/payoffs/) · [Saved output](repro/receipts/payoffs/)

## Scope

Independence of verifier experiments and the single-prover model matter. General rewards require the full set comparison. This argument does not solve multiprover parallel repetition.
