# K04 / Mathematical review

Fixed-blocklength version of KTV Conjecture 7.1

[Statement](K04.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The scale extraction argument takes subsequences at a fixed length before bounding the output alphabet. A threshold obtained for that length gives no common bound for all lengths.

The posterior lives on at most $`10^n`$ label words. The dimension drops by one because the masses sum to one. Finite convex mixtures suffice at that length. Compactness for each fixed $`n`$ supplies no uniform upper bound as $`n`$ grows.

Preservation of the class pattern at equal level supports the finite-slice argument. The reduction uses shorter blocks after marking.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [171 · A uniform high-noise threshold at each fixed blocklength](papers/uniform-threshold/main.pdf)

[TeX source](papers/uniform-threshold/main.tex)

[Lines 53 to 103](papers/uniform-threshold/main.tex#L53-L103)  
Failure of uniformity at a fixed length produces a sequence with all multipliers tending to one. A maximal two-scale class rules out a diverging coordinate next to a nonzero opposite limit. A crossed pair stays supported even if the resulting label changes.

[Lines 105 to 126](papers/uniform-threshold/main.tex#L105-L126)  
Descent therefore preserves every finite point below the first bounded nonsimple level. In the divergent case the zero opposite light value ensures the crossed witness is bounded. When the first such level is the top, its strict witness belongs to the same maximal class.

[Lines 128 to 137](papers/uniform-threshold/main.tex#L128-L137)  
Each lower-level reservation has vanishing fractional mass. Finite overlap of faces is harmless. The shorter block uses square-root noise and consumes the correct fraction of each lower label.

[Lines 139 to 164](papers/uniform-threshold/main.tex#L139-L164)  
The conic rank bound is the number of labels. Marking excess private cells proves upward closure and averaging extra independent coordinates proves monotonicity in length. Compactness plus real quantifier elimination gives an algebraic endpoint for each fixed length.

## [013 · Which finite channels admit conditional independence on the Renner–Wolf source?](papers/channel-geometry/main.pdf)

[TeX source](papers/channel-geometry/main.tex)

[Lines 51 to 119](papers/channel-geometry/main.tex#L51-L119)  
In rank three the unique dependence has coefficient sum zero. Its sign split is the segment intersection criterion. The merged and split allocations have proportional nonzero rows.

[Lines 121 to 153](papers/channel-geometry/main.tex#L121-L153)  
Jensen applies to the conditional reciprocal of a positive supplement. The single-zero and double-zero cases require separate allocations.

[Lines 155 to 198](papers/channel-geometry/main.tex#L155-L198)  
A rank-one coordinate contraction persists after every operation on the other indices. Fixing a public transcript preserves the product of the local tape weights.

[Lines 200 to 250](papers/channel-geometry/main.tex#L200-L250)  
The minor 4(1-x squared) gives exactly two possible row spans in the stated range. Further averaging preserves every passing test, so deletion finds the greatest admissible set. The conic reduction uses ten labels and at most 100 variables in each final local test.

Further derivation in this text  
[Line 73](papers/channel-geometry/main.tex#L73)

## [036 · High noise for all deterministic bits at fixed blocklength](papers/deterministic-levels/main.pdf)

[TeX source](papers/deterministic-levels/main.tex)

[Lines 53 to 98](papers/deterministic-levels/main.tex#L53-L98)  
A shared fiber is closed under crossing into the support, with no increase of level. In the private agreement case the rules factor through complementary class patterns. In the first level r supporting the missing off-diagonal type, the diagonal mass squared costs two level losses and the opposite entry costs only r. Since twice max(1,r) minus r is positive the stated noise suffices.

## [101 · One unrestricted stochastic bit at fixed blocklength](papers/one-stochastic-bit/main.pdf)

[TeX source](papers/one-stochastic-bit/main.tex)

[Lines 53 to 109](papers/one-stochastic-bit/main.tex#L53-L109)  
The private witnesses exist because one Alice pattern varies. The two strict deviations require different Bob patterns. This gives the extra factor 1/x in the contamination sums, even with reused witnesses, by charging the total coefficient mass.

[Lines 110 to 134](papers/one-stochastic-bit/main.tex#L110-L134)  
The two half assignments are compatible. The large witness has zero centered contribution. Under $`x\ge32R^2`$, $`S\le t`$ and $`(S+t)R\le T/4`$. These inequalities control the two signed determinants without dependence on a small probability gap.

## [005 · Arbitrary stochastic bits at fixed precision and blocklength](papers/arbitrary-bits/main.pdf)

[TeX source](papers/arbitrary-bits/main.tex)

[Lines 53 to 95](papers/arbitrary-bits/main.tex#L53-L95)  
The determinant is an unordered covariance sum. Complementing the second bit changes its sign without changing a gap. A private inversion absorbs all higher levels.

[Lines 97 to 125](papers/arbitrary-bits/main.tex#L97-L125)  
Differing class patterns lower the level on crossing. When the light constants have a private witness, mass 2R squared divided by the gap product dominates all initial terms. All faces may use the same witness because their combined allocation is at most 2R cubed divided by the gap product. This argument alone is not uniform in the rule.

## [070 · A sharp asymptotic for the fourth sign pattern](papers/geometry-asymptotics/main.pdf)

[TeX source](papers/geometry-asymptotics/main.tex)

[Lines 53 to 104](papers/geometry-asymptotics/main.tex#L53-L104)  
Dividing by the four coefficients makes the dependence a zero-margin checkerboard. The ratios of the two margins determine the supplement variables even for an empty heavy row.

[Lines 106 to 145](papers/geometry-asymptotics/main.tex#L106-L145)  
The mixed contribution is bounded with $`\alpha/c`$ at most one. The lower expression increases in m for $`D\le1/2`$. At b equal to the transition value the first-order coefficient K vanishes. The two root estimates agree through order c to the power minus two since their denominators differ only by order 1/c and the derivative tends uniformly to b.

## [053 · Binary filtering of the Renner–Wolf source and conditional independence](papers/filtering/main.pdf)

[TeX source](papers/filtering/main.tex)

[Lines 64 to 128](papers/filtering/main.tex#L64-L128)  
Scaling the shared table by row and column factors leaves rank unchanged. At the two roots the nonnegative demands on each light-row cross cell add to at most one. If the denominator vanishes the corresponding positive demand vanishes too.

[Lines 130 to 166](papers/filtering/main.tex#L130-L166)  
The split and merge allocations give the required means. The missing rows have zero joint mass, so ratios cannot be imposed on them.

[Lines 168 to 217](papers/filtering/main.tex#L168-L217)  
The convex hull of the normalized nonzero rows of an unfolding of rank at most two is a segment, possibly a point. Elimination contracts a single leaf coordinate, preserving every remaining rank constraint. The replacement error estimate uses an unnormalized array and the original transcript divisor.

[Lines 219 to 293](papers/filtering/main.tex#L219-L293)  
The minimal feasible target has a tight positive row unless the roots agree. The reciprocal pair constraint balances every negative row.

[Lines 295 to 357](papers/filtering/main.tex#L295-L357)  
Off-diagonal entries detect individual projections. The double bracket isolates rectangular blocks. Nonzero weights provide dual bases after removing one index. The inverse function theorem yields an open subgroup of the positive-determinant group. Conjugating an allowed factor also handles singular parameters.

## Boundary of the claim

Conjecture 7.1 requires a single finite $`x`$ valid for all lengths. The remaining question is $`\sup_n x_n<\infty`$. A monotone sequence of finite numbers may diverge. Appendix H of Pauwels, Gisin and Renner concerns the relevant source.

## Scope of the verification

The construction and the elimination argument are finite at each length. Their constants provide no single threshold uniform in length.

## Model and boundary checks

Descent of a divergent subword uses a vanishing factor on the opposite side. No uniform separation between levels is needed. Compression to finitely many outputs preserves the endpoint for a fixed length. It supplies no common bound on lengths.

## Additional checks

The posterior simplex has dimension at most ten to the n minus one. A finite mixture and closed rank conditions allow quantifier elimination at fixed n. Extra independent labels may be sampled privately. These facts give monotonicity but no uniform constant.

### [channel-geometry](papers/channel-geometry/main.tex)

In the parallel-contrast construction the merged rows differ by a factor 2t. In the split construction t-1/d is positive and private costs are bounded by t and 1/t. Factoring one unfolding leaves contractions on the other indices, including the case of a zero table.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C070 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/arbitrary-bits.cjs.txt) |
| C071 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/channel-geometry-1.cjs.txt) |
| C072 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/channel-geometry-2.cjs.txt) |
| C073 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/deterministic-levels.cjs.txt) |
| C074 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/geometry-asymptotics.cjs.txt) |
| C075 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/one-stochastic-bit.cjs.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
