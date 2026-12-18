# CRY-01-K21 · Evidence and page map

The [reading copy](K21.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](K21.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–7](K21.pdf#page=3) | [113 · The exact one-copy complex phase test for the four-letter source and extensions to nonproduct scores](papers/phase-test/main.pdf) | [TeX](papers/phase-test/main.tex) |
| [8–14](K21.pdf#page=8) | [027 · Complex phases as a test for conditional independence and a bound on classical secret-bit protocols](papers/complex-phases/main.pdf) | [TeX](papers/complex-phases/main.tex) |
| [15–20](K21.pdf#page=15) | [151 · The sharp small-leakage constant for the complex phase test](papers/small-leakage/main.pdf) | [TeX](papers/small-leakage/main.tex) |

## One-copy constants for complex phase tests

[Statement and model](K21.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [The exact one-copy complex phase test for the four-letter source and extensions to nonproduct scores](papers/phase-test/main.pdf) · [Source](papers/phase-test/main.tex)

   [1 Model and statements](K21.pdf#page=3) · [2 An extension by one letter](K21.pdf#page=4) · [3 Normalization, tensor induction and sharpness](K21.pdf#page=6) · [4 Scope and unsuccessful extensions](K21.pdf#page=7)

2. [Complex phases as a test for conditional independence and a bound on classical secret-bit protocols](papers/complex-phases/main.pdf) · [Source](papers/complex-phases/main.tex)

   [1 Tests and their scope](K21.pdf#page=8) · [2 The four-letter source](K21.pdf#page=9) · [3 Comparison with two converse principles](K21.pdf#page=11) · [4 An exact formula for two product matrices](K21.pdf#page=12) · [5 A one-copy limitation of the complex test](K21.pdf#page=13)

3. [The sharp small-leakage constant for the complex phase test](papers/small-leakage/main.pdf) · [Source](papers/small-leakage/main.tex)

   [1 The protocol inequality](K21.pdf#page=15) · [2 Six labels](K21.pdf#page=16) · [3 Uniform control over complex scores](K21.pdf#page=16) · [4 Exact attainment for all sufficiently small positive leakage](K21.pdf#page=18)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`phase`](repro/phase/) · [Saved output](repro/receipts/phase/)
- [`sharpness`](repro/sharpness/) · [Saved output](repro/receipts/sharpness/)

## Scope

Erasing a specific pair of bits with probability scores $`F,G`$ implies the factor-one inequality for $`U=a+bF`$ and $`V=c+dG`$ with complex coefficients. At $`x=1`$ the choice $`U=V=(1,0,\mathrm i/\sqrt2,0)`$ has ratio $`\sqrt2`$, by cancellation on the shared labels. Its three noncollinear values preclude such an affine representation. The general sharp factor does not decide binary erasure. The multicopy result requires the stated restrictions on slices.
