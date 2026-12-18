# A06 / Mathematical review

Optimal perturbation by one opposite-sign swap of majority

[Statement](A06.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Exactly one exchange is made under a permutation-invariant mask independent of the input. When the endpoints lie in the same face their contributions cancel. Repeated exchanges would need control of the changed function.

A shared face is unchanged by the two opposite edits. In the antipodal average its possible extra contribution has sign fixed by $`|D-2|+|D+2|-2|D|\ge0`$. The empty view is treated separately. At full revelation all balanced edits give the same bias.

The argument for each mask precedes the use of permutation invariance. Identical single-bit marginals would not suffice for the last comparison.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [049 · Antipodal pairing on observed faces](papers/face-edits/main.pdf)

[TeX source](papers/face-edits/main.tex)

[Lines 81 to 88](papers/face-edits/main.tex#L81-L88)  
Averaging the two antipodal alternatives works on distinct faces by sign symmetry. On a shared face it is the second difference of absolute value. The same boundary orbit optimizes every mask density including the endpoints.

[Lines 90 to 100](papers/face-edits/main.tex#L90-L100)  
Adding the two linear forms fixes the sign of all equal pairs on a face. The extra threshold bit converts the mean into a first-level coefficient. The cubic upper bound applies because the lift is odd. The erasure conjecture enters only as a hypothesis.

## Boundary of the claim

Gopi's boundary construction and the five-dimensional counterexample of Ivanisvili and Xie precede this comparison. It concerns exactly one exchange. It does not optimize arbitrary balanced truth tables. The finite program also compares small dimensions to a larger majority.

## Scope of the verification

Uniform marginal reveal probabilities alone do not give the symmetry used in the last step. The mask is independent of the signs and invariant under coordinate permutations.

## Model and boundary checks

An edit toward the boundary can be compared separately on each mask. Identifying all boundary points subsequently requires permutation symmetry. The later stability identity makes the stronger assumption of independent coordinate retention.

## Additional checks

A shared exposed face receives zero net change from the original exchange. The average of the two antipodal exchanges has nonnegative gain there. With a nonempty mask the antipodal pair always occupies distinct faces. Lowering the signed sum to one can only increase this gain.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C012 | edits | Routine | Pass | [Replay](repro/receipts/edits/verify-majority-edits.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Exact example

Compare independent and fixed-size revealing masks for three-bit majority. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.
