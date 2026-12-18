# F17 / Mathematical review

Single-prover parallel repetition and arbitrary rewards

[Statement](F17.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The exclusive-or values use three equally likely marks. The interval comparison is uniform over independent tests. Convexity assumes arbitrary private mixing by the prover, or closure over finite fair-coin budgets.

The three probabilities $`1-u,l,u-l`$ sum to one. Choosing a one on every free coordinate gives independent success probabilities $`u`$ and maximizes every increasing reward. For a nonmonotone set that vertex need not be the best choice on the face.

Fixing the prover tape and public history gives the required product constraint before the affine backward induction.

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

Independence of verifier experiments and the single-prover model matter. General rewards require the full set comparison. This argument does not solve multiprover parallel repetition.

## Scope of the verification

Independent tapes give a rectangular conditional law at a fixed public history. A nonmonotone payoff may distinguish coordinated and separate responses.

## Model and boundary checks

Conditioning on the source and prover tapes gives a product of constraints on verifier tapes. This permits successive affine optimization. Arbitrary randomization and the closure of bounded fair-bit strategies should be distinguished from exact bounded implementation.

## Additional checks

Given independent questions, each conditional acceptance probability has a local maximum. Coupling with independent uniforms proves domination for every increasing payoff. A general payoff needs the conditional feasible sets instead.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C043 | payoffs | Routine | Pass | [Replay](repro/receipts/payoffs/verify-repetition.py.txt) |
| C044 | payoffs | Routine | Pass | [Replay](repro/receipts/payoffs/verify-codes.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
