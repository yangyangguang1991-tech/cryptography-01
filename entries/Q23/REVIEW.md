# Q23 / Mathematical review

Local changes, transfer between subgames and disagreement bounds

[Statement](Q23.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Substitution of Botteron's 76-key result into the subset inequality gives a bound below $`5/9`$ from 110 keys. The 65,536-key calculation is an independent certificate about the power of the truncated method.

Expanding both readout changes produces a mixed term from the product of the changes. Vanishing separate gains cannot eliminate it. In the parity realization the reordered generators acquire a sign $`(-1)^m`$, so anticommutation requires an odd number of copies.

A signed moment transfer retains its feasibility requirements. Odd-copy equality needs common keys and conditional uniformity.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [092 · Subgame bounds, local changes and odd parity](papers/local-variations/main.pdf)

[TeX source](papers/local-variations/main.tex)

[Lines 81 to 92](papers/local-variations/main.tex#L81-L92)  
The response operator is Hermitian by cyclicity on traced factors. Equality on its positive and negative eigenspaces fixes the effect there. The simultaneous term has coefficient one. A fair marginal alone does not imply unilateral neutrality, so the example specifies a product source.

[Lines 94 to 96](papers/local-variations/main.tex#L94-L96)  
The covering inequality needs nonnegative scores and universal restricted optima.

[Lines 98 to 105](papers/local-variations/main.tex#L98-L105)  
A proper nonempty subset cancels only because of conditional uniformity. Odd powers preserve the Clifford relations and sector weights are independent of the sign. This is a common-key parity statement.

Further derivation in this text  
[Line 92](papers/local-variations/main.tex#L92)

## [163 · Finite-key transfer and moment obstructions in anticommuting monogamy games](papers/transfer-moments/main.pdf)

[TeX source](papers/transfer-moments/main.tex)

[Lines 81 to 137](papers/transfer-moments/main.tex#L81-L137)  
Subset averaging uses ordered pairs of distinct indices and exact idempotence. The common-component construction saturates the resulting bound only as a projection problem.

[Lines 139 to 234](papers/transfer-moments/main.tex#L139-L234)  
The 100-key datum violates the inferred constraint. Pair each residual word with its own signed square. A concave spectral polynomial positive at both ends excludes the closed interval.

[Lines 237 to 306](papers/transfer-moments/main.tex#L237-L306)  
Dimension saturation is needed for the positive third-level point, whereas a single negative compressed square rules out its extension.

[Lines 311 to 342](papers/transfer-moments/main.tex#L311-L342)  
Pairwise intersection of the thickened segments follows from the two cross pairings.

[Lines 344 to 432](papers/transfer-moments/main.tex#L344-L432)  
The cap localizer and Schur extraction precede transfer. No moment point is interpreted as a physical state.

Further derivation in this text  
[Lines 156 to 160](papers/transfer-moments/main.tex#L156-L160) · [Lines 258 to 268](papers/transfer-moments/main.tex#L258-L268)

## [103 · A Sharp Clifford Overlap Tradeoff and Bounds with One Bounded Quantum Memory](papers/overlap/main.pdf)

[TeX source](papers/overlap/main.tex)

[Lines 64 to 185](papers/overlap/main.tex#L64-L185)  
Real Bessel applied twice gives the complex deficit. Parseval on Hermitian matrices needs the transpose of the coefficient array.

[Lines 187 to 233](papers/overlap/main.tex#L187-L233)  
Compression to the occupied memory preserves binary contractions.

[Lines 235 to 317](papers/overlap/main.tex#L235-L317)  
Phase averaging gives the complementary purity inequality. A two-dimensional chirality block saturates it for three or more generators. The two-generator upper bound uses the negative squared Y coefficient.

[Lines 319 to 388](papers/overlap/main.tex#L319-L388)  
Equality forces antipodal expectation vectors. Orthogonal real and imaginary cross directions then give the invariant Pauli support.

## [108 · An exact parity representation of the Pauli guessing game and a constant gap for bounded-degree Majorana products](papers/parity-representation/main.pdf)

[TeX source](papers/parity-representation/main.tex)

[Lines 62 to 115](papers/parity-representation/main.tex#L62-L115)  
Left and right insertions have different phases. The reversed order of the parity factors supplies the cross sign. Tracelessness is needed when converting to uniform ciphertexts.

[Lines 117 to 157](papers/parity-representation/main.tex#L117-L157)  
In the all-equal basis blocks both single moments come from diagonal labels. The cross terms give the extra gain only with the indicated phase convention.

[Lines 159 to 203](papers/parity-representation/main.tex#L159-L203)  
Appending one common vertex to odd words corrects the intersection rule. Tensoring the sign matrix with the identity and applying Cauchy--Schwarz gives the incidence obstruction.

## Boundary of the claim

These necessary conditions do not characterize global optimality. The parity sign is positive at even length. Numerical failure to improve a local strategy supplies no proof. Independent keys or a nonuniform law within a parity class require a separate argument.

## Scope of the verification

The mixed variation survives the two unilateral tests. The parity encoding uses a common key and a uniform sign string at fixed product. S020 verifies the endpoint improvement with rational arithmetic.

## Model and boundary checks

The label expansion tests 176 coefficients per certificate. The 4,096-key example passes the linear constraints but has a negative fourth-order square. In the odd case equal labels must still carry signs sampled under the specified product constraint.

## Additional checks

Expansion of a simultaneous change leaves a bilinear term with the referee identity. The product-state example has zero unilateral gains. Parity averaging cancels the proper nonempty subsets, and anticommutation survives exactly at odd multiplicity.

### [local-variations](papers/local-variations/main.tex)

Both effects start at one half against a fair referee on a product state. Fixing the other leaves each unilateral contribution constant at one quarter, while a joint deterministic plus answer gains one quarter. This checks the mixed term and its sign.

### [transfer-moments](papers/transfer-moments/main.tex)

The numbers of reduced rows at lengths through two and three are $`3K^2+1`$ and $`4K^3-3K^2+2K+1`$. Averaging each positive reconstructed block suffices at level two. For level three the primitive images need full multiplicity, verified by the weighted dimension sum.

### [overlap](papers/overlap/main.tex)

Nonzero eigenvectors of a density give weighted real Bloch vectors. In the nontrivial equality branch the real and imaginary interference directions are orthonormal and both normal to the common axis. A reflecting compression cannot leak out of its support.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C124 | incidence | Routine | Pass | [Replay](repro/receipts/incidence/check.py.txt) |
| C165 | memory-audit | Routine | Pass | [Replay](repro/receipts/memory-audit/verify-clifford-overlap.py.txt) |
| C166 | memory-audit | Routine | Pass | [Replay](repro/receipts/memory-audit/verify-clifford-memory.py.txt) |
| C172 | networks | Routine | Pass | [Replay](repro/receipts/networks/verify-local-rows.py.txt) |
| C173 | networks | Routine | Pass | [Replay](repro/receipts/networks/verify-moments.py.txt) |
| C174 | networks | Routine | Pass | [Replay](repro/receipts/networks/verify-tree-parity.py.txt) |
| C175 | networks | Routine | Pass | [Replay](repro/receipts/networks/verify-parity-coupling.py.txt) |
| C195 | rewire | Routine | Pass | [Replay](repro/receipts/rewire/verify-rewiring.py.txt) |
| C196 | sector-transfer | Routine | Pass | [Replay](repro/receipts/sector-transfer/nov19-sector-average-check.py.txt) |
| D031 | sector-transfer | Extended | Pass | [Replay](repro/receipts/sector-transfer/nov19-center-independent-large.py.txt) |
| D032 | sector-transfer | Extended | Pass | [Replay](repro/receipts/sector-transfer/nov19-center-independent-extended.py.txt) |
| D033 | single-sos | Extended | Pass | [Replay](repro/receipts/single-sos/verify-moe-degree4-sos.py.txt) |
| S013 | [Program](proofs/support/check.py) | Supplementary | Pass | [Replay](repro/receipts/Q23-check.txt) |
| S020 | [Program](proofs/endpoint.py) | Supplementary | Pass | [Replay](repro/receipts/S020-recalculation.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
