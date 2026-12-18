# Q33 / Mathematical review

Rational reflections on the original ciphertext

[Statement](Q33.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The sign of the refined comparison changes between 217 and 218. This is a cutoff for the displayed refinement. Botteron's range begins at 205 and the separate finite witnesses here begin at 179.

The benchmark comparison on the large-key branch has numerator $`(7K+128)^2-12544K`$. It changes sign between 217 and 218 and is increasing thereafter. The constant $`17/32`$ on its own ties at 256. The block size 48 refers to a readout, not the entire encoding space.

The rational implementation and four-moment correction are distinct from the existence of a violation. The corrected comparison changes sign from 217 to 218.

[Botteron](https://arxiv.org/abs/2612.27196v1) gives the same pointwise $`17/32`$ score in Theorem 3.1 and violations from 205 keys in Theorem 4.2. Our focus is the real rational implementation and its four-moment correction. We claim no priority for a counterexample.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [127 · An explicit counterexample to the anticommuting monogamy bound](papers/rational-reflections/main.pdf)

[TeX source](papers/rational-reflections/main.tex)

[Lines 72 to 118](papers/rational-reflections/main.tex#L72-L118)  
The phase of the controlled word removes the extra generator. Pull back the joint transition separately, since compressing a product need not multiply compressions.

[Lines 120 to 167](papers/rational-reflections/main.tex#L120-L167)  
The order-four orthogonal blocks yield Hermitian reflections after dilation. Pairing their entries against the maximally entangled label gives the same four branch sums.

[Lines 169 to 205](papers/rational-reflections/main.tex#L169-L205)  
The center compression removes the unexcited component. The single-site projection supplies the extra squared-over-mean term and the final polynomials are positive starting at 218.

## [026 · Two complementary sources give a joint guessing probability of 17/32 for Clifford encryption](papers/complementary-labels/main.pdf)

[TeX source](papers/complementary-labels/main.tex)

[Lines 78 to 133](papers/complementary-labels/main.tex#L78-L133)  
Check the orthogonal three by three blocks and the two imaginary signs. The joint matrix has entry sum three for each fixed bit pair.

[Lines 135 to 185](papers/complementary-labels/main.tex#L135-L185)  
Different peripheral factors can be contracted separately despite the shared center. Orthogonality of the one-leaf perturbations kills all off-diagonal terms. Dropping the remaining positive projection gives the claimed gain.

[Lines 186 to 232](papers/complementary-labels/main.tex#L186-L232)  
The string reflections implement right multiplication. Complex conjugation on the entangled input and separate summands realize the identical-tuple convention.

## [038 · Direct Clifford splitting and an exact memory curve for coherent branch states](papers/direct-encoding/main.pdf)

[TeX source](papers/direct-encoding/main.tex)

[Lines 72 to 108](papers/direct-encoding/main.tex#L72-L108)  
Separate the last residual sign sector for odd tuples. Computing the double transition avoids multiplying compressions.

[Lines 110 to 152](papers/direct-encoding/main.tex#L110-L152)  
The label rank calculation uses the full spin input. Zero trace for odd words uses the extra generator. Each retained bit of the peripheral word doubles the corresponding Charlie block count.

[Lines 153 to 198](papers/direct-encoding/main.tex#L153-L198)  
A sector of at least average score fits both budgets. The incidence estimate applies even with unequal support sizes by using their union size. The full layers attain the eigenvalue.

[Lines 199 to 209](papers/direct-encoding/main.tex#L199-L209)  
Spectral signs preserve the required flips.

## [010 · Sparse matrices between Boolean layers and the spectral profile of Johnson graphs](papers/boolean-layers/main.pdf)

[TeX source](papers/boolean-layers/main.tex)

[Lines 72 to 109](papers/boolean-layers/main.tex#L72-L109)  
Conditional bit entropies sum to at most the joint entropy. On the lower branch the inverse binary entropy is convex. The concave composite $`c(r)=\sqrt{x(r)(1-x(r))}`$ with $`x(r)=H_2^{-1}(r)`$ gives the cube estimate with factor two.

[Lines 110 to 146](papers/boolean-layers/main.tex#L110-L146)  
The commutator ensures normalized steps exist on both sides until the asserted depth. The sine eigenvector cancels that factor of two. The entrywise path domination needs only nonnegative input.

[Lines 148 to 194](papers/boolean-layers/main.tex#L148-L194)  
The two blocks use opposite density biases. Biregularity gives the geometric mean of degrees. A bounded loss of classes at the ends of the growing window is negligible.

## Boundary of the claim

This is a shorter realization of the same candidate counterexample family. The block order 48 excludes the ciphertext and other registers. The refined inequality here does not account for the distinct 179-key witness.

## Scope of the verification

The large-key comparison crosses between 217 and 218. Its monotonicity on that branch does not identify the first violation among all strategies.

## Model and boundary checks

Cross terms between distinct leaves vanish by contraction on an untouched leaf. The integer comparison changes sign between 217 and 218. This finite correction and the constant-score comparison have different crossing points.

## Additional checks

At scale 12544K the refined comparison reduces to $`(7K+128)^2-12544K`$. The signs at 217 and 218 are opposite and the difference increases thereafter. The order 48 refers to the measurement blocks only.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C123 | basis | Routine | Pass | [Replay](repro/receipts/basis/verify.py.txt) |
| C125 | benchmark | Routine | Pass | [Replay](repro/receipts/benchmark/benchmark.py.txt) |
| C131 | reflection | Routine | Pass | [Replay](repro/receipts/reflection/verify_clifford.py.txt) |
| C132 | reflection | Routine | Pass | [Replay](repro/receipts/reflection/verify_gain.py.txt) |
| C133 | reflection | Routine | Pass | [Replay](repro/receipts/reflection/verify_physical.py.txt) |
| C134 | memory | Routine | Pass | [Replay](repro/receipts/memory/check.py.txt) |
| C135 | memory | Routine | Pass | [Replay](repro/receipts/memory/physical.py.txt) |
| S044 | [Program](proofs/layers.py) | Supplementary | Pass | [Replay](repro/receipts/S044-recalculation.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
