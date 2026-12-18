# CRY-01-K15 · Evidence and page map

The [reading copy](K15.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](K15.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–7](K15.pdf#page=2) | [007 · All attainable parity posteriors and sharp confidence bounds under conditional class independence](papers/attainable-posteriors/main.pdf) | [TeX](papers/attainable-posteriors/main.tex) |
| [8–11](K15.pdf#page=8) | [040 · Sharp disclosure bounds under conditional independence of the two class words](papers/disclosure/main.pdf) | [TeX](papers/disclosure/main.tex) |

## Parity posteriors under conditional independence of all classes

[Statement and model](K15.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [All attainable parity posteriors and sharp confidence bounds under conditional class independence](papers/attainable-posteriors/main.pdf) · [Source](papers/attainable-posteriors/main.tex)

   [1 Precise problem and result](K15.pdf#page=2) · [2 Posterior representation and upper bound](K15.pdf#page=3) · [3 A finite thinning construction](K15.pdf#page=3) · [4 All attainable parity posteriors](K15.pdf#page=5) · [5 Every confidence threshold and disjoint constraints](K15.pdf#page=5) · [6 Sequential optimum](K15.pdf#page=6)

2. [Sharp disclosure bounds under conditional independence of the two class words](papers/disclosure/main.pdf) · [Source](papers/disclosure/main.tex)

   [1 Source and posteriors](K15.pdf#page=8) · [2 Certifying arbitrary class events](K15.pdf#page=9) · [3 Exact posterior moments of private signs](K15.pdf#page=10)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`manuscript-tests`](repro/manuscript-tests/) · [Saved output](repro/receipts/manuscript-tests/)

## Scope

Independence of complete class words implies independence of any specified pair of local functions of those classes. This implication does not extend to functions that use further letter information. The envelope here cannot upper bound general pair-dependent processing without that restriction.
