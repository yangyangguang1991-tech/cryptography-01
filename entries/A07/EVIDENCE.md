# CRY-01-A07 · Evidence and page map

The [reading copy](A07.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](A07.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–4](A07.pdf#page=2) | [094 · Sharp distances from majority for noise stability](papers/majority-radii/main.pdf) | [TeX](papers/majority-radii/main.tex) |

## Critical perturbations of Gaussian stability for majority

[Statement and model](A07.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Sharp distances from majority for noise stability](papers/majority-radii/main.pdf) · [Source](papers/majority-radii/main.tex)

   [1 Spectral margin](A07.pdf#page=2) · [2 Editing inequalities](A07.pdf#page=3) · [3 Unrestricted radii](A07.pdf#page=3) · [4 Monotonicity and erasure](A07.pdf#page=3) · [5 Sharp monotone constructions](A07.pdf#page=4)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`radii`](repro/radii/) · [Saved output](repro/receipts/radii/)

## Scope

The limiting statements are research claims. The local calculations test the spectrum, margins and constructions at finite dimensions. They cannot establish uniformity in a moving correlation or sharpness of the separate erasure radius.
