# Q16 / Mathematical review

Bessel inequalities and graph relaxations for two qubits

[Statement](Q16.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The maximum physical sum is three. The fully mixed state can give zero. Measuring the normalized sum before distribution and copying its classical sign into two output qubits attains the fair-ciphertext benchmark. The reduced graph figure $`81/25`$ is an upper certificate.

The maximum physical sum is three. The graph figures are $`18/5=3.6`$ and $`81/25=3.24`$. Only the first graph calculation includes a matching attainment statement here. The reduction to all qubit observables must also cover the two constant reflections omitted from the traceless corollary.

The reduced graph yields an upper bound. The squared-correlation budget and the overlap bound have different normalizations.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

The graph argument in the last section uses two independent rotations. Only the second receiver and the orthogonal row complement enter the second rotation. The 45-vertex result has matching primal and dual matrices. The reduced 24-vertex statement is an upper bound. Both rational verifiers are included in [Reproduction](REPRODUCE.md).

## [168 · A Clifford–Two-Qubit Correlation Inequality and Sharp Anticommuting MoE Bounds for All Binary Qubit Measurements](papers/two-qubits/main.pdf)

[TeX source](papers/two-qubits/main.tex)

[Lines 102 to 213](papers/two-qubits/main.tex#L102-L213)  
The two real Pauli subspaces have dimensions six and nine. Parseval gives factors eight on unordered imaginary pairs and four on the full real Gram matrix. Real Bessel then proves the homogeneous deficit term by term.

[Lines 215 to 281](papers/two-qubits/main.tex#L215-L281)  
The tangent at agreement one gives the disagreement coefficient only for traceless measurements.

[Lines 283 to 453](papers/two-qubits/main.tex#L283-L453)  
Reflection extremality acts one input at a time. The field congruence preserves the active term. When its penalty would be too large, weighted Cauchy gives the complementary regime, including the equality boundary.

[Lines 457 to 510](papers/two-qubits/main.tex#L457-L510)  
Trace the graph comparison separately. The two singular-value decompositions use the unused row complement and the other receiver. Only the larger graph has a matching lower certificate.

Further derivation in this text  
[Lines 480 to 481](papers/two-qubits/main.tex#L480-L481) · [Lines 483 to 498](papers/two-qubits/main.tex#L483-L498)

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

A counterexample using dimension three on one side cannot contradict a two-qubit result. Bounds for the graph relaxation, physical Bessel sum and density overlap concern three different optimizations.

## Scope of the verification

The physical sum, the graph bound with an equality construction and the second graph estimate answer separate optimization questions.

## Model and boundary checks

A primal and a dual matrix of ranks 27 and 18 with zero pairing certify the 45-vertex value. A feasible improvement of the reduced graph bound prevents inferring optimality of the rounded value. The correlation sum and the overlap bound have different normalizations.

## Additional checks

The physical Bessel bound uses both qubits. The two graph tests have different feasible spaces. The first includes a matching primal, while positive pivots at 81/25 certify only an upper bound in the reduced graph. Constant responses require the separate reduction.

### [two-qubits](papers/two-qubits/main.tex)

The 36 supported graph vertices each have 10 same-family and 3 opposite-family commuting neighbors. The trace and entry sum of the scaled primal are one and 18/5. Padding small K by a fresh qubit justifies the SVD rotations. The second certificate has 24 vertices.

### [spectral-stability](papers/spectral-stability/main.tex)

The rank-three compression of a traceless four-dimensional reflection has eigenvalues 1,-1,-a. Four biases of 5/6 and one of 2/3 give 29/9. The example concerns a marginal receiver and cannot be inserted as a joint-success strategy.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C153 | stability | Routine | Pass | [Replay](repro/receipts/stability/verify-clifford-stability.py.txt) |
| C177 | matrix | Routine | Pass | [Replay](repro/receipts/matrix/verify-correlations.py.txt) |
| C178 | correlation-audit | Routine | Pass | [Replay](repro/receipts/correlation-audit/verify-moe-correlation-bessel.py.txt) |
| C179 | correlation-audit | Routine | Pass | [Replay](repro/receipts/correlation-audit/verify-moe-qubit-padding.py.txt) |
| S010 | [Program](proofs/graph-svd.py) | Supplementary | Pass | [Replay](repro/receipts/Q16-graph-svd.txt) |
| S011 | [Program](proofs/graph-theta.py) | Supplementary | Pass | [Replay](repro/receipts/Q16-graph-theta.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
