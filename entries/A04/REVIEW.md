# A04 / Mathematical review

Erasure prediction curves for fair secrets on seven and eight bits

[Statement](A04.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The Bernstein comparison can use a different dominating row on each leaf of the certified subdivision. A single truth table establishes only attainment. Coverage uses both the sorting reduction and the exhaustive profile counts.

The weights for B sum to 49, so the strict threshold has no tie. Subtracting the two eight-bit numerators gives $`4x^2(1-6x^2+2x^4)`$, with one nonzero crossing in $`(0,1)`$. This comparison only orders A and B. Upper coverage also requires every competing profile, including profiles that tie at an endpoint.

The face sums use absolute values before aggregation. An attainable profile alone cannot certify the upper envelope.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [050 · Erasure envelopes by ordered Boolean tables](papers/face-envelopes/main.pdf)

[TeX source](papers/face-envelopes/main.tex)

[Lines 81 to 92](papers/face-envelopes/main.tex#L81-L92)  
The joint use of the two single exposures in a swap is essential. Their combined contribution is symmetric convex at fixed sum. Both sorts commute with negating the complementary truth table.

[Lines 94 to 117](papers/face-envelopes/main.tex#L94-L117)  
Adjacent swaps plus coordinate increases generate prefix dominance. The last-bit recursion imposes exactly the new adjacent relation. Up- and down-closure branching covers every balanced completion.

[Lines 119 to 128](papers/face-envelopes/main.tex#L119-L128)  
The Bernstein test is a sufficient condition on a closed interval. Both children are required whenever the parent is inconclusive. This includes ties and permits a change of dominating row. Recomputed the A minus B factor and the odd weighted construction. Numerical root positions are unnecessary for the envelope.

## Boundary of the claim

The nine coefficients of B can also be obtained directly from weights $`(9,8,7,6,6,5,4,4)`$. That calculation only establishes attainment. The sorting reduction and the exhaustive envelope checks establish the upper bound. Ivanisvili and Xie already gave a five-bit counterexample at $`p=0.40`$. This result uses a different dimension and an entire interval.

## Scope of the verification

Independent revelation, also independent of the input, is essential. A single coin deciding between full and zero revelation gives bias $`p`$ for every balanced sign. The separate attainment calculation for the second row does not replace exhaustive optimality.

## Model and boundary checks

An attaining truth table provides one row. Optimality also requires coverage of every profile, including 293 at dimension seven and 56,257 at dimension eight. The majority comparisons quantify over the whole probability interval.

## Additional checks

An exposure of one of two sorted coordinates must be paired with the exposure of the other. Their combined objective cannot decrease by convexity. The two eight-variable rows differ by 4 times x squared times (1 minus 6 x squared plus 2 x to the fourth), with a single change in (0,1). The upper bound also uses the full enumeration of 56,257 eight-bit profiles. A direct witness for row B gives only attainability.

Putting t equal to the square of the curve parameter, the difference A minus B factors as 4t times (1 - 6t + 2t squared). Its nonzero roots in t are (3 plus or minus the square root of 7)/2. Only the smaller root belongs to (0,1). This locates the switch of the two rows independently of the global upper certificate. The latter covers 293 seven-bit profiles and 56,257 eight-bit profiles.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C004 | seven | Routine | Pass | [Replay](repro/receipts/seven/verify-erasure.py.txt) |
| C005 | seven | Routine | Pass | [Replay](repro/receipts/seven/verify-envelope.py.txt) |
| C006 | seven | Routine | Pass | [Replay](repro/receipts/seven/verify-reflection.py.txt) |
| C007 | eight | Routine | Pass | [Replay](repro/receipts/eight/verify-erasure-eight.py.txt) |
| C008 | eight | Routine | Pass | [Replay](repro/receipts/eight/verify-faces.py.txt) |
| C009 | crossings | Routine | Pass | [Replay](repro/receipts/crossings/crossings.py.txt) |
| C010 | eight | Routine | Pass | [Replay](repro/receipts/eight/verify-ties.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
