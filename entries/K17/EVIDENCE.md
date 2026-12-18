# CRY-01-K17 · Evidence and page map

The [reading copy](K17.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](K17.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–7](K17.pdf#page=3) | [152 · A uniform obstruction to smooth dual witnesses for the four-letter source at all blocklengths](papers/smooth-witnesses/main.pdf) | [TeX](papers/smooth-witnesses/main.tex) |
| [8–13](K17.pdf#page=8) | [073 · Sharp leading exponent for a necessary polynomial test and the size of the supports it forces](papers/growth/main.pdf) | [TeX](papers/growth/main.tex) |
| [14–19](K17.pdf#page=14) | [034 · Where must a dual witness degenerate? Threshold intervals and exponential blocklength bounds for the four-letter source](papers/degeneration/main.pdf) | [TeX](papers/degeneration/main.tex) |
| [20–22](K17.pdf#page=20) | [128 · A limit of the noisy-revelation recurrence for the four-letter source](papers/recurrence/main.pdf) | [TeX](papers/recurrence/main.tex) |

## Smooth duality, required degree and support

[Statement and model](K17.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [A uniform obstruction to smooth dual witnesses for the four-letter source at all blocklengths](papers/smooth-witnesses/main.pdf) · [Source](papers/smooth-witnesses/main.tex)

   Conditional product structure · A perturbation and the interaction estimate · A quantitative descent for the dual score · Consequences and scope

2. [Sharp leading exponent for a necessary polynomial test and the size of the supports it forces](papers/growth/main.pdf) · [Source](papers/growth/main.tex)

   [1 Setup and statements](K17.pdf#page=8) · [2 A variable step and a delayed comparison](K17.pdf#page=9) · [3 Counting actual supports](K17.pdf#page=10) · [4 A matching leading exponent for the polynomial test](K17.pdf#page=11)

3. [Where must a dual witness degenerate? Threshold intervals and exponential blocklength bounds for the four-letter source](papers/degeneration/main.pdf) · [Source](papers/degeneration/main.tex)

   [1 Problem and statement](K17.pdf#page=14) · [2 A noisy refinement of the mask](K17.pdf#page=15) · [3 A finite difference controls the residual](K17.pdf#page=16) · [4 Localisation on observed threshold intervals](K17.pdf#page=16) · [5 A limitation of bounds using only second moments](K17.pdf#page=18)

4. [A limit of the noisy-revelation recurrence for the four-letter source](papers/recurrence/main.pdf) · [Source](papers/recurrence/main.tex)

   All revelation parameters · Realisation by light-letter signs

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`growth`](repro/growth/) · [Saved output](repro/receipts/growth/)
- [`barrier`](repro/barrier/) · [Saved output](repro/receipts/barrier/)
- [`manuscript-tests`](repro/manuscript-tests/) · [Saved output](repro/receipts/manuscript-tests/)

## Scope

This only constrains the specified regular dual class. Passing the necessary hidden-symbol test does not imply positive intrinsic information. Some passing examples admit exact erasure. The eight-label residual violates the finite-difference bound required in the four-letter model.
