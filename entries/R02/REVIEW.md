# R02 / Mathematical review

Closed form for intrinsic information of Latin-square sources

[Statement](R02.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Below unit cross weight the optimal construction can erase the flags without making the classes independent. Pooling a fraction $`1/x`$ of each cross label yields independent classes in the pooled slice for $`x\ge1`$.

At $`t=1/2`$ the binary entropy equals one, so the two branches of the class term agree. The remaining information is $`\log_2(q)/4`$. At zero mixed weight the formula gives $`1+\log_2(q)/2`$, as expected from a shared class bit and the heavy diagonal.

At zero mass use a continuous extension. Null conditioning events do not require dividing by zero. The rate expression is an upper bound.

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

For four letters at $`x\ge1`$ the answer is $`1/[2(1+x)]`$. This is a key-rate upper bound. Its strict positivity cannot decide distillability.

## Scope of the verification

The two within-class entropy terms cancel. At zero parameter the stated merging weight is one. Positivity of intrinsic information alone gives no positive-rate conclusion.

## Model and boundary checks

The posterior class table can be asymmetric. A binary symmetric entropy identity would omit a correction term. The zero-cross case follows by continuity. A positive intrinsic-information bound alone does not imply a positive key rate.

## Additional checks

The two diagonal classes have identical mass. Their label entropies cancel, and the positive even-power series bounds the class term on the lower interval. At the join the two erasure prescriptions coincide.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C209 | latin | Routine | Pass | [Replay](repro/receipts/latin/verify-entropy.py.txt) |
| C210 | latin | Routine | Pass | [Replay](repro/receipts/latin/verify-latin.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
