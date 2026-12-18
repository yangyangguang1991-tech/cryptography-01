# Q18 / Mathematical review

Exact scope of the quadratic comparison

[Statement](Q18.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The adjacent-layer squared norm is $`(K-s)(s+1)`$. A sign change of the comparison term between ten and twelve keys invalidates the intermediate estimate. A physical score requires an independent calculation.

Replacing contractions by spectral signs costs at most $`20\cdot10^{-5}`$ in the penalized comparison. Subtracting that from $`1/25`$ leaves $`199/5000`$. Verify the unpenalized slack separately. Failure of the stronger quadratic inequality is not a violation of the original score bound.

The reverse witness is a necessity test for a squared comparison. A change of sign in a relaxation need not change the physical value.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [177 · Weighted moment optima and the exact scope of a square comparison](papers/weighted-squares/main.pdf)

[TeX source](papers/weighted-squares/main.tex)

[Lines 81 to 106](papers/weighted-squares/main.tex#L81-L106)  
Expanding the h-weighted variance gives the first relaxation bound. In the supercritical case $`\lambda N`$ is the h-average of $`\lambda/(\lambda+2p_i)`$, exceeding one half. The rank-one G is semidefinite, and the added diagonal makes F definite.

[Lines 108 to 134](papers/weighted-squares/main.tex#L108-L134)  
The row identity reduces to $`X_a^2`$ plus a weighted sum of $`P_i`$. The inverse is taken at a positive shift. The two projections have equal trace and their cubic difference forces a positive eigenvalue. The constructed unit directions suppress only off-diagonal terms by t, producing t times l before normalization.

[Lines 136 to 146](papers/weighted-squares/main.tex#L136-L146)  
The two interpolation remainders have opposite signs. Taking the large-alphabet limit yields L(L-1). On the conjugate pair the s=2 test changes sign between even K=10 and 12. The incidence eigenvalue controls X-Q independently of the failed square comparison.

## [111 · A Sharp Anticommuting Tradeoff with a Classical Receiver and Exact Obstructions to a Stronger MoE Penalty](papers/penalty/main.pdf)

[TeX source](papers/penalty/main.tex)

[Lines 103 to 224](papers/penalty/main.tex#L103-L224)  
The auxiliary qubit factor may change with the label in the upper bound. Equality instead uses a single purification and a separate spectral sign for each key. Checking the derivative at radius one gives the branch threshold.

[Lines 226 to 241](papers/penalty/main.tex#L226-L241)  
The four-key example reduces to 2817 greater than 2809.

[Lines 243 to 363](papers/penalty/main.tex#L243-L363)  
Real-plus-imaginary row sums control complex moduli. The radical is rounded according to its coefficient sign. Replacing all ten contractions costs at most one five-thousandth in each comparison, less than both strict margins.

## Boundary of the claim

Invalidating this intermediate comparison alone does not disprove the original monogamy inequality. A physical counterexample to the game must compare its actual joint winning probability with the benchmark.

## Scope of the verification

The contraction replacement error must be deducted before declaring strictness. The available numerical margin dominates the stated loss.

## Model and boundary checks

A constant answer on one side witnesses the converse for the square comparison. A negative remainder for the conjugate family diagnoses that comparison alone. The physical score must be evaluated separately.

## Additional checks

For five keys the sign replacement changes the tested penalty by at most $`4\times5\times10^{-5}`$. The excess remains above 199/5000, while the strict slack in the unpenalized inequality survives separately.

### [weighted-squares](papers/weighted-squares/main.tex)

The active matrix G is an outer product. It may be singular. The bound $`\lambda N>1/2`$ forces each $`d_i`$ below one half, which gives strict definiteness of F through its diagonal increment. The interpolation remainder for f squared has the opposite sign to that for f.

### [penalty](papers/penalty/main.tex)

The rational radical bound is directed by the sign of its coefficient. Sign functional calculus preserves local dimension. The same norm perturbation acts on two different margins, which must each exceed 1/5000.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C183 | square | Routine | Pass | [Replay](repro/receipts/square/verify-square.py.txt) |
| C184 | penalty | Routine | Pass | [Replay](repro/receipts/penalty/verify-moe-penalty-obstruction.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
