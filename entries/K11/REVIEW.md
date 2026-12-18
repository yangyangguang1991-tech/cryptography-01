# K11 / Mathematical review

Rejection sampling and tree elimination

[Statement](K11.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The channel is chosen after the filters. Public transcripts couple the discussion but the independent private tapes still yield local factors at a fixed transcript. The tree rank hypothesis is sufficient at greater lengths.

For one output the determinant condition reads $`cp^2=h\ell qr`$. Summing square roots and applying Cauchy–Schwarz yields $`c\le h\ell`$. The converse interval $`[c/\ell,h]`$ exists precisely under that condition. The entropy average weights transcript probabilities and chooses a key bit uniformly.

The equivalence concerns a single copy. Zero cross mass is ruled out before division. The tree condition at greater lengths is sufficient.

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

The complete local filtering manuscript covers rejection, both capacity constraints, tree elimination, transcript leakage and perturbations. Separate erasing channels for individual slices need not work jointly. The unrestricted high-noise two-way rate remains open. The equivalence concerns a single copy. Zero cross mass is ruled out before division. The tree condition at greater lengths is sufficient.

## Scope of the verification

At least one shared-label action works for each admissible filter. The action depends on the filter. The many-copy result assumes the specified rank bounds on every subtree unfolding.

## Model and boundary checks

A zero acceptance row is obtained by compactness. The leaf elimination acts on one side of the remaining expansion. Splitting and merging depend on the filter, so the construction does not prescribe a universal channel.

## Additional checks

Taking square roots in the retained determinant and summing costs gives the product constraint. Leaf contraction acts on one side of every remaining unfolding. The entropy estimate conditions on a complete public transcript before bounding its exceptional probability.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C065 | transfer | Routine | Pass | [Replay](repro/receipts/transfer/check-ktv.py.txt) |
| C066 | transfer | Routine | Pass | [Replay](repro/receipts/transfer/check-full.cjs.txt) |
| C082 | trees | Routine | Pass | [Replay](repro/receipts/trees/check-tree.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
