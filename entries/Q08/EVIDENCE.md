# CRY-01-Q08 · Evidence and page map

The [reading copy](Q08.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](Q08.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–6](Q08.pdf#page=3) | [041 · A strict separation at one hundred keys](papers/distance-eight/main.pdf) | [TeX](papers/distance-eight/main.tex) |
| [7–9](Q08.pdf#page=7) | [058 · The first strict gap at level four occurs at seventy-one keys](papers/first-gap/main.pdf) | [TeX](papers/first-gap/main.tex) |
| [10–15](Q08.pdf#page=10) | [087 · The exact threshold at level four for the signed moment relaxation of the anticommuting game](papers/level-four/main.pdf) | [TeX](papers/level-four/main.tex) |

## Separating formal moments from physical values at 100 keys

[Statement and model](Q08.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

Use the distance-eight paper and the spectral directory for the strict separation. The file raw100.json in the tail directory is a distinct fourth-level example. The spectral point, its positive congruences and the operator upper bound travel together.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [A strict separation at one hundred keys](papers/distance-eight/main.pdf) · [Source](papers/distance-eight/main.tex)

   [1 Operator and formal problems](Q08.pdf#page=3) · [2 All the required balls](Q08.pdf#page=3) · [3 Sufficiency of the block inequalities](Q08.pdf#page=4) · [4 The physical bound](Q08.pdf#page=6)

2. [The first strict gap at level four occurs at seventy-one keys](papers/first-gap/main.pdf) · [Source](papers/first-gap/main.tex)

   [1 A strict lower witness](Q08.pdf#page=7) · [2 The five full tests](Q08.pdf#page=7) · [3 A second verification and the search](Q08.pdf#page=9)

3. [The exact threshold at level four for the signed moment relaxation of the anticommuting game](papers/level-four/main.pdf) · [Source](papers/level-four/main.tex)

   [1 The cutoff](Q08.pdf#page=10) · [2 Seventeen rational inputs](Q08.pdf#page=10) · [3 Two checks of positivity](Q08.pdf#page=11) · [4 Covering all larger integers](Q08.pdf#page=12) · [5 How the thirteen inputs were found](Q08.pdf#page=14)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations. Add `--deep` to include the extended reconstructions.

- [`four-gap`](repro/four-gap/) · [Saved output](repro/receipts/four-gap/)
- [`tail`](repro/tail/) · [Saved output](repro/receipts/tail/)
- [`spectral`](repro/spectral/) · [Saved output](repro/receipts/spectral/)
- [`extra-gap`](repro/extra-gap/) · [Saved output](repro/receipts/extra-gap/)

## Scope

This separates a formal feasible point from the physical supremum at the same key count. No physical strategy is obtained from that point. The independent fourth-level examples in the tail suite serve a different comparison. Only the empty tail stores both mixed signs. The extra block is equivalent to its neighbor. A formal positive point need not have a physical realization.
