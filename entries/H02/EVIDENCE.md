# CRY-01-H02 · Evidence and page map

The [reading copy](H02.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–4](H02.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [5–10](H02.pdf#page=5) | [085 · Sharp survival asymptotics and finite rational certificates](papers/leading-constants/main.pdf) | [TeX](papers/leading-constants/main.tex) |
| [11–12](H02.pdf#page=11) | [139 · Exact simulation with four stopping rules](papers/sequential-experiments/main.pdf) | [TeX](papers/sequential-experiments/main.tex) |
| [13–15](H02.pdf#page=13) | [077 · Private queries and saturated chains](papers/hidden-chains/main.pdf) | [TeX](papers/hidden-chains/main.tex) |

## Exact asymptotics and computable constants for hidden chains

[Statement and model](H02.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

Use the exact simulation paper for the experiment, the saturated-chain paper for the recursion and the leading-constants paper for its asymptotics.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Sharp survival asymptotics and finite rational certificates](papers/leading-constants/main.pdf) · [Source](papers/leading-constants/main.tex)

   [1 The rate and degree](H02.pdf#page=5) · [2 Eventual policies](H02.pdf#page=6) · [3 Extension to boundary priors](H02.pdf#page=6) · [4 A rational maximizing point](H02.pdf#page=7) · [5 Why an exact upper certificate is enumerable](H02.pdf#page=8) · [6 Why one finite matrix cannot represent all leading values](H02.pdf#page=10)

2. [Exact simulation with four stopping rules](papers/sequential-experiments/main.pdf) · [Source](papers/sequential-experiments/main.tex)

   [1 Setting and statement](H02.pdf#page=11) · [2 Inverting a finite classification experiment](H02.pdf#page=11) · [3 Unbounded ratios and repeated trials](H02.pdf#page=12)

3. [Private queries and saturated chains](papers/hidden-chains/main.pdf) · [Source](papers/hidden-chains/main.tex)

   [1 Model and value](H02.pdf#page=13) · [2 A finite recursion and its symmetric specialization](H02.pdf#page=14)

## Verification

[S025](proofs/three_port.py) · The [rational witness table](proofs/three-port.json) covers 368 games for two specified rate vectors. C061 certifies 236 of them. S025 covers the other 132 as well, using a final-call change in exactly one case.

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`asymptotic`](repro/asymptotic/) · [Saved output](repro/receipts/asymptotic/)

## Scope

The rational-coefficient and finite-computability conclusions concern rational backgrounds in this model. A finite description at each fixed prior does not give one finite payoff matrix valid simultaneously for all priors. C061 covers 236 of the 368 specified three-port games. A separate calculation here covers all 368, including the other 132. No classification over all background parameters follows.
