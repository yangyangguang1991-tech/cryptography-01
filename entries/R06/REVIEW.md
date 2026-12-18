# R06 / Mathematical review

Further exclusions using codewords, weights and small supports

[Statement](R06.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The swap symmetry splits the curvature test into a sum and a difference sector. Orbit counting reduces the workload but the required semidefinite comparisons must still be checked in the stated model.

The exhaustive support counts are $`\binom{16}{6}=8008`$ and $`\binom{64}{6}=74974368`$. They refer to the same equally weighted support on both sides. The one-copy threshold is a separate calculation. Neither count includes arbitrary distinct weighted lists.

Integer scaling is applied to the bordered matrix. The finite-support quadratic tests do not settle arbitrary finite-amplitude perturbations.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [148 · Exact score tests for a common six-word set](papers/six-word-forms/main.pdf)

[TeX source](papers/six-word-forms/main.tex)

[Lines 82 to 95](papers/six-word-forms/main.tex#L82-L95)  
Expanding the mean terms gives the positive square of the difference of unconditional sums. Exchange symmetry removes mixed terms after substituting the symmetric and antisymmetric parts. The Schur complement uses m/2 on the added diagonal.

[Lines 97 to 106](papers/six-word-forms/main.tex#L97-L106)  
Removing the constant direction reduces the largest tested block to order six. Clearing the denominators of the bordered test matrix by 60 and bounding products of order-five minors by Hadamard fits signed 128-bit arithmetic. The test is for equal weights on an identical six-word set.

## [178 · Word supports, exact column bounds and finite reductions](papers/word-filters/main.pdf)

[TeX source](papers/word-filters/main.tex)

[Lines 82 to 99](papers/word-filters/main.tex#L82-L99)  
Checked the factorization used to delete a coordinate, including missing light, missing heavy and repeated four-part partitions. A private component determines the row class in the repeated-partition argument.

[Lines 101 to 105](papers/word-filters/main.tex#L101-L105)  
The support count survives projections of the word lists. The elimination variables for square roots must be nonnegative.

[Lines 107 to 116](papers/word-filters/main.tex#L107-L116)  
The singleton proof uses a complete grid of compatible crossed cells at a fixed column.

[Lines 118 to 135](papers/word-filters/main.tex#L118-L135)  
A common column multiplier proves the bound for all opposite weights. Coverage of the five-word case requires integer mass after deletions, so it cannot be promoted to arbitrary weights on both sides. Distinguished the one-copy deterministic-list statement from a claim about all local filters.

## [118 · From positive rate to finite rectangles](papers/positive-rectangles/main.pdf)

[TeX source](papers/positive-rectangles/main.tex)

[Lines 84 to 105](papers/positive-rectangles/main.tex#L84-L105)  
Gohari, Gunlu and Kramer, Theorem 4(ii), uses disjoint sets and the strict Renyi comparison. Randomized weights are implemented locally with an explicit rejection symbol. Taylor expansion cancels the two first-order terms and leaves half the displayed gap.

[Lines 107 to 116](papers/positive-rectangles/main.tex#L107-L116)  
Pairing orders makes the tilted log ratio centered. Chebyshev gives the needed subexponential loss, also at variance zero.

[Lines 118 to 125](papers/positive-rectangles/main.tex#L118-L125)  
Public replacement at a higher cross weight has no added conditional information because its ordered mixed cell is already identified by Eve. Both filters at the critical point preserve positivity, not the numerical rate. Specified the correct heavy label for a Latin square with arbitrary indexing.

Further derivation in this text  
[Line 125](papers/positive-rectangles/main.tex#L125)

## Boundary of the claim

The enumeration excludes positive quadratic directions at the tested rectangles with equal weights on a common set of six words. Nonpositive curvature there leaves finite-amplitude overlapping witnesses undecided. Unequal weights, different supports and unbounded codebooks remain outside that enumeration. No unrestricted zero-rate inference follows.

## Model and boundary checks

The single-copy strict witness stops at the square-root threshold. A common six-word support with equal weights tests curvature under a restricted perturbation. It leaves finite-amplitude overlapping filters open.

## Additional checks

Two- and three-copy common supports of six equally weighted words have no positive quadratic direction in the test. The conclusion does not extend by continuity to every finite-amplitude overlap model.

### [positive-rectangles](papers/positive-rectangles/main.tex)

Checked the necessity bound by replacing total mass by matched mass in the negative term. The two opposite matched laws give a symmetric tilted likelihood ratio on their common support. A zero variance causes no extra loss in the concentration step. The strict overlap inequality remains necessary, including when the crossed mass vanishes.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C212 | tangent | Routine | Pass | [Replay](repro/receipts/tangent/tangent-checks.py.txt) |
| C216 | affine | Routine | Pass | [Replay](repro/receipts/affine/verify-affine.py.txt) |
| C217 | packing | Routine | Pass | [Replay](repro/receipts/packing/verify-word-packing.py.txt) |
| C218 | packing | Routine | Pass | [Replay](repro/receipts/packing/verify-single-filter.py.txt) |
| D034 | books | Extended | Pass | [Replay](repro/receipts/books/verify-books.py.txt) |
| D035 | five | Extended | Pass | [Replay](repro/receipts/five/verify-five.py.txt) |
| S014 | [Program](repro/six/six-rectangles.cpp) | Supplementary | Pass | [Replay](repro/receipts/S014-recalculation.txt) · [Reference](repro/six/execution.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
