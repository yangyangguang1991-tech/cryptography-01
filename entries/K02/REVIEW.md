# K02 / Mathematical review

Zero-mass rows in KTV Theorem 7.2

[Statement](K02.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Repetition and complementarity alone allow the exceptional choice $`\alpha=\beta=1/2`$. The additional zero-transition requirement rules it out. The proposed interpretation of the two tables remains conditional.

A single channel must distribute a given shared label across both outputs with probabilities summing to one. Repeating the two printed heavy cells forces both probabilities to be one half. On a null row the cross-product identity is still meaningful. The proposed correction is conditional on the table convention.

A common label uses a single transition probability for all its cells, including matched heavy cells.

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

The two parameter conventions give distinct binary rules. Both admit erasure. The filtering theorem supplies the separate universal step. The proposed reading has no confirmed erratum from the original authors.

## Model and boundary checks

Literal repetition of the two heavy cells together with complementarity forces $`\alpha=\beta=1/2`$. This exceptional choice conflicts with the additional zero-transition requirement. Reading the formula with the two parameter conventions gives different rules. The universal filtering result comes from the separate all-rule construction. The editorial interpretation is provisional.

## Additional checks

Scale the cross mass together with the heavy entry. Both parameter readings at the same source allow zero rows. The two examples address the proposed witness. Only the general construction handles the quantifier over all rules.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C065 | transfer | Routine | Pass | [Replay](repro/receipts/transfer/check-ktv.py.txt) |
| C066 | transfer | Routine | Pass | [Replay](repro/receipts/transfer/check-full.cjs.txt) |
| S041 | [Program](proofs/scale.py) | Supplementary | Pass | [Replay](repro/receipts/S041-recalculation.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
