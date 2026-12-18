# CRY-01-Q27 · Evidence and page map

The [reading copy](Q27.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](Q27.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2](Q27.pdf#page=2) | [054 · A finite projective design attaining the balanced-bit bound](papers/finite-design/main.pdf) | [TeX](papers/finite-design/main.tex) |

## Design measurements and balanced bits

[Statement and model](Q27.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

The example checks both projective moments entry by entry for all even dimensions from 2 through 12, using rational phase averages.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [A finite projective design attaining the balanced-bit bound](papers/finite-design/main.pdf) · [Source](papers/finite-design/main.tex)

   [Open the proof on page 2](Q27.pdf#page=2)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`example`](repro/example/) · [Saved output](repro/receipts/example/)

## Scope

This is a finite weighted construction for a single prescribed bit. It does not establish existence of symmetric informationally complete measurements in general dimensions.
