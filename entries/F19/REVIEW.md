# F19 / Mathematical review

Threshold tails for independent finite-field challenges

[Statement](F19.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Character support counting bounds the probability of success on a specified subset of independent coordinates. The exponential moment uses nonnegative coefficients. It supplies a tail bound rather than an exact optimal score.

For a prescribed subset of size $`s`$, summing the character bounds gives $`8^{-s}(1+7/\sqrt2)^s`$. The exponential moment uses only nonnegative coefficients for a nonnegative tilt. At $`q=1`$ take a limit of the tilt or use the all-win subset directly. The challenge bits must be fresh.

The subset estimate first sums over unused answers. Independent challenges are needed even though independent wins are unnecessary.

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

For arbitrary nonsignalling answers the conclusion fails. Draw the first answer string uniformly and set the second to the coordinatewise target minus the first. Both marginals are uniform for every question pair, yet every coordinate wins.

## Model and boundary checks

Every subset of successes has an exponential upper bound. Expanding the exponential moment uses nonnegative coefficients and needs no independence between wins. Opposite uniform answer masks would instead give perfect nonsignalling success.

## Additional checks

Independent field and bit strings are assigned to different players using local classical or quantum responses. Unrestricted nonsignalling responses can win every coordinate. Reusing a single bit also invalidates the independent challenge analysis.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C045 | example | Routine | Pass | [Replay](repro/receipts/example/f19.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Exact example

Enumerate the perfect nonsignalling response outside the local measurement model. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.
