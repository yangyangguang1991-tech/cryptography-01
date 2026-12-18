# CRY-01-K24 · Evidence and page map

The [reading copy](K24.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](K24.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–7](K24.pdf#page=3) | [030 · An optimal continuous mixture for one-copy absolute moments at small cross-cell mass](papers/continuous-mixtures/main.pdf) | [TeX](papers/continuous-mixtures/main.tex) |
| [8–12](K24.pdf#page=8) | [150 · A mixture of slopes extends the exact product-score interval for the four-letter source](papers/slope-mixture/main.pdf) | [TeX](papers/slope-mixture/main.tex) |
| [13–19](K24.pdf#page=13) | [083 · The exact one-copy comparison at large mass by two coupled families of slopes](papers/large-mass/main.pdf) | [TeX](papers/large-mass/main.tex) |

## One-copy loss for a fixed rank-one mixture

[Statement and model](K24.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [An optimal continuous mixture for one-copy absolute moments at small cross-cell mass](papers/continuous-mixtures/main.pdf) · [Source](papers/continuous-mixtures/main.tex)

   [1 Comparison and formula](K24.pdf#page=3) · [2 A continuum of cancellation tests](K24.pdf#page=3) · [3 A matching mixture](K24.pdf#page=4) · [4 All real scores](K24.pdf#page=4) · [5 Product lower bound for every positive mass](K24.pdf#page=5) · [6 Closing the interval up to tau=1/2](K24.pdf#page=6) · [7 The intermediate masses](K24.pdf#page=7)

2. [A mixture of slopes extends the exact product-score interval for the four-letter source](papers/slope-mixture/main.pdf) · [Source](papers/slope-mixture/main.tex)

   [1 Statement](K24.pdf#page=8) · [2 A sufficient family of one-copy tests](K24.pdf#page=8) · [3 Continuous slopes and the endpoint of their exact interval](K24.pdf#page=10) · [4 An alternative for larger mass](K24.pdf#page=11)

3. [The exact one-copy comparison at large mass by two coupled families of slopes](papers/large-mass/main.pdf) · [Source](papers/large-mass/main.tex)

   [1 Statement](K24.pdf#page=13) · [2 Matrices and cancellation scores](K24.pdf#page=14) · [3 A mixture attaining the test budget](K24.pdf#page=14) · [4 Extension to all real scores](K24.pdf#page=15) · [5 A distribution proving optimality](K24.pdf#page=17)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`large`](repro/large/) · [Saved output](repro/receipts/large/)
- [`continuous`](repro/continuous/) · [Saved output](repro/receipts/continuous/)

## Scope

The large-mass all-parameter argument remains a research manuscript. A finite replay cannot establish that continuum claim. A fixed rank-one decomposition need not be realizable by processing Eve's labels.
