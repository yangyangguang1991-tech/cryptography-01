# CRY-01-Q05 · Evidence and page map

The [reading copy](Q05.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](Q05.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–4](Q05.pdf#page=3) | [172 · A finite certificate for the uniform spectral bound](papers/uniform-transfer/main.pdf) | [TeX](papers/uniform-transfer/main.tex) |
| [5–8](Q05.pdf#page=5) | [056 · Finite-key and nonuniform bounds for anticommuting encodings by interpolation of moment certificates](papers/finite-priors/main.pdf) | [TeX](papers/finite-priors/main.tex) |
| [9–14](Q05.pdf#page=9) | [026 · Two complementary sources give a joint guessing probability of 17/32 for Clifford encryption](papers/complementary-labels/main.pdf) | [TeX](papers/complementary-labels/main.tex) |
| [15–18](Q05.pdf#page=15) | [127 · An explicit counterexample to the anticommuting monogamy bound](papers/rational-reflections/main.pdf) | [TeX](papers/rational-reflections/main.tex) |

## Limiting values in general dimension and finite priors

[Statement and model](Q05.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

Use the uniform transfer for the sharpened cutoff, complementary labels for the lower bound and finite priors for the nonuniform result. These three arguments have different hypotheses.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [A finite certificate for the uniform spectral bound](papers/uniform-transfer/main.pdf) · [Source](papers/uniform-transfer/main.tex)

   [1 Reduction to a single eigenvalue](Q05.pdf#page=3) · [2 Exact finite coefficients](Q05.pdf#page=3) · [3 Exact arithmetic witness](Q05.pdf#page=4)

2. [Finite-key and nonuniform bounds for anticommuting encodings by interpolation of moment certificates](papers/finite-priors/main.pdf) · [Source](papers/finite-priors/main.tex)

   [1 Statement](Q05.pdf#page=5) · [2 An affine family of Gram matrices](Q05.pdf#page=5) · [3 Finite verification and mixtures](Q05.pdf#page=7)

3. [Two complementary sources give a joint guessing probability of 17/32 for Clifford encryption](papers/complementary-labels/main.pdf) · [Source](papers/complementary-labels/main.tex)

   [1 Statement](Q05.pdf#page=9) · [2 A small guessing problem](Q05.pdf#page=10) · [3 Many peripheral systems](Q05.pdf#page=11) · [4 A stronger finite-size estimate](Q05.pdf#page=12) · [5 Legal channel and operator witness](Q05.pdf#page=13)

4. [An explicit counterexample to the anticommuting monogamy bound](papers/rational-reflections/main.pdf) · [Source](papers/rational-reflections/main.tex)

   [1 Statement and encoding](Q05.pdf#page=15) · [2 The label test](Q05.pdf#page=15) · [3 Two rational reflections](Q05.pdf#page=16) · [4 A short finite correction](Q05.pdf#page=17)

## Verification

[S038](proofs/flag.py) · Check the five-key flag example on twenty conditional states and ten averages.

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations. Add `--deep` to include the extended reconstructions.

- [`analytic-limit`](repro/analytic-limit/) · [Saved output](repro/receipts/analytic-limit/)
- [`uniform`](repro/uniform/) · [Saved output](repro/receipts/uniform/)
- [`priors`](repro/priors/) · [Saved output](repro/receipts/priors/)
- [`reflection`](repro/reflection/) · [Saved output](repro/receipts/reflection/)
- [`basis`](repro/basis/) · [Saved output](repro/receipts/basis/)
- [`orbit-upper`](repro/orbit-upper/) · [Saved output](repro/receipts/orbit-upper/)

## Scope

The limit is bounded, with no claim of attaining either upper estimate. The nonuniform statement alone gives the weaker limiting constant for diffuse priors. The transfer script and the originating dual are separate from the physical construction. The classical-flag extension requires conditional fairness and the original ciphertext at each supported key, sign and flag.
