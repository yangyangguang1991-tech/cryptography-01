# CRY-01-K06 · Evidence and page map

The [reading copy](K06.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](K06.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–6](K06.pdf#page=3) | [100 · The sharp universal one-letter threshold against the full opposite letter](papers/one-letter/main.pdf) | [TeX](papers/one-letter/main.tex) |
| [7–13](K06.pdf#page=7) | [013 · Which finite channels admit conditional independence on the Renner–Wolf source?](papers/channel-geometry/main.pdf) | [TeX](papers/channel-geometry/main.tex) |
| [14–22](K06.pdf#page=14) | [053 · Binary filtering of the Renner–Wolf source and conditional independence](papers/filtering/main.pdf) | [TeX](papers/filtering/main.tex) |

## The one-copy threshold when one side keeps its entire letter

[Statement and model](K06.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [The sharp universal one-letter threshold against the full opposite letter](papers/one-letter/main.pdf) · [Source](papers/one-letter/main.tex)

   Lower bounds for the family · Constructions attaining the bounds · Why the universal threshold is exact

2. [Which finite channels admit conditional independence on the Renner–Wolf source?](papers/channel-geometry/main.pdf) · [Source](papers/channel-geometry/main.tex)

   Sharp thresholds for two sign patterns · One source parameter for all blocklengths under a contrast condition · Exact product-channel decision at every blocklength

3. [Binary filtering of the Renner–Wolf source and conditional independence](papers/filtering/main.pdf) · [Source](papers/filtering/main.tex)

   [1 Source and statement](K06.pdf#page=14) · [2 Proof of the filtering theorem](K06.pdf#page=14) · [3 The unfiltered claim and the zero rows](K06.pdf#page=16) · [4 Arbitrary block length with a rank condition](K06.pdf#page=17) · [5 A single shared diagonal](K06.pdf#page=18) · [6 Line transformations and composition](K06.pdf#page=20) · [7 Scope and reproducibility](K06.pdf#page=22)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`transfer`](repro/transfer/) · [Saved output](repro/receipts/transfer/)
- [`manuscript-tests`](repro/manuscript-tests/) · [Saved output](repro/receipts/manuscript-tests/)

## Scope

Both thresholds retain the entire opposite letter. They need not equal the threshold when both parties output bits. Positive intrinsic information alone is insufficient for a positive secret-key rate.
