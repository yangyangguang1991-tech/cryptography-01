# CRY-01-F23 · Evidence and page map

The [reading copy](F23.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](F23.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–4](F23.pdf#page=2) | [024 · Linear private simultaneous comparison with perfect transcript privacy](papers/comparison/main.pdf) | [TeX](papers/comparison/main.tex) |

## Private simultaneous comparison with perfect transcript privacy

[Statement and model](F23.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Linear private simultaneous comparison with perfect transcript privacy](papers/comparison/main.pdf) · [Source](papers/comparison/main.tex)

   [1 The comparison experiment](F23.pdf#page=2) · [2 Hidden branches](F23.pdf#page=2) · [3 Hiding the unused leaves](F23.pdf#page=3) · [4 Lower bounds](F23.pdf#page=4)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`comparison`](repro/comparison/) · [Saved output](repro/receipts/comparison/)

## Scope

Perfect transcript privacy coexists with nonzero decoding error. Ball, Podolskii and Prior, arXiv:2612.15483v1, consider a different multiparty one-bit-input setting. No zero-error optimum is asserted.
