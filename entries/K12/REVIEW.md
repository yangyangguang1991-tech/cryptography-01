# K12 / Mathematical review

Classifying subspaces for a common processing channel

[Statement](K12.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Simultaneous removal is checked on a basis containing the constant function. The branch with both heavy components zero avoids division by a vanishing component and keeps the same channel throughout.

All row differences must annihilate the same hyperplane, so every nonzero difference is proportional to the fixed normal. The required opposite signs must occur within one of the two pairs. A product equal to zero cannot replace a strictly negative product in the criterion.

The channel must precede the rule. Strictly opposite signs in a pair of coordinates give a construction. Zero components require a separate case.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [021 · Which three-dimensional spaces of rules admit a common erasing channel on the four-letter source?](papers/common-subspaces/main.pdf)

[TeX source](papers/common-subspaces/main.tex)

[Lines 76 to 116](papers/common-subspaces/main.tex#L76-L116)  
The constant function must lie in the subspace, so the annihilator sums to zero. Testing indicators recovers the full conditional mean constraint. Averaging the extra factors commutes with the fixed common channel.

[Lines 117 to 190](papers/common-subspaces/main.tex#L117-L190)  
Opposite heavy coefficients give a finite merged allocation. With separated labels the nonzero ordinate forces both inequalities for the horizontal mean to bind. Applying Jensen to reciprocal costs gives the positive-root threshold. A zero ordinate has its own cheaper construction.

[Lines 205 to 232](papers/common-subspaces/main.tex#L205-L232)  
With one supported shared word the light block is a permutation. With two, a differing coordinate splits the induction into disjoint heavy blocks.

## [170 · Uniform approximate erasure by a single channel for every binary rule on the four-letter source](papers/uniform-approximation/main.pdf)

[TeX source](papers/uniform-approximation/main.tex)

[Lines 55 to 138](papers/uniform-approximation/main.tex#L55-L138)  
In the active branch the independent coin separates the two residual basis directions. The difference of tensor powers has no constant entry. Every nonconstant diagonal is at most r/4 even with multiple heavy factors. The indicated deterministic function attains the bound for this channel.

[Lines 140 to 152](papers/uniform-approximation/main.tex#L140-L152)  
Rank-one approximation on the two diagonal blocks loses at least the sum of their smaller singular values. Taking expectations before choosing a cell gives a single pair of functions against each common channel.

## Boundary of the claim

A zero product does not count as a sign change. This is a common-channel test. Choosing a separate channel for each individual function weakens the task.

## Scope of the verification

Separate zero products from coefficients of opposite signs. When averaging out other coordinates, independence of the remaining labels is needed.

## Model and boundary checks

The opposite-sign case tests the differences between normalized rows against a common normal. With like signs the two coordinate equations have different roles. Treat both heavy coefficients zero and exactly one zero separately.

## Additional checks

A single channel forces simultaneous equality on a codimension-one space. All normalized row differences must therefore be proportional to the same normal. The strict sign condition excludes boundary contacts with zero product.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C083 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/common-subspaces.cjs.txt) |
| C084 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/uniform-approximation.cjs.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
