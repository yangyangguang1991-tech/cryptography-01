# R03 / Mathematical review

A covariance criterion for positive two-way key rates

[Statement](R03.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

If the crossed ratio vanishes, strict overlap gives a nonempty common support. Already one paired block has a positive sum of pointwise minima. The general tilted-law estimate also permits zero variance.

All covariances, conditional expectations and variances in the sign test use the law conditioned on the same positive rectangle. A strict gap survives the second-order tilt. For a zero crossed ratio, strict overlap gives common support. The sum of pointwise minima is positive already for one paired block. This result reformulates the cited finite-block criterion.

The rectangle is common to both sides and the logarithm in the exponent calculation is natural. Failure at small blocklength is inconclusive.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [118 · From positive rate to finite rectangles](papers/positive-rectangles/main.pdf)

[TeX source](papers/positive-rectangles/main.tex)

[Lines 84 to 105](papers/positive-rectangles/main.tex#L84-L105)  
Gohari, Gunlu and Kramer, Theorem 4(ii), uses disjoint sets and the strict Renyi comparison. Randomized weights are implemented locally with an explicit rejection symbol. Taylor expansion cancels the two first-order terms and leaves half the displayed gap.

[Lines 107 to 116](papers/positive-rectangles/main.tex#L107-L116)  
Pairing orders makes the tilted log ratio centered. Chebyshev gives the needed subexponential loss, also at variance zero.

[Lines 118 to 125](papers/positive-rectangles/main.tex#L118-L125)  
Public replacement at a higher cross weight has no added conditional information because its ordered mixed cell is already identified by Eve. Both filters at the critical point preserve positivity, not the numerical rate. Specified the correct heavy label for a Latin square with arbitrary indexing.

Further derivation in this text  
[Line 125](papers/positive-rectangles/main.tex#L125)

## Boundary of the claim

The blocklength is existential. A finite negative search cannot decide zero rate in general. For a fixed rational rectangle the real-score test is a rational symmetric-matrix sign test.

## Scope of the verification

This is a covariance formulation of the rectangle criterion of Gohari, Günlü and Kramer. The reverse implication can increase the blocklength.

## Model and boundary checks

The reverse tilt starts with a strict overlap inequality. Pairing the two orders centers the tilted log ratio. If its variance is zero the concentration step is immediate, but the strict inequality is still required.

## Additional checks

For exponential filters the coefficient of order two is half the covariance gap. Pairing blocks produces a symmetric tilted law with zero mean log ratio. The resulting subexponential loss still beats every strictly smaller crossed ratio, including zero.

### [positive-rectangles](papers/positive-rectangles/main.tex)

Checked the necessity bound by replacing total mass by matched mass in the negative term. The two opposite matched laws give a symmetric tilted likelihood ratio on their common support. A zero variance causes no extra loss in the concentration step. The strict overlap inequality remains necessary, including when the crossed mass vanishes.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C212 | tangent | Routine | Pass | [Replay](repro/receipts/tangent/tangent-checks.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
