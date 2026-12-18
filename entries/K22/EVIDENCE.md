# CRY-01-K22 · Evidence and page map

The [reading copy](K22.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](K22.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–8](K22.pdf#page=2) | [027 · Complex phases as a test for conditional independence and a bound on classical secret-bit protocols](papers/complex-phases/main.pdf) | [TeX](papers/complex-phases/main.tex) |
| [9–14](K22.pdf#page=9) | [151 · The sharp small-leakage constant for the complex phase test](papers/small-leakage/main.pdf) | [TeX](papers/small-leakage/main.tex) |
| [15–20](K22.pdf#page=15) | [112 · An exact agreement–leakage tradeoff under the complex phase test](papers/phase-frontier/main.pdf) | [TeX](papers/phase-frontier/main.tex) |
| [21–25](K22.pdf#page=21) | [113 · The exact one-copy complex phase test for the four-letter source and extensions to nonproduct scores](papers/phase-test/main.pdf) | [TeX](papers/phase-test/main.tex) |

## Agreement and leakage under complex phase tests

[Statement and model](K22.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Complex phases as a test for conditional independence and a bound on classical secret-bit protocols](papers/complex-phases/main.pdf) · [Source](papers/complex-phases/main.tex)

   [1 Tests and their scope](K22.pdf#page=2) · [2 The four-letter source](K22.pdf#page=3) · [3 Comparison with two converse principles](K22.pdf#page=5) · [4 An exact formula for two product matrices](K22.pdf#page=6) · [5 A one-copy limitation of the complex test](K22.pdf#page=7)

2. [The sharp small-leakage constant for the complex phase test](papers/small-leakage/main.pdf) · [Source](papers/small-leakage/main.tex)

   [1 The protocol inequality](K22.pdf#page=9) · [2 Six labels](K22.pdf#page=10) · [3 Uniform control over complex scores](K22.pdf#page=10) · [4 Exact attainment for all sufficiently small positive leakage](K22.pdf#page=12)

3. [An exact agreement–leakage tradeoff under the complex phase test](papers/phase-frontier/main.pdf) · [Source](papers/phase-frontier/main.tex)

   [1 The tradeoff](K22.pdf#page=15) · [2 The source and a scalar inequality](K22.pdf#page=16) · [3 Three disks](K22.pdf#page=16) · [4 A variance identity and the active constraint](K22.pdf#page=17) · [5 A necessary condition on accepted output posteriors](K22.pdf#page=19)

4. [The exact one-copy complex phase test for the four-letter source and extensions to nonproduct scores](papers/phase-test/main.pdf) · [Source](papers/phase-test/main.tex)

   [1 Model and statements](K22.pdf#page=21) · [2 An extension by one letter](K22.pdf#page=22) · [3 Normalization, tensor induction and sharpness](K22.pdf#page=24) · [4 Scope and unsuccessful extensions](K22.pdf#page=25)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`frontier`](repro/frontier/) · [Saved output](repro/receipts/frontier/)
- [`sharpness`](repro/sharpness/) · [Saved output](repro/receipts/sharpness/)

## Scope

The optimization permits public discussion and postselection. A particular fixed four-letter source need not attain the envelope. An extra secret fair sign shared in advance would give $`R=1`$ at $`d=0`$ even on a constant source.
