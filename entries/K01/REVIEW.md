# K01 / Mathematical review

KTV Conjecture 7.5 for the four-letter source

[Statement](K01.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

At $`x=\sqrt2`$ the interval for the parameter $`t`$ collapses. Individual cells may retain unused capacity. The channel depends on the chosen rule and the argument uses the one-letter reading of Conjecture 7.5.

The capacity interval $`2/x\le t\le x`$ is nonempty exactly at and above $`\sqrt2`$. At equality there is a unique choice of $`t`$, although some cells can retain unused mass. In the split case the two complementary light allocations use the same total. In the merged case the heavy demand has to be tested separately.

The degrading channel may depend on the binary rule. Fixing the auxiliary parameter at the endpoint does not exhaust every cell capacity.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [100 · The sharp universal one-letter threshold against the full opposite letter](papers/one-letter/main.pdf)

[TeX source](papers/one-letter/main.tex)

[Lines 53 to 138](papers/one-letter/main.tex#L53-L138)  
Heavy rows must be scaled by one half before applying the two capacity budgets. Under the sign swap row zero is fixed and the two preferred cells are interchanged. At d=theta the heavy bound is r, and at d=1 the light and preferred costs are reciprocals. Above theta=1 only one shared label remains. The two support-function tests meet continuously at both breakpoints.

[Lines 144 to 172](papers/one-letter/main.tex#L144-L172)  
The final mixing weights sum to X(U+V)/2=1. The light cost is X after using the quadratic equation. In particular r=1 gives x=4/3 and r=5/3 gives the plateau. The local entry for the deterministic threshold also treats collapsed light or heavy pairs.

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

Candidate answer to Khesin, Tung and Vedula, Conjecture 7.5. The grid contains 625 binary rules at each of four rational parameter pairs. The analytic construction covers the exact boundary and all real parameters in the stated range.

## Model and boundary checks

At $`x=t=\sqrt2`$ the analytic interval collapses to a singleton. The ordinary grid contains 625 binary rules at each of four rational parameter pairs. Those numerical experiments do not use the irrational endpoint.

## Additional checks

Each of four rational parameter pairs is tested on a five-point grid of 625 rules. At the exact boundary $`x=\sqrt2`$ the interval for $`t`$ collapses to one point. The proof treats that boundary. When both differences vanish all tie fractions work.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C065 | transfer | Routine | Pass | [Replay](repro/receipts/transfer/check-ktv.py.txt) |
| C066 | transfer | Routine | Pass | [Replay](repro/receipts/transfer/check-full.cjs.txt) |
| C067 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/one-letter.cjs.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Exact example

At the irrational endpoint, test all 625 rules in a separate exact quadratic-field calculation. The rational parameter grids in the numbered suite are distinct. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.
