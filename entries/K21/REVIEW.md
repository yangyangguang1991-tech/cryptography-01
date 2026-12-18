# K21 / Mathematical review

One-copy constants for complex phase tests

[Statement](K21.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Conjugation occurs on one side of the numerator only. The complex-valued test can annihilate the shared term. The dimension reduction here applies to one letter.

At $`x=\sqrt2`$ the two factors agree. The numerator conjugates the first score, while the flagwise product is unconjugated. Summing magnitudes before taking the conditional sum would erase precisely the cancellations used by the sharp example.

Place the conjugation on the first factor of the left expression. The low-noise exception has a simultaneous condition on both heavy slices.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [113 · The exact one-copy complex phase test for the four-letter source and extensions to nonproduct scores](papers/phase-test/main.pdf)

[TeX source](papers/phase-test/main.tex)

[Lines 88 to 157](papers/phase-test/main.tex#L88-L157)  
Scale both heavy slices before grouping the ten labels. The missing-letter expansion charges each private product once.

[Lines 159 to 204](papers/phase-test/main.tex#L159-L204)  
Reciprocal positive rescaling and a common sign preserve both products. The infimum includes zero factors. The remaining concave minimization needs realization only at the two endpoints.

[Lines 206 to 239](papers/phase-test/main.tex#L206-L239)  
Fixed witnesses to slice dependence survive linear combinations in the suffix. Below the transition the sign-reversed slices must also qualify.

[Lines 241 to 251](papers/phase-test/main.tex#L241-L251)  
The zero crossed products preclude the proposed overlap bound.

## [027 · Complex phases as a test for conditional independence and a bound on classical secret-bit protocols](papers/complex-phases/main.pdf)

[TeX source](papers/complex-phases/main.tex)

[Lines 68 to 126](papers/complex-phases/main.tex#L68-L126)  
The L1 functional is well defined even at a zero denominator. Transcript probabilities factor before normalization.

[Lines 129 to 183](papers/complex-phases/main.tex#L129-L183)  
The private cells supply independent disks by column. Negating both sets of heavy values preserves the shared sums.

[Lines 185 to 214](papers/complex-phases/main.tex#L185-L214)  
The less-noisy comparison needs all tilted priors. The operator bound uses positive semidefinite order on the Gram matrices.

[Lines 216 to 256](papers/complex-phases/main.tex#L216-L256)  
Uniform phase averaging extends the real norm estimate to complex inputs.

[Lines 259 to 298](papers/complex-phases/main.tex#L259-L298)  
The four-point cross ratio forces a strict gap above the amount lost by erasure.

## [151 · The sharp small-leakage constant for the complex phase test](papers/small-leakage/main.pdf)

[TeX source](papers/small-leakage/main.tex)

[Lines 62 to 140](papers/small-leakage/main.tex#L62-L140)  
Track the factor of two between bias and total variation. The six-label probabilities normalize and the subtracted terms leave a convex combination with the required center.

[Lines 142 to 200](papers/small-leakage/main.tex#L142-L200)  
The angular loss first forces the second modulus to diverge and then the first to vanish. Minimization in the second modulus gives the limiting constant.

[Lines 207 to 319](papers/small-leakage/main.tex#L207-L319)  
Removing the anticorrelated component requires a new triangle remainder. Near equality the phase sum and scale error are both controlled by the shared modulus. The quadratic term has positive net coefficient.

## Boundary of the claim

Erasing a specific pair of bits with probability scores $`F,G`$ implies the factor-one inequality for $`U=a+bF`$ and $`V=c+dG`$ with complex coefficients. At $`x=1`$ the choice $`U=V=(1,0,\mathrm i/\sqrt2,0)`$ has ratio $`\sqrt2`$, by cancellation on the shared labels. Its three noncollinear values preclude such an affine representation. The general sharp factor does not decide binary erasure. The multicopy result requires the stated restrictions on slices.

## Scope of the verification

Erasure implies a phase condition on complex affine scores of the specific two bits. Three noncollinear values saturate the unrestricted factor at $`x=1`$. The many-copy result needs the slice assumptions.

## Model and boundary checks

Cancellation of the two shared sums leaves three noncollinear scores, precluding a complex affine image of a single real probability. The many-copy comparison keeps the slice conditions at all but at most one site, also after the required sign change.

## Additional checks

The absolute value is applied after summation within each flag. The two sharp branches meet at x equal to the square root of two. The one-site extremal test does not supply tensorization on two unrestricted complex words.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C104 | phase | Routine | Pass | [Replay](repro/receipts/phase/check.py.txt) |
| C105 | sharpness | Routine | Pass | [Replay](repro/receipts/sharpness/check.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
