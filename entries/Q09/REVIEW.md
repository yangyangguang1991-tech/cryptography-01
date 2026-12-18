# Q09 / Mathematical review

Arbitrary-rank Clifford directions on one side

[Statement](Q09.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The block decomposition must work simultaneously for every key. In the weighted version the active keys in a block have equal weights. An approximation by full-rank blocks can give only a supremum without a compactness argument.

One joint block decomposition must apply to every receiver reflection. Diagonalization in different bases for each key would not justify the reduction. A constant block contributes a scalar term. The lower strategy belongs to the class even when the allowed Clifford rank grows.

A common decomposition must work across questions. Full rank gives an approximating sequence without guaranteeing attainment.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [016 · An exact monogamy bound for arbitrary Clifford directions at one receiver](papers/clifford-directions/main.pdf)

[TeX source](papers/clifford-directions/main.tex)

[Lines 64 to 151](papers/clifford-directions/main.tex#L64-L151)  
Removing constant labels changes the squared external field. The scalar sector test follows after bounding the noncommuting residual from above.

[Lines 154 to 216](papers/clifford-directions/main.tex#L154-L216)  
The lower bound on the signed third moment uses all negative cross terms. The resolvent estimate requires strict impurity.

[Lines 218 to 285](papers/clifford-directions/main.tex#L218-L285)  
Both Hermite majorants use the same two nodes. Divide by squared tail radius only after separating purity. In the integer test the upper bound for c uses the lower endpoint of p.

[Lines 296 to 380](papers/clifford-directions/main.tex#L296-L380)  
The weighted extension uses common active probabilities. The separate noncommuting criterion replaces the unsymmetrized product by its anticommutator.

Further derivation in this text  
[Line 61](papers/clifford-directions/main.tex#L61) · [Line 293](papers/clifford-directions/main.tex#L293) · [Line 320](papers/clifford-directions/main.tex#L320)

## [006 · An exact bound for every Clifford rank for sufficiently many questions](papers/arbitrary-rank/main.pdf)

[TeX source](papers/arbitrary-rank/main.tex)

[Lines 64 to 113](papers/arbitrary-rank/main.tex#L64-L113)  
The inverse trial follows from conjugation by the opposite receiver term. In the congruence the sign of the square of P is negative.

[Lines 115 to 181](papers/arbitrary-rank/main.tex#L115-L181)  
The pure case is commuting. Near purity the remainder is uniform in p because the small denominators tend to one, and the first-order coefficient is at most minus one half.

[Lines 183 to 254](papers/arbitrary-rank/main.tex#L183-L254)  
Pad by zeros before centering. The fourth moment estimate is used only at positive limiting variance. The endpoint x equal to zero excludes unit squared third moment.

[Lines 256 to 267](papers/arbitrary-rank/main.tex#L256-L267)  
The singular limit uses the joint relation between the two vanishing parameters.

Further derivation in this text  
[Line 61](papers/arbitrary-rank/main.tex#L61)

## Boundary of the claim

The common decomposition is an assumption. General higher-dimensional reflections need not have that representation. Weighted variants require the additional hypotheses in the proof.

## Scope of the verification

Constant responses attain the bound on a chosen referee eigenstate. For a fair input they are constant within each sector of the copied measurement record.

## Model and boundary checks

The same decomposition must serve all measurements within a block. Rank-one covariance gives commuting measurements. If directions must span, coalescing them can certify a supremum without attainment. The weighted argument retains equal weights on nonscalar labels in each block.

## Additional checks

Orthogonal diagonalization of the direction covariance is performed inside each common block. Constant answers enter a separate scalar sum. An arbitrary reflection tuple need not have scalar anticommutators on its irreducible components.

### [clifford-directions](papers/clifford-directions/main.tex)

Both interpolation functions have positive third derivative at positive arguments. The repeated lower node and the larger upper node give quadratic majorants through zero by continuity. In the interval test the second branch needs a strictly positive lower denominator.

### [arbitrary-rank](papers/arbitrary-rank/main.tex)

In the few-active-label regime V squared is bounded by rD. The scalar threshold is r at most 2q+2b. The adjustable congruence requires a norm strictly below its shift and the assigned scalar terms anticommute with the remaining Clifford sum.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C161 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/clifford-directions.cjs.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
