# CRY-01-Q25 · Evidence and page map

The [reading copy](Q25.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](Q25.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–7](Q25.pdf#page=2) | [110 · Partial transpose and Schmidt-rank-two tests for Bell guessing](papers/partial-transpose/main.pdf) | [TeX](papers/partial-transpose/main.tex) |

## A partial-transpose criterion for assisted Bell guessing

[Statement and model](Q25.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Partial transpose and Schmidt-rank-two tests for Bell guessing](papers/partial-transpose/main.pdf) · [Source](papers/partial-transpose/main.tex)

   [1 A source cut and a joint measurement](Q25.pdf#page=2) · [2 Two binary reporters](Q25.pdf#page=3) · [3 One heralded label and distillability](Q25.pdf#page=4) · [4 Why the joint effect matters](Q25.pdf#page=5) · [5 Parallel guesses](Q25.pdf#page=6)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`ppt`](repro/ppt/) · [Saved output](repro/receipts/ppt/)

## Scope

The score $`10/19`$ in the postselected example is conditional. The herald probability and a rule on failure would be needed for an unconditional comparison.
