# K03 / Mathematical review

Three interpretations of KTV Conjecture 7.11

[Statement](K03.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Linear span and finite real composition answer different questions. Keeping every factor inside the probability cube adds a further constraint. The operator results do not discharge an unstated vector-existence premise.

A nonzero weight gives an off-diagonal matrix entry belonging to just one line, even if the other weights vanish. Linear independence therefore survives degenerate weights. For generation, an invertible conjugator transports a singular step without taking a logarithm of that step.

The rank computation is on the stated invariant subspace. Singular operations and positivity restrictions require separate treatment.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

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

The third reading of Conjecture 7.11 requires each factor to preserve the probability cube. With positive weights a nonidentity stochastic step spreads some off-target point to at least three positions. Later steps cannot restore its point mass. This obstruction is compatible with real composition.

## Scope of the verification

The matrix-algebra calculation allows signed intermediate transformations. Positivity and preservation of the probability cube restrict support growth differently.

## Model and boundary checks

With a zero weight, choose a target line for which the remaining moves act diagonally. Otherwise the deleted bases still span the deviation space and its dual. An algebraic factorization need not give a path inside the probability cube.

## Additional checks

A unique off-diagonal entry isolates each generator. On the weighted-zero hyperplane exponentials give the connected positive-determinant group. Conjugating a single allowed step also handles a singular step, without taking its logarithm.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C068 | lines | Routine | Pass | [Replay](repro/receipts/lines/check-lines.py.txt) |
| C069 | lines | Routine | Pass | [Replay](repro/receipts/lines/trace-check.cjs.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
