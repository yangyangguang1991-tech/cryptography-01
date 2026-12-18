# Q24 / Mathematical review

Minimum operator Schmidt rank for Bell-sign guessing with independent sources

[Statement](Q24.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The full reflection and the coherent flip block have different reshaped ranks. Twice the numerator exceeds the denominator in each displayed score. The first witness has full ranks $`(4,4)`$ and the second has flip ranks $`(4,3)`$.

For coherent flip blocks, the minimal ordered rank pairs are $`(3,4)`$ and $`(4,3)`$. Both rank-three blocks together are excluded. Full reflections have a separate rank-four requirement on each side. Check the two independent minors and sum all sixteen outcome probabilities before comparing success to one half.

Simultaneous diagonalization applies to Hermitian reflections. The general unitary case requires an additional partial-transpose argument.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [096 · Control, rank and exact semidefinite programs for two-source Bell guessing](papers/matrix-control/main.pdf)

[TeX source](papers/matrix-control/main.tex)

[Lines 63 to 98](papers/matrix-control/main.tex#L63-L98)  
Adding coherent labels preserves the three moments when optimizing the sources. The polar reductions optimize a cross term and keep the diagonal norms fixed.

[Lines 100 to 155](papers/matrix-control/main.tex#L100-L155)  
At reversed control, Hermiticity propagates a common normal eigenbasis separately on each connected component. For a nonunitary compression the affine objective is essential.

[Lines 157 to 192](papers/matrix-control/main.tex#L157-L192)  
The two minors prove rank four directly and the signed interference uses a minus on the simultaneous flip.

[Lines 194 to 254](papers/matrix-control/main.tex#L194-L254)  
Compression on the support handles null directions. The fixed-input example changes when the label is supplied. Strict dual feasibility gives the last infimum.

## [068 · A selfadjoint flip block loses value in a two-source Bell guessing problem](papers/flip-block/main.pdf)

[TeX source](papers/flip-block/main.tex)

[Lines 64 to 125](papers/flip-block/main.tex#L64-L125)  
The fixed identification of the two label spaces defines self-adjointness of the flip. Dilating the contraction only changes the central source. The two projection normalizations give the factor sixteen.

[Lines 128 to 179](papers/flip-block/main.tex#L128-L179)  
The restored cross term is an identity after summing over rows. Both a row and a column of the contraction are needed.

[Lines 180 to 245](papers/flip-block/main.tex#L180-L245)  
Rounding the positive radical down increases the trial weights. The determinant test then includes each endpoint.

[Lines 247 to 288](papers/flip-block/main.tex#L247-L288)  
The four signed branch matrices have row sums one, one half, one half and one, giving joint moment three quarters.

## [135 · Exact Schmidt ranks for a Bell guessing advantage with coherent source labels](papers/schmidt-rank/main.pdf)

[TeX source](papers/schmidt-rank/main.tex)

[Lines 63 to 91](papers/schmidt-rank/main.tex#L63-L91)  
The two commuting flips determine the four entries of the isometry, including the minus sign on the last entry. The success norm therefore has denominator sixteen.

[Lines 93 to 106](papers/schmidt-rank/main.tex#L93-L106)  
One direction of control gives the column estimate, while having both ranks at most three preserves unitarity after the relevant partial transposes. Reversing the first reference Pauli pair supplies the minus sign.

[Lines 107 to 137](papers/schmidt-rank/main.tex#L107-L137)  
The minor saturates the smaller dimension bound. Independent enlargement uses a block span modulo the old span, so every requested increase is exact.

Further derivation in this text  
[Line 137](papers/schmidt-rank/main.tex#L137)

## Boundary of the claim

The result determines the onset of strict advantage in the two specified models. It leaves the unrestricted optimum above those thresholds open.

## Scope of the verification

The coherent flip construction permits either ordering of ranks three and four. A restriction to two rank-three blocks excludes both minimal cases.

## Model and boundary checks

Hermiticity yields simultaneous diagonalization of the reverse controls on each connected component. General unitary flip blocks need the separate transpose argument. Adding unused blocks changes rank while leaving the input support untouched.

## Additional checks

The isometric image has four equal norm contributions. After taking the adjoint the probability has denominator 16. In the obstruction the partial transpose reverses a single Pauli order. The full reflections and their off-diagonal unitaries have different rank constraints.

### [schmidt-rank](papers/schmidt-rank/main.tex)

The adjoint isometry gives the Frobenius formula with the minus sign on the double flip. In the obstruction the complete first source is transposed. The two off-diagonal unitaries have witness ranks four and three, with independent padding into unused coordinates.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C197 | control | Routine | Pass | [Replay](repro/receipts/control/check.py.txt) |
| C198 | control | Routine | Pass | [Replay](repro/receipts/control/fixed.py.txt) |
| C199 | control | Routine | Pass | [Replay](repro/receipts/control/independent.cjs.txt) |
| C200 | bell | Routine | Pass | [Replay](repro/receipts/bell/check.py.txt) |
| S017 | [Program](proofs/projections.py) | Supplementary | Pass | [Replay](proofs/projections.log) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
