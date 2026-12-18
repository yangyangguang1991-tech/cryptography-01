# R09 / Mathematical review

Two-way simulation for partitions and finite group quotients

[Statement](R09.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The supporting hyperplane reduces the posterior mixture to at most the label count. In the reverse group simulation the public index is already determined by the degraded record.

The posterior laws of the labels must average to the uniform law. The supporting face reduces the required number to at most $`q`$. The separate subgroup construction needs normality. Applying the convex formula to an arbitrary class-preserving partition does not require that extra hypothesis.

The simulation retains multiplication order in a noncommutative quotient. The convex-hull assertion does not require the same normality hypothesis.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [084 · Latin-square sources, information and communication](papers/latin-sources/main.pdf)

[TeX source](papers/latin-sources/main.tex)

[Lines 82 to 113](papers/latin-sources/main.tex#L82-L113)  
The flagged Eve marginal is affine in information as t varies. The receiver information is convex. Recomputed the constraint E w=-1 and the square-completion residual at t=1/4. The resulting less-noisy comparison tensorizes under one-way messages only.

[Lines 115 to 131](papers/latin-sources/main.tex#L115-L131)  
The class entropy correction is e b(z/e)-2b(z), and the pooled mixed cells exhaust equality without changing the posterior law on the two pure blocks.

[Lines 133 to 138](papers/latin-sources/main.tex#L133-L138)  
Normality gives the lift counts and makes the public random coset offset recoverable from the degraded record.

[Lines 140 to 154](papers/latin-sources/main.tex#L140-L154)  
Transcript rectangles condition both independent local coins correctly. The leakage term comes only from the sender increments in the chain rule. A zero diagonal contribution alone is insufficient for zero intrinsic information.

## Boundary of the claim

The convex optimization applies to arbitrary class-preserving partitions. The stronger equivalence of secret-key rates uses the group structure. It leaves the quotient's numerical two-way rate to be determined.

## Scope of the verification

The two-way simulation uses normality and recovery of the public randomness. The intrinsic-information identity has a broader partition hypothesis.

## Model and boundary checks

The lower convex envelope at the uniform label law uses at most one posterior per dimension plus one. Bidirectional simulation additionally needs normality and recovery of the public offset from the degraded record.

## Additional checks

The supporting face for a uniform barycenter has dimension at most q-1, allowing q posterior points. The simulation uses normal subgroups, a stronger hypothesis than the one used for the convex envelope.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C221 | groups | Routine | Pass | [Replay](repro/receipts/groups/group-checks.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
