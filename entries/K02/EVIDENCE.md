# CRY-01-K02 · Evidence and page map

The [reading copy](K02.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](K02.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–11](K02.pdf#page=3) | [053 · Binary filtering of the Renner–Wolf source and conditional independence](papers/filtering/main.pdf) | [TeX](papers/filtering/main.tex) |

## Zero-mass rows in KTV Theorem 7.2

[Statement and model](K02.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

Read the two interpretations separately. The finite tables test a possible erratum under one reading. The interpretation of the cited source needs editorial judgment.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Binary filtering of the Renner–Wolf source and conditional independence](papers/filtering/main.pdf) · [Source](papers/filtering/main.tex)

   [1 Source and statement](K02.pdf#page=3) · [2 Proof of the filtering theorem](K02.pdf#page=3) · [3 The unfiltered claim and the zero rows](K02.pdf#page=5) · [4 Arbitrary block length with a rank condition](K02.pdf#page=6) · [5 A single shared diagonal](K02.pdf#page=7) · [6 Line transformations and composition](K02.pdf#page=9) · [7 Scope and reproducibility](K02.pdf#page=11)

## Verification

[S041](proofs/scale.py) · Check the two parameter readings at cross mass two, including all minors.

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`transfer`](repro/transfer/) · [Saved output](repro/receipts/transfer/)

## Scope

The two parameter conventions give distinct binary rules. Both admit erasure. The filtering theorem supplies the separate universal step. The proposed reading has no confirmed erratum from the original authors.
