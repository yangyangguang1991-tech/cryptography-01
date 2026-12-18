# R08 / Mathematical review

Information revealed by a public interactive transcript

[Statement](R08.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The transcript bound uses the factorization at a fixed message prefix under the coarse conditioning. Coarsening each party separately preserves the needed independence. The endpoint $`a=1/8`$ corresponds to $`x=1`$.

The information cost conditions on the coarse word $`U^n`$. It constrains the public discussion while allowing the original word in the final key. Dividing the sublinear cost by $`n`$ makes its rate vanish. The boundary $`a=1/8`$ corresponds to $`x=1`$, where strictness is lost.

The restriction controls public leakage given the coarse input. Final extraction can use original letters, including at the zero-rate endpoint.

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

The complete letters may be reused at extraction. The restriction applies to public discussion. The interval $`1/8\le a<\sqrt2/8`$ admits an unrestricted positive-rate witness.

## Scope of the verification

The fixed public history leaves a rectangular event conditional on the auxiliary word. The message-by-message argument assumes the stated leakage restriction.

## Model and boundary checks

Fix the public prefix before applying the rectangle decomposition. The conditional information budget is charged to the specified speaker during discussion. The original local observations remain available for extraction.

## Additional checks

At x=1 the merged test loses strictness. The information charge conditions on the coarse data of the speaking party and still allows the original letters in the final key. Dividing by blocklength rules out a positive rate under the stated restriction.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C219 | discussion | Routine | Pass | [Replay](repro/receipts/discussion/discussion-checks.py.txt) |
| C220 | coarse | Routine | Pass | [Replay](repro/receipts/coarse/coarse-checks.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
