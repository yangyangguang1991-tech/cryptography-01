# CRY-01-Q26 · Evidence and page map

The [reading copy](Q26.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](Q26.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–3](Q26.pdf#page=2) | [074 · Classical outcome budgets for a Haar key](papers/haar-memory/main.pdf) | [TeX](papers/haar-memory/main.tex) |
| [4–8](Q26.pdf#page=4) | [103 · A Sharp Clifford Overlap Tradeoff and Bounds with One Bounded Quantum Memory](papers/overlap/main.pdf) | [TeX](papers/overlap/main.tex) |

## Finite classical memory for Haar-distributed keys

[Statement and model](Q26.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Classical outcome budgets for a Haar key](papers/haar-memory/main.pdf) · [Source](papers/haar-memory/main.tex)

   [1 Reduction to a finite partition](Q26.pdf#page=2) · [2 Saturation](Q26.pdf#page=2)

2. [A Sharp Clifford Overlap Tradeoff and Bounds with One Bounded Quantum Memory](papers/overlap/main.pdf) · [Source](papers/overlap/main.tex)

   [1 Statement](Q26.pdf#page=4) · [2 A complex Bessel inequality](Q26.pdf#page=4) · [3 Purification and the correlation budget](Q26.pdf#page=5) · [4 Guessing and a necessary memory size](Q26.pdf#page=5) · [5 A sharp, dimension-free overlap tradeoff](Q26.pdf#page=6) · [6 A stronger memory bound](Q26.pdf#page=7) · [7 Checks and limitations](Q26.pdf#page=8)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`haar`](repro/haar/) · [Saved output](repro/receipts/haar/)
- [`memory-audit`](repro/memory-audit/) · [Saved output](repro/receipts/memory-audit/)

## Scope

The restriction is classical outcome count, not preserved quantum memory. A discrete subgroup comparison at the second moment need not persist at higher moments. Zeros pad shorter rank lists. For $`d=2`$ and $`L=1`$ the only rank is two, with bias zero by tracelessness.
