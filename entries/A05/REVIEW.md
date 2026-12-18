# A05 / Mathematical review

An infinite separation from odd functions and balanced halfspaces

[Statement](A05.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

A large-dimension statement along multiples of four gives no eight-bit cutoff. The finite checker tests the odd-family envelope on both intervals before accepting its enumeration.

The interval for large multiples of four depends on dimension. For eight coordinates and $`x=p/(1-p)`$ the strict advantage over the odd envelope requires $`0<x^2<(3-\sqrt7)/2`$. Both conclusions assume independent coordinate retention.

The asymptotic improvement uses a local limit theorem. Finite tests alone do not give a uniform starting dimension.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [167 · Breaking antipodal symmetry by two adjacent pairs](papers/two-pair-separation/main.pdf)

[TeX source](papers/two-pair-separation/main.tex)

[Lines 82 to 92](papers/two-pair-separation/main.tex#L82-L92)  
Singleton orientation gains at least four times the mass edited off the middle. Expanding the four two-bit means gives the maximum in the variable term. A median solves the balanced labeling problem even with ties.

[Lines 94 to 99](papers/two-pair-separation/main.tex#L94-L99)  
Swapping an unequal selected pair preserves B. Averaging the two or four swaps gives zero change off B=0 for even D. At zero the gains at the two medians are 2C2 and 4C0-2C2.

[Lines 101 to 110](papers/two-pair-separation/main.tex#L101-L110)  
The shifted Fourier coordinates have Gaussian exponents 1/8 and 1/96, yielding point mass $`4\sqrt3/(\pi N^2)`$. Four starting patterns give the same leading term for both counts. The residual constant 1/6 is below $`\sqrt3/\pi`$.

## [050 · Erasure envelopes by ordered Boolean tables](papers/face-envelopes/main.pdf)

[TeX source](papers/face-envelopes/main.tex)

[Lines 81 to 92](papers/face-envelopes/main.tex#L81-L92)  
The joint use of the two single exposures in a swap is essential. Their combined contribution is symmetric convex at fixed sum. Both sorts commute with negating the complementary truth table.

[Lines 94 to 117](papers/face-envelopes/main.tex#L94-L117)  
Adjacent swaps plus coordinate increases generate prefix dominance. The last-bit recursion imposes exactly the new adjacent relation. Up- and down-closure branching covers every balanced completion.

[Lines 119 to 128](papers/face-envelopes/main.tex#L119-L128)  
The Bernstein test is a sufficient condition on a closed interval. Both children are required whenever the parent is inconclusive. This includes ties and permits a change of dominating row. Recomputed the A minus B factor and the odd weighted construction. Numerical root positions are unnecessary for the envelope.

## Boundary of the claim

The small interval shrinks with dimension. The two-pair finite tests and the eight-bit exhaustive proof have different roles. Earlier majority counterexamples alone do not give separation from every odd function.

## Scope of the verification

The finite strict comparison at the indicated rational point and the large-dimension exchange estimate use different arguments.

## Model and boundary checks

In the variable $`x=p/(1-p)`$ the profile difference is proportional to $`x^2(1-6x^2+2x^4)`$. It changes sign before $`p=1/2`$. Revealing all coordinates together or none would instead give the same score for every balanced function.

## Additional checks

The small-mask argument compares the gain of order inverse n squared in the second coefficient to the scaled remainder beginning at degree three. At x equal to n to the minus fifth power the latter has leading constant 1/6. The separation from odd signs also excludes balanced strict affine thresholds by antipodal pairing.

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
| C011 | pairs | Routine | Pass | [Replay](repro/receipts/pairs/verify-pair-swaps.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Exact example

Evaluate the eight-bit difference at a separating parameter and at the half endpoint. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.
