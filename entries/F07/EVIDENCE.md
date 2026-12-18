# CRY-01-F07 · Evidence and page map

The [reading copy](F07.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](F07.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–6](F07.pdf#page=3) | [028 · Joint dependence on simulation and decision errors](papers/confidence-costs/main.pdf) | [TeX](papers/confidence-costs/main.tex) |
| [7–9](F07.pdf#page=7) | [130 · Compiling a bounded sampling verifier by private reference tables](papers/reference-tables/main.pdf) | [TeX](papers/reference-tables/main.tex) |
| [10–21](F07.pdf#page=10) | [134 · Separate sample budgets for honest verification and malicious-verifier simulation of statistical distance](papers/sample-budgets/main.pdf) | [TeX](papers/sample-budgets/main.tex) |
| [22–28](F07.pdf#page=22) | [115 · Polynomial communication for private verification of distribution farness with entangled soundness](papers/polynomial-table/main.pdf) | [TeX](papers/polynomial-table/main.tex) |

## Joint costs of near-zero privacy error and correctness

[Statement and model](F07.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

Read the confidence bounds with the reference-table construction and the polynomial table. The former tracks sample caps, the latter two justify the constructions. The finite scripts exercise identities and examples.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Joint dependence on simulation and decision errors](papers/confidence-costs/main.pdf) · [Source](papers/confidence-costs/main.tex)

   [1 Model and upper bounds](F07.pdf#page=3) · [2 A common lower bound and repair of the sample marginal](F07.pdf#page=4) · [3 Turning simulation into ordinary testing](F07.pdf#page=4) · [4 Flat lower bound](F07.pdf#page=5)

2. [Compiling a bounded sampling verifier by private reference tables](papers/reference-tables/main.pdf) · [Source](papers/reference-tables/main.tex)

   [1 Promise and resources](F07.pdf#page=7) · [2 Reference table predicate](F07.pdf#page=7) · [3 Five virtual records](F07.pdf#page=8) · [4 Two real isolated provers](F07.pdf#page=8) · [5 Exact simulation under arbitrary scheduling](F07.pdf#page=9)

3. [Separate sample budgets for honest verification and malicious-verifier simulation of statistical distance](papers/sample-budgets/main.pdf) · [Source](papers/sample-budgets/main.tex)

   [1 Model and tradeoff](F07.pdf#page=10) · [2 From protocols to a four-stream experiment and back](F07.pdf#page=11) · [3 Upper bounds](F07.pdf#page=13) · [4 Converse by product experiments](F07.pdf#page=17) · [5 Scope and checks](F07.pdf#page=20)

4. [Polynomial communication for private verification of distribution farness with entangled soundness](papers/polynomial-table/main.pdf) · [Source](papers/polynomial-table/main.tex)

   [1 Statement and conventions](F07.pdf#page=22) · [2 Samples and a masked comparison](F07.pdf#page=22) · [3 An encoding of a secret threshold](F07.pdf#page=23) · [4 Messages and honest simulation](F07.pdf#page=24) · [5 Soundness with entangled provers](F07.pdf#page=25) · [6 Resources and scope](F07.pdf#page=27)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`tables`](repro/tables/) · [Saved output](repro/receipts/tables/)
- [`confidence`](repro/confidence/) · [Saved output](repro/receipts/confidence/)
- [`budgets`](repro/budgets/) · [Saved output](repro/receipts/budgets/)
- [`manuscript-tests`](repro/manuscript-tests/) · [Saved output](repro/receipts/manuscript-tests/)

## Scope

The result counts the larger of the verifier and simulator worst-case sample caps. The proof fixes the two distance thresholds and an upper bound below one half on the correctness error. Time and communication can increase.
