# Q20 / Mathematical review

Finite groups, alternating groups and matrix cubes

[Statement](Q20.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Uniform counting on the binary cube gives independent bits. Equal mass on $`00`$ and $`11`$ correlates them. The product identity at odd length holds pointwise under either weighting.

The girth bound depends on the finite word lengths being tested. The approximating group can therefore change across the supremum. The exterior-power and cube formulations preserve the optimization in the limit over dimensions and supply no universal finite dimension cutoff.

The bits range over the full cube and are independent under uniform counting. Optimized vertex weights can correlate them. For odd $`K`$ the induced signs have product one at every vertex. The exterior-square map intertwines the winning operator.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [055 · Transport of a guessing game to finite groups and matrix cubes](papers/finite-models/main.pdf)

[TeX source](papers/finite-models/main.tex)

[Lines 81 to 96](papers/finite-models/main.tex#L81-L96)  
The two directions of the sphere matching have equal cost, yielding genuine involutions after doubling. Polar correction tends to identity at fixed d. The regular embedding intertwines left actions. The finite quotient is enlarged by a parity coordinate and a truncated word action before pullback.

[Lines 98 to 100](papers/finite-models/main.tex#L98-L100)  
Two disjoint copy differences embed the tensor product into the antisymmetric space for the sum and product of menus.

[Lines 102 to 121](papers/finite-models/main.tex#L102-L121)  
The trace norm is concave in the density via its order interval. Twirling separates the even cube. The edge norm counts both directions and the factor two cancels the score normalization. At odd rank the central sectors differ by a global sign. A zero-weight coordinate costs nothing and the slices have equal optima.

## [155 · An exact small-block reduction for equiangular spinor strategies in anticommuting monogamy games](papers/spinor/main.pdf)

[TeX source](papers/spinor/main.tex)

[Lines 70 to 181](papers/spinor/main.tex#L70-L181)  
The common rotation is on the label index. Transposed right multiplication accounts for the extra parity in the second child coupling.

[Lines 183 to 259](papers/spinor/main.tex#L183-L259)  
Singlet reversal contributes one minus per singlet. Spin multiplicities and the two equivalent parity sectors together recover the entire dimension.

[Lines 261 to 306](papers/spinor/main.tex#L261-L306)  
Endpoint representations can drop one chirality, so optimize over the realization retaining both.

[Lines 308 to 374](papers/spinor/main.tex#L308-L374)  
For the even isotropic frame the zero and two eigenvalues of T form an attaining pair. This scalar identity cannot be reused with the chirality terms. Numerical grids give no upper certificate.

## Boundary of the claim

The optimization remains a supremum over growing representations. No uniform finite dimension, convergence rate for all strategies or finite stopping algorithm is inferred. The bits range over the full cube and are independent under uniform counting. Optimized vertex weights can correlate them. For odd $`K`$ the induced signs have product one at every vertex. The exterior-square map intertwines the winning operator.

## Scope of the verification

The finite group may depend on the tested word length. The approximation argument gives a supremum over such choices.

## Model and boundary checks

Fix dimension before approximating by permutations. The exterior-square map intertwines the total winning operator. Compression need not preserve products. For odd key counts the auxiliary zero-weight key permits sector sign changes without imposing independence on the original signs.

## Additional checks

Finite girth is chosen after the tested word lengths. The embedding and exterior-power sector retain a supremum as the dimensions vary. Neither a fixed group nor the spinor example supplies a uniform cutoff.

### [spinor](papers/spinor/main.tex)

The square identity uses the shifted operator T-I on the full even frame. The even spectrum stays at distance at least one from the shift, with the zero and two sectors coupled. The chirality term prevents reusing this Casimir identity for the odd child.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C186 | matrix-cube | Routine | Pass | [Replay](repro/receipts/matrix-cube/verify-cube.py.txt) |
| C187 | matrix-cube | Routine | Pass | [Replay](repro/receipts/matrix-cube/verify-polar.py.txt) |
| C188 | matrix-cube | Routine | Pass | [Replay](repro/receipts/matrix-cube/verify-spin.py.txt) |
| C189 | matrix-cube | Routine | Pass | [Replay](repro/receipts/matrix-cube/verify-volume.py.txt) |
| C190 | pauli | Routine | Pass | [Replay](repro/receipts/pauli/check-spins.py.txt) |
| C191 | exterior | Routine | Pass | [Replay](repro/receipts/exterior/exterior.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Finite scope check

Run `python -I -B proofs/scope.py` in this entry folder. The [calculation](proofs/scope.py) uses only the Python standard library. Compare its output with the [reference values](proofs/scope.json). This check illustrates a condition in the argument. The claim and proof are in the local papers.
