# Q21 / Mathematical review

Odd-polynomial duality with one receiver fixed

[Statement](Q21.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Bob's fixed constant positive answers for the two Pauli tests give joint value $`1/2`$ for a maximally mixed referee, versus $`(1+1/\sqrt2)/2`$ for a free referee. The odd-polynomial dual gives twice the free-marginal optimum.

The defect of separate compression is $`PA(I-P)BP`$. Taking $`A=B`$ equal to the swap of two basis vectors and $`P`$ the first-coordinate projection gives defect $`P`$. Optimizing the opposite response must use one common marginal and its purification.

After adjoining the full third factor its local measurements preserve the subspace. This need not hold for referee factors or for the joint winning operator.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [099 · An exact odd-polynomial dual for anticommuting monogamy-of-entanglement games](papers/odd-dual/main.pdf)

[TeX source](papers/odd-dual/main.tex)

[Lines 69 to 115](papers/odd-dual/main.tex#L69-L115)  
Use the common purification before minimax. A singular marginal is handled by adding a positive scalar to it. Projecting the block constraint into the word algebra preserves positivity and both corners. Geometric averaging with the inverse image gives reciprocity.

[Lines 131 to 175](papers/odd-dual/main.tex#L131-L175)  
The variance estimate isolates the diagonal sample and the remaining deviations sum to its negative. The equiangular construction concerns the restricted certificate.

[Lines 177 to 245](papers/odd-dual/main.tex#L177-L245)  
The trace-norm iteration controls only a linear trial.

[Lines 250 to 283](papers/odd-dual/main.tex#L250-L283)  
Unequal first diagonal entries separate the two blocks. Full rank is generic on the connected balanced manifold, while only the actual game value is continuous.

Further derivation in this text  
[Line 283](papers/odd-dual/main.tex#L283)

## Boundary of the claim

The order of fixing, optimizing and compressing is part of the statement. The recovery on a nondegenerate locus does not imply continuity at every degenerate representation.

## Scope of the verification

Separate compressions lose the off-subspace term $`PA(I-P)BP`$. A swap on two basis vectors already demonstrates the defect.

## Model and boundary checks

For a singular marginal, add a positive scalar multiple of the identity and then pass to the limit. Compressing letters before multiplying would omit paths that leave and return to the support. The recovery statement needs the stated signature and multiplicity assumptions.

## Additional checks

One purification realizes each optimized opposite response on the given marginal. The trace projection preserves the block inequality, and geometric averaging produces reciprocal corner variables. Generic recovery requires a balanced enlargement before passage to the supremum.

### [odd-dual](papers/odd-dual/main.tex)

The corner Schur complement bounds the reciprocal conjugate. Its geometric mean with the original majorant is feasible and decreases the objective. Continuity uses the fixed correct projector of the other party, giving a half-weighted norm bound independent of its dimension.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C192 | example | Routine | Pass | [Replay](repro/receipts/example/q21.py.txt) |
| S012 | [Program](proofs/quadratic.py) | Supplementary | Pass | [Replay](repro/receipts/Q21-quadratic.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Finite scope check

Run `python -I -B proofs/scope.py` in this entry folder. The [calculation](proofs/scope.py) uses only the Python standard library. Compare its output with the [reference values](proofs/scope.json). This check illustrates a condition in the argument. The claim and proof are in the local papers.
