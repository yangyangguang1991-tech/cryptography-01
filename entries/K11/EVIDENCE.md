# CRY-01-K11 · Evidence and page map

The [reading copy](K11.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](K11.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–11](K11.pdf#page=3) | [053 · Binary filtering of the Renner–Wolf source and conditional independence](papers/filtering/main.pdf) | [TeX](papers/filtering/main.tex) |

## Rejection sampling and tree elimination

[Statement and model](K11.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

Use the complete filtering paper for the rejection and capacity conditions and the rank argument. References within this directory are to the local text.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Binary filtering of the Renner–Wolf source and conditional independence](papers/filtering/main.pdf) · [Source](papers/filtering/main.tex)

   [1 Source and statement](K11.pdf#page=3) · [2 Proof of the filtering theorem](K11.pdf#page=3) · [3 The unfiltered claim and the zero rows](K11.pdf#page=5) · [4 Arbitrary block length with a rank condition](K11.pdf#page=6) · [5 A single shared diagonal](K11.pdf#page=7) · [6 Line transformations and composition](K11.pdf#page=9) · [7 Scope and reproducibility](K11.pdf#page=11)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`transfer`](repro/transfer/) · [Saved output](repro/receipts/transfer/)
- [`trees`](repro/trees/) · [Saved output](repro/receipts/trees/)

## Scope

The complete local filtering manuscript covers rejection, both capacity constraints, tree elimination, transcript leakage and perturbations. Separate erasing channels for individual slices need not work jointly. The unrestricted high-noise two-way rate remains open. The equivalence concerns a single copy. Zero cross mass is ruled out before division. The tree condition at greater lengths is sufficient.
