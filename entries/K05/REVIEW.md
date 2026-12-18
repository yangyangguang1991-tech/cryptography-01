# K05 / Mathematical review

A uniform necessary lower bound for randomized bits on both sides

[Statement](K05.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The certificate has 18 rays and 153 unordered pairs. Strict feasibility at the endpoint and the direction of the two rational comparisons matter for the lower bound. Padding transfers this particular witness.

A strict deficit at the lower decimal endpoint is necessary to exclude equality. A nearby witness at a larger value may concern a single rule. If a padded rule were erasable, averaging the unused independent labels would provide a one-site channel with the same property.

For the four-letter model a nearby feasible allocation for a particular pair supplies no universal upper bound.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [173 · Exact linear feasibility for equal bit rules and an unrestricted lower bound on the noise threshold](papers/unrestricted-tests/main.pdf)

[TeX source](papers/unrestricted-tests/main.tex)

[Lines 83 to 128](papers/unrestricted-tests/main.tex#L83-L128)  
Evaluating at the midpoint of the two means subtracts a nonnegative square. Symmetrizing transpose orbits is needed in the converse to turn the quadratic minimum into a covariance. At a zero cost parameter the corresponding supply covers no demand.

[Lines 131 to 196](papers/unrestricted-tests/main.tex#L131-L196)  
Multiplication by the larger price ratio covers both shared labels even when a private quadratic has negative value. The affine-ratio endpoints and the limit at infinity cover every dual slope. The upper allocation is specific to this symmetric pair.

## [114 · A monotone polynomial dual for two stochastic bits and an asymmetric obstruction for the four-letter source](papers/polynomial-dual/main.pdf)

[TeX source](papers/polynomial-dual/main.tex)

[Lines 91 to 155](papers/polynomial-dual/main.tex#L91-L155)  
Nonpositive-covariance posteriors suffice after adding a positive multiple of the total table to each group. A strictly separated compact set has a uniform covariance margin. Mixing between two incompatible target bounds gives a posterior with the forbidden mean. Strict growth survives rational approximation of Bernstein coefficients.

[Lines 159 to 217](papers/polynomial-dual/main.tex#L159-L217)  
At a fixed first mean the covariance is linear, so the minimum on the normalized price cone needs at most two rays.

[Lines 219 to 304](papers/polynomial-dual/main.tex#L219-L304)  
Eighteen rays give 153 pairs. Strict positivity forces strict negativity of the price on every erasing output. The upper allocation rescales only the second shared demand. Ignored copies can be averaged away in both directions.

## Boundary of the claim

The decimal $`1.0434299580`$ is a sufficient point for the specific rule, not an upper bound on the universal threshold. The proof supplies directed comparisons and separates the earlier same-rule transport estimate.

## Scope of the verification

Only the negative mixed terms require strict discriminant comparisons. The finite ray enumeration gives the reported bounds for the specified cone.

## Model and boundary checks

The ray comparison uses all 153 unordered pairs of the 18 rays, including the negative cross terms. Ignoring extra coordinates carries the lower bound to every length. The upper calculation retains its specified block size.

## Additional checks

The strict deficit must be evaluated at the lower decimal endpoint. The nearby sufficient value pertains to a single rule. A channel for a padded rule would average over unused independent symbols and contradict the one-letter certificate.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C076 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/polynomial-dual.cjs.txt) |
| C077 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/unrestricted-tests.cjs.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
