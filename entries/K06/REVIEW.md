# K06 / Mathematical review

The one-copy threshold when one side keeps its entire letter

[Statement](K06.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

A full opposite letter and a binary rule impose different conditions. In the slope comparison $`5/3`$ lies strictly between $`\sqrt2`$ and $`1+1/\sqrt2`$. The three-output example has its own alphabet restriction.

The deterministic threshold $`a=1/6`$ converts to $`x=4/3`$. The test slope $`5/3`$ lies strictly between $`\sqrt2`$ and $`1+1/\sqrt2`$, so it belongs to the middle case of the stochastic calculation. Neither threshold applies to three-output rules.

The randomized and deterministic thresholds use different rule classes. The ternary argument keeps the full opposite letter.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [100 · The sharp universal one-letter threshold against the full opposite letter](papers/one-letter/main.pdf)

[TeX source](papers/one-letter/main.tex)

[Lines 53 to 138](papers/one-letter/main.tex#L53-L138)  
Heavy rows must be scaled by one half before applying the two capacity budgets. Under the sign swap row zero is fixed and the two preferred cells are interchanged. At d=theta the heavy bound is r, and at d=1 the light and preferred costs are reciprocals. Above theta=1 only one shared label remains. The two support-function tests meet continuously at both breakpoints.

[Lines 144 to 172](papers/one-letter/main.tex#L144-L172)  
The final mixing weights sum to X(U+V)/2=1. The light cost is X after using the quadratic equation. In particular r=1 gives x=4/3 and r=5/3 gives the plateau. The local entry for the deterministic threshold also treats collapsed light or heavy pairs.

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

Both thresholds retain the entire opposite letter. They need not equal the threshold when both parties output bits. Positive intrinsic information alone is insufficient for a positive secret-key rate.

## Scope of the verification

The row weights change under merging. A statement about a multi-output rule need not give the corresponding two-bit result.

## Model and boundary checks

Halving the heavy row leads to capacities $`x`$ and $`x/2`$. The two endpoint regimes use different assignments. In the three-valued obstruction the opposite side still retains its full alphabet and compactness ensures attainment.

## Additional checks

The slope 5/3 lies between the square root of two and 1 plus its reciprocal, while unit slope gives 4/3. The two coincident-row cases fit capacities 4/3 and 2/3. The three-output obstruction uses rank three and intersecting segments.

### [channel-geometry](papers/channel-geometry/main.tex)

In the parallel-contrast construction the merged rows differ by a factor 2t. In the split construction t-1/d is positive and private costs are bounded by t and 1/t. Factoring one unfolding leaves contractions on the other indices, including the case of a zero table.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C065 | transfer | Routine | Pass | [Replay](repro/receipts/transfer/check-ktv.py.txt) |
| C066 | transfer | Routine | Pass | [Replay](repro/receipts/transfer/check-full.cjs.txt) |
| C067 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/one-letter.cjs.txt) |
| C071 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/channel-geometry-1.cjs.txt) |
| C072 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/channel-geometry-2.cjs.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
