# Q17 / Mathematical review

Partial transpose and entanglement needed for violations

[Statement](Q17.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The fourth-power vector inequality is independent of the prior. Uniformity enters in passing to the joint-score expression. The three-qubit example has negative partial transposes on both marginal cuts at a key count where no advantage is possible.

The joint success effect is dominated in operator order by either one-player success effect for each question. Thus one positive-partial-transpose marginal is enough for the upper bound. Negativity on both cuts is necessary for excess success. It is not established as sufficient.

A partial transpose reverses product order. Either relevant marginal suffices. The low-key dimension application uses [CRY-01-Q11](https://github.com/yangyangguang1991-tech/cryptography-01/blob/main/entries/Q11/article.pdf).

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [031 · Two disagreement bounds and a partial-transpose test](papers/correlation-tests/main.pdf)

[TeX source](papers/correlation-tests/main.tex)

[Lines 81 to 95](papers/correlation-tests/main.tex#L81-L95)  
Commutator cancellation is between half-sum and half-difference, with an inequality for nondilated contractions. Real Bessel bounds the column norm squared by twice the support dimension. Keeping the quadratic disagreement term gives the strict rank obstruction.

[Lines 97 to 99](papers/correlation-tests/main.tex#L97-L99)  
The scaled input costs $`2rd+2d_2`$. Jensen gives a coefficient below one at seven. The real image loses one scalar dimension. For qutrits $`15\le2\sqrt K`$ starts at 57. Smaller keys require the separate finite bounds.

[Lines 101 to 106](papers/correlation-tests/main.tex#L101-L106)  
Reversing Bob's factors negates the commutators. Expanding the two squares leaves the PSD contraction residual. Positivity on just one marginal suffices.

## [043 · An entanglement lower bound from correlations with anticommuting measurements](papers/entanglement/main.pdf)

[TeX source](papers/entanglement/main.tex)

[Lines 65 to 118](papers/entanglement/main.tex#L65-L118)  
Reversing ordered Clifford products supplies the parity phase in the doubled expectation. Parseval controls the sum of squared parity coefficients.

[Lines 119 to 143](papers/entanglement/main.tex#L119-L143)  
Bounding each opposite trace before summing over multiplicities does not require its letters to commute. The two separable mixture indices must be independent.

[Lines 145 to 176](papers/entanglement/main.tex#L145-L176)  
Tilt after spectral measurement and divide by block length before taking the infima. The fourth-power coefficient follows at half the squared correlation. Purifying and dephasing gives the entropy cap.

## [153 · Spectral Stability of Sharp Clifford Overlap and a Three-Dimensional Memory Obstruction](papers/spectral-stability/main.pdf)

[TeX source](papers/spectral-stability/main.tex)

[Lines 84 to 132](papers/spectral-stability/main.tex#L84-L132)  
The two real orthogonal systems are tested separately. Independent fourth roots remove the unreversed cross terms.

[Lines 134 to 185](papers/spectral-stability/main.tex#L134-L185)  
A largest eigenvector bounds the deficit through the remaining mass. A chirality sector supplies a sharp two-dimensional example.

[Lines 187 to 258](papers/spectral-stability/main.tex#L187-L258)  
Bounding the tail by the second eigenvalue controls the trace norm, with the factor of two for lost and restored mass.

[Lines 260 to 342](papers/spectral-stability/main.tex#L260-L342)  
The rank-three example has compression spectrum one, minus one and minus the omitted expectation. Its biases concern a single receiver.

## Boundary of the claim

The converse implication from two negative partial transposes to a winning strategy is unavailable. Entanglement of formation, relative entropy and regularized Rains quantities are separate measures with separate hypotheses. The fourth-power inequality holds without a prior. Uniformity enters when deducing a bound in terms of the uniform joint score. No corresponding fourth-power bound for the regularized Rains quantity is asserted.

## Scope of the verification

The weighted input bound is $`2rd+2d_2`$. In the dimension argument Jensen's coefficient is below one at seven. The remaining small key counts require finite estimates.

## Model and boundary checks

Partial transposition reverses one receiver product and cancels the mixed terms. Either positive-partial-transpose marginal suffices because each individual success effect bounds joint success from above. The entanglement estimate allows correlations between copies.

## Additional checks

The winning event projects into either one-player success event. The PPT bound on that marginal then suffices. Negativity on both cuts is necessary for excess success, with no converse obtained from the same argument.

### [spectral-stability](papers/spectral-stability/main.tex)

The rank-three compression of a traceless four-dimensional reflection has eigenvalues 1,-1,-a. Four biases of 5/6 and one of 2/3 give 29/9. The example concerns a marginal receiver and cannot be inserted as a joint-success strategy.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C153 | stability | Routine | Pass | [Replay](repro/receipts/stability/verify-clifford-stability.py.txt) |
| C180 | rains | Routine | Pass | [Replay](repro/receipts/rains/verify-frontier.py.txt) |
| C181 | rains | Routine | Pass | [Replay](repro/receipts/rains/verify-resource-rates.py.txt) |
| C182 | partial | Routine | Pass | [Replay](repro/receipts/partial/partial.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
