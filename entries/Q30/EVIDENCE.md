# CRY-01-Q30 · Evidence and page map

The [reading copy](Q30.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](Q30.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–4](Q30.pdf#page=3) | [157 · Subset bounds and upper tails for two parallel tests](papers/subset-tails/main.pdf) | [TeX](papers/subset-tails/main.tex) |

## Error tolerance for repeated anticommuting measurements

[Statement and model](Q30.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

The example checks signed projection overlaps and all ternary question-distance profiles through length nine. The manuscript applies the general subset argument.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Subset bounds and upper tails for two parallel tests](papers/subset-tails/main.pdf) · [Source](papers/subset-tails/main.tex)

   [1 The probabilistic step](Q30.pdf#page=3) · [2 Anticommuting questions](Q30.pdf#page=3) · [3 Independent challenges over eight elements](Q30.pdf#page=3)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`example`](repro/example/) · [Saved output](repro/receipts/example/)

## Scope

This corollary allows errors in the answers. The referee uses ideal projective measurements, with independent uniform questions independent of the initial state. Receivers may make joint measurements over the entire question string and the initial state may correlate registers. The tail parameter is not a claimed exact one-shot value.
