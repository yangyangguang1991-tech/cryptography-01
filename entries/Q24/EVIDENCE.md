# CRY-01-Q24 · Evidence and page map

The [reading copy](Q24.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](Q24.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–7](Q24.pdf#page=2) | [096 · Control, rank and exact semidefinite programs for two-source Bell guessing](papers/matrix-control/main.pdf) | [TeX](papers/matrix-control/main.tex) |
| [8–12](Q24.pdf#page=8) | [068 · A selfadjoint flip block loses value in a two-source Bell guessing problem](papers/flip-block/main.pdf) | [TeX](papers/flip-block/main.tex) |
| [13–15](Q24.pdf#page=13) | [135 · Exact Schmidt ranks for a Bell guessing advantage with coherent source labels](papers/schmidt-rank/main.pdf) | [TeX](papers/schmidt-rank/main.tex) |

## Minimum operator Schmidt rank for Bell-sign guessing with independent sources

[Statement and model](Q24.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Control, rank and exact semidefinite programs for two-source Bell guessing](papers/matrix-control/main.pdf) · [Source](papers/matrix-control/main.tex)

   [1 The two-source problem](Q24.pdf#page=2) · [2 An obstruction from controlled operations](Q24.pdf#page=3) · [3 The exact rank threshold for physical reflections](Q24.pdf#page=4) · [4 Fixing one source and one measurement](Q24.pdf#page=5)

2. [A selfadjoint flip block loses value in a two-source Bell guessing problem](papers/flip-block/main.pdf) · [Source](papers/flip-block/main.tex)

   [1 Sources and quantifiers](Q24.pdf#page=8) · [2 Projection onto the first correct guess](Q24.pdf#page=9) · [3 Two coupled rows](Q24.pdf#page=9) · [4 An unrestricted witness](Q24.pdf#page=12)

3. [Exact Schmidt ranks for a Bell guessing advantage with coherent source labels](papers/schmidt-rank/main.pdf) · [Source](papers/schmidt-rank/main.tex)

   [1 The optimization](Q24.pdf#page=13) · [2 Two obstructions](Q24.pdf#page=13) · [3 A rational witness and exact padding](Q24.pdf#page=14)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`control`](repro/control/) · [Saved output](repro/receipts/control/)
- [`bell`](repro/bell/) · [Saved output](repro/receipts/bell/)

## Scope

The result determines the onset of strict advantage in the two specified models. It leaves the unrestricted optimum above those thresholds open.
