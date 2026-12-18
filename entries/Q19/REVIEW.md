# Q19 / Mathematical review

Several receivers and the nonsignalling relaxation

[Statement](Q19.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The joint law is constructed on every question tuple. Matching the necessary subset inequalities in this assemblage model gives no local quantum implementation. The single-receiver characterization in the shared paper is for budget two.

Use distinct receivers for the distinct questions defining the largest-coordinate constraint. Equal questions in the attaining assemblage must carry consistent signs. For uniform weights, symmetrization and the Euclidean constraint permit the common coordinate $`1/\sqrt{\min(R,K)}`$.

A free referee marginal and a fixed maximally mixed marginal give different feasibility tests. Repeated questions must respect the same marginal.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [119 · Two sharp bias regions for anticommuting measurements](papers/prediction-balls/main.pdf)

[TeX source](papers/prediction-balls/main.tex)

[Lines 81 to 113](papers/prediction-balls/main.tex#L81-L113)  
In the realified Hilbert space Bessel costs two except for diagonal matrix elements, where the imaginary part vanishes. Reversing each diagonal merge by a plane rotation is legitimate because the extremal row has no off-diagonal entries. The central triple product removes all generators outside the plane on compression. The transposed observables are contractions, including the separately treated zero case.

[Lines 115 to 132](papers/prediction-balls/main.tex#L115-L132)  
Distinct keys must be assigned to distinct receivers for the ball constraint. Removing the last occurrence of a key sums two signs, whereas removing a duplicate forces a unique answer. Both give the correct marginal, proving the full extension.

## Boundary of the claim

The construction specifies an assemblage on every question tuple. It need not arise from local quantum measurements. Additional extendibility or pair-sampling requirements change the comparison.

## Scope of the verification

The largest-coordinate constraint uses different receivers. Repeated questions in the attaining strategy must have consistent outputs.

## Model and boundary checks

On deleting a repeated question only one sign remains consistent. On deleting a unique question the two opposite signs cancel. The argument for dropping a classical label changes if the referee marginal is required to be maximally mixed.

## Additional checks

Use a different receiver for each distinct question when bounding the Euclidean norm. In the construction repeated questions must have consistent signs. Summing a new distinct sign removes precisely its term and doubles the normalization.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C185 | example | Routine | Pass | [Replay](repro/receipts/example/q19.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
