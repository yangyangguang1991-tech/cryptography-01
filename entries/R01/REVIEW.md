# R01 / Mathematical review

One-way key thresholds for four-letter and Latin-square sources

[Statement](R01.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The one-way positivity threshold $`x=1/3`$ corresponds to $`t=1/4`$. Marginal channel simulation starts at $`x=1/2`$. In the four-letter normalization divide these two values of $`x`$ by eight.

In bits the coefficient of $`u^2`$ is $`(1-t)(1-4t)/(2\ln 2)`$. Its numerator determines the sign. The value $`t=1/4`$ becomes $`x=1/3`$ and $`a=1/24`$ for the four-letter table. The channel simulation threshold $`x=1/2`$ gives $`a=1/16`$. Signs of the expansion alone do not establish the endpoint converse.

For a bit-valued expansion the quadratic coefficient includes division by twice the natural logarithm of two. The numerator still controls the sign.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [084 · Latin-square sources, information and communication](papers/latin-sources/main.pdf)

[TeX source](papers/latin-sources/main.tex)

[Lines 82 to 113](papers/latin-sources/main.tex#L82-L113)  
The flagged Eve marginal is affine in information as t varies. The receiver information is convex. Recomputed the constraint E w=-1 and the square-completion residual at t=1/4. The resulting less-noisy comparison tensorizes under one-way messages only.

[Lines 115 to 131](papers/latin-sources/main.tex#L115-L131)  
The class entropy correction is e b(z/e)-2b(z), and the pooled mixed cells exhaust equality without changing the posterior law on the two pure blocks.

[Lines 133 to 138](papers/latin-sources/main.tex#L133-L138)  
Normality gives the lift counts and makes the public random coset offset recoverable from the degraded record.

[Lines 140 to 154](papers/latin-sources/main.tex#L140-L154)  
Transcript rectangles condition both independent local coins correctly. The leakage term comes only from the sender increments in the chain rule. A zero diagonal contribution alone is insufficient for zero intrinsic information.

## Boundary of the claim

For four letters the interval $`1/24\le a<\sqrt2/8`$ has zero one-way rate but positive two-way rate using the external two-symbol witness in Appendix H of Pauwels, Gisin and Renner. Simulation requires more noise than vanishing one-way rate.

## Scope of the verification

Verify the endpoint quadratic form before interpolating. The interpolation uses an independent flag available to Eve.

## Model and boundary checks

The weak auxiliary construction gives an achievable second-order coefficient. Distinguish the strict one-way positivity region below one third from the channel simulation regime starting at one half.

## Additional checks

The weak-signal coefficient in bits is (1−t)(1−4t)/(2 ln 2). Its numerator determines the lower threshold. The less-noisy endpoint uses a nonnegative square and interpolation only up to the simulation endpoint. Inverting t gives distinct x thresholds.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C209 | latin | Routine | Pass | [Replay](repro/receipts/latin/verify-entropy.py.txt) |
| C210 | latin | Routine | Pass | [Replay](repro/receipts/latin/verify-latin.py.txt) |
| C211 | oneway | Routine | Pass | [Replay](repro/receipts/oneway/verify-oneway.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Finite scope check

Run `python -I -B proofs/scope.py` in this entry folder. The [calculation](proofs/scope.py) uses only the Python standard library. Compare its output with the [reference values](proofs/scope.json). This check illustrates a condition in the argument. The claim and proof are in the local papers.
