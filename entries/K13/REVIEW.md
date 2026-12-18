# K13 / Mathematical review

Piecewise thresholds for parallel difference rules

[Statement](K13.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

One common channel works across the constrained four-coordinate family with a full letter on the other side. The three breakpoints are values of the squared absolute slope. At zero slope the threshold is one.

Applying the joins to the squared absolute slope gives the values $`\sqrt{14}/3`$, $`\sqrt{42}/5`$ and $`\sqrt2`$. The zero-slope value is one. Changing the sign of the slope preserves all four regimes. The shared channel requirement applies to every rule on the specified subspace.

A single channel must serve every rule. The adjacent expressions agree at their junctions, with the zero slope handled separately.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [106 · Exact common erasure thresholds for parallel pairs on the four-letter source](papers/parallel-pairs/main.pdf)

[TeX source](papers/parallel-pairs/main.tex)

[Lines 64 to 142](papers/parallel-pairs/main.tex#L64-L142)  
The height fixes the supplement total. At a pure label the horizontal constraints force the indicated boundary value of m. On the mixed portion minimize delta times m by maximizing u(z-u) on its feasible interval.

[Lines 144 to 159](papers/parallel-pairs/main.tex#L144-L159)  
The common tangent has slope -9/8 and touches at 4/5 and 4/3. Substitution in z/f(z) gives all three squared-slope breakpoints. Mirroring normalizes the two shared transitions. The zero-slope case follows from the reciprocal mean separately.

[Lines 161 to 171](papers/parallel-pairs/main.tex#L161-L171)  
Expansion in product bases lets the constrained side vary with position.

## Boundary of the claim

At $`B=0`$ the answer is one. The breakpoints are squared slopes. The opposite party has its full observation, and the channel must work throughout the stated family.

## Scope of the verification

The convex envelope uses a common tangent at two distinct points. Check the mirrored capacity constraints and the zero-budget case separately.

## Model and boundary checks

The convex envelope meets the two branches tangentially at $`4/5`$ and $`4/3`$. The zero slope case uses a reciprocal mean directly and gives $`x=1`$. A cost lower bound alone would not give the mirrored row assignment.

## Additional checks

Checked the joins at squared slopes 2/7, 8/21 and 8/9 by evaluating both adjacent expressions. At zero slope the first expression gives one. The absolute slope is taken before applying the squared breakpoints.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C085 | parallel | Routine | Pass | [Replay](repro/receipts/parallel/parallel_check.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
