# CRY-01-K25 · Evidence and page map

The [reading copy](K25.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](K25.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–5](K25.pdf#page=3) | [142 · Sharp absolute-moment comparison for real product scores in a range containing the phase threshold](papers/sharp-comparison/main.pdf) | [TeX](papers/sharp-comparison/main.tex) |
| [6–10](K25.pdf#page=6) | [030 · An optimal continuous mixture for one-copy absolute moments at small cross-cell mass](papers/continuous-mixtures/main.pdf) | [TeX](papers/continuous-mixtures/main.tex) |
| [11–15](K25.pdf#page=11) | [150 · A mixture of slopes extends the exact product-score interval for the four-letter source](papers/slope-mixture/main.pdf) | [TeX](papers/slope-mixture/main.tex) |
| [16–22](K25.pdf#page=16) | [083 · The exact one-copy comparison at large mass by two coupled families of slopes](papers/large-mass/main.pdf) | [TeX](papers/large-mass/main.tex) |

## Multicopy exponent and matching bounds for a fixed mixture

[Statement and model](K25.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Sharp absolute-moment comparison for real product scores in a range containing the phase threshold](papers/sharp-comparison/main.pdf) · [Source](papers/sharp-comparison/main.tex)

   [1 Statement and construction](K25.pdf#page=3) · [2 The one-copy bound](K25.pdf#page=4) · [3 The smaller parameters](K25.pdf#page=5)

2. [An optimal continuous mixture for one-copy absolute moments at small cross-cell mass](papers/continuous-mixtures/main.pdf) · [Source](papers/continuous-mixtures/main.tex)

   [1 Comparison and formula](K25.pdf#page=6) · [2 A continuum of cancellation tests](K25.pdf#page=6) · [3 A matching mixture](K25.pdf#page=7) · [4 All real scores](K25.pdf#page=7) · [5 Product lower bound for every positive mass](K25.pdf#page=8) · [6 Closing the interval up to tau=1/2](K25.pdf#page=9) · [7 The intermediate masses](K25.pdf#page=10)

3. [A mixture of slopes extends the exact product-score interval for the four-letter source](papers/slope-mixture/main.pdf) · [Source](papers/slope-mixture/main.tex)

   [1 Statement](K25.pdf#page=11) · [2 A sufficient family of one-copy tests](K25.pdf#page=11) · [3 Continuous slopes and the endpoint of their exact interval](K25.pdf#page=13) · [4 An alternative for larger mass](K25.pdf#page=14)

4. [The exact one-copy comparison at large mass by two coupled families of slopes](papers/large-mass/main.pdf) · [Source](papers/large-mass/main.tex)

   [1 Statement](K25.pdf#page=16) · [2 Matrices and cancellation scores](K25.pdf#page=17) · [3 A mixture attaining the test budget](K25.pdf#page=17) · [4 Extension to all real scores](K25.pdf#page=18) · [5 A distribution proving optimality](K25.pdf#page=20)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`large`](repro/large/) · [Saved output](repro/receipts/large/)
- [`continuous`](repro/continuous/) · [Saved output](repro/receipts/continuous/)
- [`sharp`](repro/sharp/) · [Saved output](repro/receipts/sharp/)

## Scope

The interval claim is separate from the global lower bound. The exact-score replay covers 6,889 ordered score pairs at each of nine masses (62,001 comparisons) and boundary tests. It cannot imply multiplicativity at arbitrary mass.
