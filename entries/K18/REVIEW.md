# K18 / Mathematical review

Approximation error with a common channel

[Statement](K18.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

A single channel is chosen before the two scoring functions. Unconditional variances normalize the covariance. For binary outputs total variation from independence is twice the absolute conditional covariance at a fixed record.

The common channel is selected before the scores. Padding the one-site example gives lower bounds at all lengths, whereas the product construction supplies upper bounds simultaneously. Dividing by standard deviations requires nonconstant scores. The total variation comparison has no such denominator.

The normalized covariance bounds apply to four letters and nonconstant rules. The denominator uses unconditional standard deviations.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [170 · Uniform approximate erasure by a single channel for every binary rule on the four-letter source](papers/uniform-approximation/main.pdf)

[TeX source](papers/uniform-approximation/main.tex)

[Lines 55 to 138](papers/uniform-approximation/main.tex#L55-L138)  
In the active branch the independent coin separates the two residual basis directions. The difference of tensor powers has no constant entry. Every nonconstant diagonal is at most r/4 even with multiple heavy factors. The indicated deterministic function attains the bound for this channel.

[Lines 140 to 152](papers/uniform-approximation/main.tex#L140-L152)  
Rank-one approximation on the two diagonal blocks loses at least the sum of their smaller singular values. Taking expectations before choosing a cell gives a single pair of functions against each common channel.

## Boundary of the claim

The metrics measure approximate independence using a fixed processing. They are distinct from the rank-one decomposition loss $`C_n`$. A decaying upper bound at increasing noise does not give an exact zero at finite noise. The normalized covariance bounds apply to four letters and nonconstant rules. The denominator uses unconditional standard deviations.

## Scope of the verification

The processing channel is fixed before the functions are selected. Reversing the quantifiers would change the matrix optimization.

## Model and boundary checks

The covariance expansion omits the empty coordinate set. Normalize with unconditional variances. A constant function is allowed in the unnormalized expression but would give a zero denominator in the normalized ratio.

## Additional checks

For the lower order a single active-coordinate obstruction survives padding. For the upper order the product processing must be fixed before selecting the two scores. The uniform error estimate does not force exact independence.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C084 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/uniform-approximation.cjs.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
