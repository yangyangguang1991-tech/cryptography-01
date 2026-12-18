# F18 / Mathematical review

Exponential advantage of joint answers and the critical window

[Statement](F18.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The transition describes a maximum over acceptance sets of fixed cardinality. The disjoint-pair example can fall below it. The finite dual-word sum bounds failure from above and has minimum nonzero weight 51.

With $`j`$ free bits there are $`2^{m-j}`$ forced patterns. An accepted set of size $`2^{m-r}`$ can cover at most the fraction $`\min(1,2^{j-r})`$. Averaging over the free coordinates explains why exponential estimates away from the threshold do not determine the critical window.

The critical window is for a maximum over accepting sets of prescribed size. It is not a lower bound for each set of that size.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [105 · What single-test acceptance probabilities determine in classical parallel verification](papers/parallel-outcomes/main.pdf)

[TeX source](papers/parallel-outcomes/main.tex)

[Lines 62 to 88](papers/parallel-outcomes/main.tex#L62-L88)  
Fix the prover coins before conditioning. Transcript consistency then factors across tapes. Separate affinity at verifier moves and interval inclusion at prover moves bound every payoff. A separating functional gives the upper law inclusion.

[Lines 89 to 91](papers/parallel-outcomes/main.tex#L89-L91)  
Opposite strict preferences on two positive faces defeat each fixed replacement.

[Lines 93 to 118](papers/parallel-outcomes/main.tex#L93-L118)  
The forced syndrome is uniform modulo the star columns. Zero filling attains the Fourier upper bound simultaneously. In the critical window the geometric rank loss is bounded by twice the maximum atom.

[Lines 120 to 130](papers/parallel-outcomes/main.tex#L120-L130)  
The number of nonzero dual words avoiding all stars bounds twice the joint failure. The matrix hash only fixes an instance.

## Boundary of the claim

Failure refers to missing a joint acceptance set. It does not mean the union of single-test rejections. Coordinatewise increasing rewards have a different product law. For $`m=6r`$ and $`\alpha=1/3`$, require equality within $`r`$ disjoint pairs. The correct size holds, yet the coordinated value is $`(7/9)^r`$ since a pair fails precisely on opposite forced signs.

## Scope of the verification

The critical window concerns a maximum at fixed cardinality. Pairwise equality on disjoint coordinates gives $`(7/9)^r`$ at $`m=6r`$ and $`\alpha=1/3`$ even below the threshold.

## Model and boundary checks

The projection bound maximizes over acceptance sets of the given size. The critical-window statement does not give a uniform lower bound for every set. Pairwise equality constraints on disjoint pairs illustrate this distinction.

## Additional checks

Condition on the free coordinates. A fixed accepted word matches the remaining forced signs with the probability of one forced pattern. Counting the covered patterns gives the converse, and random accepted sets yield the opposite side of the transition.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C043 | payoffs | Routine | Pass | [Replay](repro/receipts/payoffs/verify-repetition.py.txt) |
| C044 | payoffs | Routine | Pass | [Replay](repro/receipts/payoffs/verify-codes.py.txt) |
| S028 | [Program](proofs/example.py) | Supplementary | Pass | [Replay](repro/receipts/S028-recalculation.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
