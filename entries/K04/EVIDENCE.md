# CRY-01-K04 · Evidence and page map

The [reading copy](K04.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](K04.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–7](K04.pdf#page=3) | [171 · A uniform high-noise threshold at each fixed blocklength](papers/uniform-threshold/main.pdf) | [TeX](papers/uniform-threshold/main.tex) |
| [8–14](K04.pdf#page=8) | [013 · Which finite channels admit conditional independence on the Renner–Wolf source?](papers/channel-geometry/main.pdf) | [TeX](papers/channel-geometry/main.tex) |
| [15–16](K04.pdf#page=15) | [036 · High noise for all deterministic bits at fixed blocklength](papers/deterministic-levels/main.pdf) | [TeX](papers/deterministic-levels/main.tex) |
| [17–19](K04.pdf#page=17) | [101 · One unrestricted stochastic bit at fixed blocklength](papers/one-stochastic-bit/main.pdf) | [TeX](papers/one-stochastic-bit/main.tex) |
| [20–22](K04.pdf#page=20) | [005 · Arbitrary stochastic bits at fixed precision and blocklength](papers/arbitrary-bits/main.pdf) | [TeX](papers/arbitrary-bits/main.tex) |
| [23–25](K04.pdf#page=23) | [070 · A sharp asymptotic for the fourth sign pattern](papers/geometry-asymptotics/main.pdf) | [TeX](papers/geometry-asymptotics/main.tex) |
| [26–34](K04.pdf#page=26) | [053 · Binary filtering of the Renner–Wolf source and conditional independence](papers/filtering/main.pdf) | [TeX](papers/filtering/main.tex) |

## Fixed-blocklength version of KTV Conjecture 7.1

[Statement and model](K04.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [A uniform high-noise threshold at each fixed blocklength](papers/uniform-threshold/main.pdf) · [Source](papers/uniform-threshold/main.tex)

   [Open the proof on page 3](K04.pdf#page=3)

2. [Which finite channels admit conditional independence on the Renner–Wolf source?](papers/channel-geometry/main.pdf) · [Source](papers/channel-geometry/main.tex)

   Sharp thresholds for two sign patterns · One source parameter for all blocklengths under a contrast condition · Exact product-channel decision at every blocklength

3. [High noise for all deterministic bits at fixed blocklength](papers/deterministic-levels/main.pdf) · [Source](papers/deterministic-levels/main.tex)

   [Open the proof on page 15](K04.pdf#page=15)

4. [One unrestricted stochastic bit at fixed blocklength](papers/one-stochastic-bit/main.pdf) · [Source](papers/one-stochastic-bit/main.tex)

   [Open the proof on page 17](K04.pdf#page=17)

5. [Arbitrary stochastic bits at fixed precision and blocklength](papers/arbitrary-bits/main.pdf) · [Source](papers/arbitrary-bits/main.tex)

   [Open the proof on page 20](K04.pdf#page=20)

6. [A sharp asymptotic for the fourth sign pattern](papers/geometry-asymptotics/main.pdf) · [Source](papers/geometry-asymptotics/main.tex)

   [Open the proof on page 23](K04.pdf#page=23)

7. [Binary filtering of the Renner–Wolf source and conditional independence](papers/filtering/main.pdf) · [Source](papers/filtering/main.tex)

   [1 Source and statement](K04.pdf#page=26) · [2 Proof of the filtering theorem](K04.pdf#page=26) · [3 The unfiltered claim and the zero rows](K04.pdf#page=28) · [4 Arbitrary block length with a rank condition](K04.pdf#page=29) · [5 A single shared diagonal](K04.pdf#page=30) · [6 Line transformations and composition](K04.pdf#page=32) · [7 Scope and reproducibility](K04.pdf#page=34)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`manuscript-tests`](repro/manuscript-tests/) · [Saved output](repro/receipts/manuscript-tests/)

## Scope

Conjecture 7.1 requires a single finite $`x`$ valid for all lengths. The remaining question is $`\sup_n x_n<\infty`$. A monotone sequence of finite numbers may diverge. Appendix H of Pauwels, Gisin and Renner concerns the relevant source.
