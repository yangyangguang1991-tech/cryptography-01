# Q30 / Mathematical review

Error tolerance for repeated anticommuting measurements

[Statement](Q30.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

For distinct anticommuting questions the sandwich identity yields a factor of one half. The generating function uses nonnegative tilt. At the all-win threshold no independence of the win indicators is required.

The subset estimate is used for every order in the exponential expansion. A nonnegative tilt ensures that multiplying each bound preserves direction, even when coordinate wins are dependent. At $`q=1`$ the bound reduces to $`v^n`$. The prior monogamy and subset results are credited separately.

The exponential expansion has nonnegative coefficients for the upper tail. The subset bound needs no independence of the win indicators.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [157 · Subset bounds and upper tails for two parallel tests](papers/subset-tails/main.pdf)

[TeX source](papers/subset-tails/main.tex)

[Lines 81 to 87](papers/subset-tails/main.tex#L81-L87)  
Only nonnegative subset coefficients are used. The endpoint q=1 follows by a limit.

[Lines 89 to 96](papers/subset-tails/main.tex#L89-L96)  
Dilations can use a common initial ancilla. Enlarging to one-sided tests on opposite receivers allows a block norm calculation even for incompatible local answers. The row sum counts question words by Hamming distance.

[Lines 98 to 106](papers/subset-tails/main.tex#L98-L106)  
Conditional averaging factors by independence of the two input words. A nonzero character gives one fair bit. Vector-valued Parseval gives 2 to the negative half active weight, with seven choices per active coordinate.

## Boundary of the claim

This corollary allows errors in the answers. The referee uses ideal projective measurements, with independent uniform questions independent of the initial state. Receivers may make joint measurements over the entire question string and the initial state may correlate registers. The tail parameter is not a claimed exact one-shot value.

## Scope of the verification

The ideal projective measurements use independent questions independent of the initial state. The errors counted are incorrect guesses. The exponential expansion does not assume independent wins.

## Model and boundary checks

Equal questions give a factor at most one and opposite signs can make it zero. Nonnegative exponential coefficients permit dependent successes. The endpoint follows by a limit. The error model concerns answers with ideal measurements.

## Additional checks

Expand the product of 1 plus $`(\exp(t)-1)`$ times each win indicator. Positive coefficients allow the subset bound at every order with no independence of wins. The limiting optimization at $`q=1`$ gives $`v^n`$.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C207 | example | Routine | Pass | [Replay](repro/receipts/example/q30.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
