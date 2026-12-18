# CRY-01-K23 · Evidence and page map

The [reading copy](K23.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](K23.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–8](K23.pdf#page=3) | [112 · An exact agreement–leakage tradeoff under the complex phase test](papers/phase-frontier/main.pdf) | [TeX](papers/phase-frontier/main.tex) |
| [9–12](K23.pdf#page=9) | [060 · Five distinct posteriors are necessary and sufficient for the optimal phase-test tradeoff](papers/five-posteriors/main.pdf) | [TeX](papers/five-posteriors/main.tex) |
| [13–19](K23.pdf#page=13) | [027 · Complex phases as a test for conditional independence and a bound on classical secret-bit protocols](papers/complex-phases/main.pdf) | [TeX](papers/complex-phases/main.tex) |
| [20–25](K23.pdf#page=20) | [151 · The sharp small-leakage constant for the complex phase test](papers/small-leakage/main.pdf) | [TeX](papers/small-leakage/main.tex) |

## Five posteriors for optimal agreement

[Statement and model](K23.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [An exact agreement–leakage tradeoff under the complex phase test](papers/phase-frontier/main.pdf) · [Source](papers/phase-frontier/main.tex)

   [1 The tradeoff](K23.pdf#page=3) · [2 The source and a scalar inequality](K23.pdf#page=4) · [3 Three disks](K23.pdf#page=4) · [4 A variance identity and the active constraint](K23.pdf#page=5) · [5 A necessary condition on accepted output posteriors](K23.pdf#page=7)

2. [Five distinct posteriors are necessary and sufficient for the optimal phase-test tradeoff](papers/five-posteriors/main.pdf) · [Source](papers/five-posteriors/main.tex)

   [1 The cardinality problem](K23.pdf#page=9) · [2 Equality and posterior dispersion](K23.pdf#page=10) · [3 Minimality and strict separation](K23.pdf#page=11)

3. [Complex phases as a test for conditional independence and a bound on classical secret-bit protocols](papers/complex-phases/main.pdf) · [Source](papers/complex-phases/main.tex)

   [1 Tests and their scope](K23.pdf#page=13) · [2 The four-letter source](K23.pdf#page=14) · [3 Comparison with two converse principles](K23.pdf#page=16) · [4 An exact formula for two product matrices](K23.pdf#page=17) · [5 A one-copy limitation of the complex test](K23.pdf#page=18)

4. [The sharp small-leakage constant for the complex phase test](papers/small-leakage/main.pdf) · [Source](papers/small-leakage/main.tex)

   [1 The protocol inequality](K23.pdf#page=20) · [2 Six labels](K23.pdf#page=21) · [3 Uniform control over complex scores](K23.pdf#page=21) · [4 Exact attainment for all sufficiently small positive leakage](K23.pdf#page=23)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`posteriors`](repro/posteriors/) · [Saved output](repro/receipts/posteriors/)

## Scope

Count distinct conditional laws of the two outputs at a fixed accepted transcript. Five is the minimum. The result does not classify every attaining source. At zero leakage independent fair outputs give one posterior and zero correlation. At unit leakage constant equal outputs give one posterior and perfect agreement.
