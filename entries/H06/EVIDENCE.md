# CRY-01-H06 · Evidence and page map

The [reading copy](H06.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](H06.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–7](H06.pdf#page=2) | [085 · Sharp survival asymptotics and finite rational certificates](papers/leading-constants/main.pdf) | [TeX](papers/leading-constants/main.tex) |
| [8–9](H06.pdf#page=8) | [139 · Exact simulation with four stopping rules](papers/sequential-experiments/main.pdf) | [TeX](papers/sequential-experiments/main.tex) |
| [10–12](H06.pdf#page=10) | [077 · Private queries and saturated chains](papers/hidden-chains/main.pdf) | [TeX](papers/hidden-chains/main.tex) |

## Layered sets, local balance and adaptive recursion

[Statement and model](H06.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

Read the chain recursion before the rational constant argument. The latter specifies how to compute the leading term from the finite instance.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Sharp survival asymptotics and finite rational certificates](papers/leading-constants/main.pdf) · [Source](papers/leading-constants/main.tex)

   [1 The rate and degree](H06.pdf#page=2) · [2 Eventual policies](H06.pdf#page=3) · [3 Extension to boundary priors](H06.pdf#page=3) · [4 A rational maximizing point](H06.pdf#page=4) · [5 Why an exact upper certificate is enumerable](H06.pdf#page=5) · [6 Why one finite matrix cannot represent all leading values](H06.pdf#page=7)

2. [Exact simulation with four stopping rules](papers/sequential-experiments/main.pdf) · [Source](papers/sequential-experiments/main.tex)

   [1 Setting and statement](H06.pdf#page=8) · [2 Inverting a finite classification experiment](H06.pdf#page=8) · [3 Unbounded ratios and repeated trials](H06.pdf#page=9)

3. [Private queries and saturated chains](papers/hidden-chains/main.pdf) · [Source](papers/hidden-chains/main.tex)

   [1 Model and value](H06.pdf#page=10) · [2 A finite recursion and its symmetric specialization](H06.pdf#page=11)

## Verification

[S035](proofs/example.py) · Compute every row and column response in the five-port game. Verify the matching value one half and the obstruction to simultaneous retention two fifths at ports one and four. This finite example tests the stated boundary and has no force beyond it.

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`chains`](repro/chains/) · [Saved output](repro/receipts/chains/)
- [`asymptotic`](repro/asymptotic/) · [Saved output](repro/receipts/asymptotic/)

## Scope

Local balance suffices for the displayed formula. Without it, a different scalar recursion can still exist. For a five-port root with children $`\{1,2\}`$, $`\{1,3\}`$ and $`\{4,5\}`$ the retention probabilities at ports one and four sum to one and cannot both equal $`2/5`$. Uniformly choosing between these two ports nevertheless gives survival probability $`1/2`$ conditional on a zero at the root, as proved in the accompanying chain analysis. The scalar balance hypothesis includes equal cardinalities within each level. Equal port marginals alone do not give this condition.
