# Q32 / Mathematical review

Direct Clifford encoding and storage for coherent branches

[Statement](Q32.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The spinor calculation uses full rank. A finite gain can vanish for particular parameters. The construction for 179 keys has its own witness and is separate from this estimate.

At $`x=0`$ the least two budgets are one and one half, with score one half. At $`x=1/2`$ both budgets equal two and the square root is three, giving $`17/32`$. On this half interval both budget functions are increasing, so the last feasible point optimizes this encoding.

For complete layers with m smaller than K, an unrecorded bit cancels the off-diagonal block and both local reflections preserve the layer number.

The local data agree with [Botteron](https://arxiv.org/abs/2612.27196v1)'s Appendix A as detailed in the complementary-labels paper. The memory statement here measures the actual supports in the specified encoding. Equivalence of the tables alone supplies no dimension converse.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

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

## [026 · Two complementary sources give a joint guessing probability of 17/32 for Clifford encryption](papers/complementary-labels/main.pdf)

[TeX source](papers/complementary-labels/main.tex)

[Lines 78 to 133](papers/complementary-labels/main.tex#L78-L133)  
Check the orthogonal three by three blocks and the two imaginary signs. The joint matrix has entry sum three for each fixed bit pair.

[Lines 135 to 185](papers/complementary-labels/main.tex#L135-L185)  
Different peripheral factors can be contracted separately despite the shared center. Orthogonality of the one-leaf perturbations kills all off-diagonal terms. Dropping the remaining positive projection gives the claimed gain.

[Lines 186 to 232](papers/complementary-labels/main.tex#L186-L232)  
The string reflections implement right multiplication. Complex conjugation on the entangled input and separate summands realize the identical-tuple convention.

## [010 · Sparse matrices between Boolean layers and the spectral profile of Johnson graphs](papers/boolean-layers/main.pdf)

[TeX source](papers/boolean-layers/main.tex)

[Lines 72 to 109](papers/boolean-layers/main.tex#L72-L109)  
Conditional bit entropies sum to at most the joint entropy. On the lower branch the inverse binary entropy is convex. The concave composite $`c(r)=\sqrt{x(r)(1-x(r))}`$ with $`x(r)=H_2^{-1}(r)`$ gives the cube estimate with factor two.

[Lines 110 to 146](papers/boolean-layers/main.tex#L110-L146)  
The commutator ensures normalized steps exist on both sides until the asserted depth. The sine eigenvector cancels that factor of two. The entrywise path domination needs only nonnegative input.

[Lines 148 to 194](papers/boolean-layers/main.tex#L148-L194)  
The two blocks use opposite density biases. Biregularity gives the geometric mean of degrees. A bounded loss of classes at the ends of the growing window is negligible.

## Boundary of the claim

At $`x=1/2`$ the limiting expression is exactly $`17/32`$. The finite-key strict gain may tend to zero. This is a storage curve for the fixed representation and decoder, counted on full-rank spin input.

## Scope of the verification

The two rotation tables have 900 and 1,212 rows and come from the collective and cubic constructions, respectively. The storage frontier fixes the representation and decoder.

## Model and boundary checks

The perfect spin correlation holds before distribution. Pull the joint effect back through the channel for the final comparison. The balanced construction is below the benchmark at 254 and above it at 255. A flip test alone does not supply the 179-key result.

## Additional checks

Both storage inequalities are monotone up to x=1/2. Substitution there gives limiting score 17/32 with b and c at least two. The sign used to encode plaintext is independent of the storage parameter.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C121 | collective | Routine | Pass | [Replay](repro/receipts/collective/check.py.txt) |
| C122 | collective | Routine | Pass | [Replay](repro/receipts/collective/enhanced.py.txt) |
| C123 | basis | Routine | Pass | [Replay](repro/receipts/basis/verify.py.txt) |
| C134 | memory | Routine | Pass | [Replay](repro/receipts/memory/check.py.txt) |
| C135 | memory | Routine | Pass | [Replay](repro/receipts/memory/physical.py.txt) |
| S043 | [Program](proofs/layers.py) | Supplementary | Pass | [Replay](repro/receipts/S043-recalculation.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
