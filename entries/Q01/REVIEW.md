# Q01 / Mathematical review

A physical counterexample to the universal anticommuting encryption bound

[Statement](Q01.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The constant score alone crosses the benchmark strictly only above 256 keys. Combining the finite witnesses with Botteron's Theorem 4.1 gives $`77\le K_*\le179`$. This comparison is specific to the cited version.

The uniform constant gives $`K(2s-1)^2=K/256`$, hence a tie at 256. For $`s=17/32+4/(7K)`$ the large-key crossing lies between 217 and 218. The construction at 179 and the separate intermediate witnesses are essential. Distribution of both registers precedes disclosure.

The rational local score ties the benchmark at 256. The separate witnesses at 179, 180, 181 and 182 and the construction from 183 close the upper interval. No minimality is inferred.

[Botteron](https://arxiv.org/abs/2612.27196v1) proves the $`17/32`$ score and violations for $`K\ge205`$ in Theorems 3.1 and 4.2. Appendix A agrees with the local data here after the transformations given in the complementary-labels paper. Relative to that version, the additional finite range covered here is $`179\le K\le204`$. Combining our witness with his Theorem 4.1 places the first violation in $`[77,179]`$ inclusive. Its exact location is unknown.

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

## [108 · An exact parity representation of the Pauli guessing game and a constant gap for bounded-degree Majorana products](papers/parity-representation/main.pdf)

[TeX source](papers/parity-representation/main.tex)

[Lines 62 to 115](papers/parity-representation/main.tex#L62-L115)  
Left and right insertions have different phases. The reversed order of the parity factors supplies the cross sign. Tracelessness is needed when converting to uniform ciphertexts.

[Lines 117 to 157](papers/parity-representation/main.tex#L117-L157)  
In the all-equal basis blocks both single moments come from diagonal labels. The cross terms give the extra gain only with the indicated phase convention.

[Lines 159 to 203](papers/parity-representation/main.tex#L159-L203)  
Appending one common vertex to odd words corrects the intersection rule. Tensoring the sign matrix with the identity and applying Cauchy--Schwarz gives the incidence obstruction.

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

## [019 · Coherent use of the other leaves gives physical violations at 180 and 181 keys](papers/collective-leaves/main.pdf)

[TeX source](papers/collective-leaves/main.tex)

[Lines 76 to 130](papers/collective-leaves/main.tex#L76-L130)  
Joint diagonalization is applied to the corrected operators on different parties, with anticommutation within each. The cubic refinement keeps the third moments.

[Lines 132 to 212](papers/collective-leaves/main.tex#L132-L212)  
The largest marked index forces trace orthogonality. The branch relation makes the correction Hermitian and odd under the baseline.

[Lines 214 to 242](papers/collective-leaves/main.tex#L214-L242)  
Charlie acts by right multiplication with reversed order. Equal marked targets cancel before multiplicity is counted.

[Lines 244 to 302](papers/collective-leaves/main.tex#L244-L302)  
Integer tests at 180 and 181 use different retained moments. The intertwining isometry is independent of the key.

## [033 · A cubic measurement and a physical violation at 179 anticommuting keys](papers/cubic-measurement/main.pdf)

[TeX source](papers/cubic-measurement/main.tex)

[Lines 73 to 148](papers/cubic-measurement/main.tex#L73-L148)  
Squaring cancels the first two orders in the squared correction. The two-party remainder uses a nuclear-norm bound on a two by two matrix and the scalar estimate is valid also on zero eigenspaces.

[Lines 150 to 195](papers/cubic-measurement/main.tex#L150-L195)  
The two anticommutations cancel between parties and right multiplication fixes the controlled-word signs.

[Lines 197 to 233](papers/cubic-measurement/main.tex#L197-L233)  
Distinguish the mixed quartic pairing from the absolute fourth-moment loss. The local matrix appendix derives the occupation signs, repeated-mark cancellations, multiplicities and integer pairings used for every key.

Further derivation in this text  
[Line 71](papers/cubic-measurement/main.tex#L71) · [Lines 235 to 308](papers/cubic-measurement/main.tex#L235-L308)

## [059 · A five-excitation certificate at 182 anticommuting keys](papers/five-excitations/main.pdf)

[TeX source](papers/five-excitations/main.tex)

[Lines 60 to 111](papers/five-excitations/main.tex#L60-L111)  
Check the identity for the rotated block by matching its constant part and the coefficients of the two parameters. Its signed interpolation coefficients are used in bilinear arithmetic.

[Lines 113 to 155](papers/five-excitations/main.tex#L113-L155)  
Repeated unmarked symbols require factorial divisors in the orbit size. At a fixed site the fraction is the source multiplicity divided by 182. The radical lower enclosure is applied before converting to a decimal. This handles a key count skipped by the indicated security-parameter convention.

## [141 · Shared Clifford controls in the anticommuting splitting game](papers/shared-controls/main.pdf)

[TeX source](papers/shared-controls/main.tex)

[Lines 60 to 133](papers/shared-controls/main.tex#L60-L133)  
Isolated phases and a diagonal gauge preserve each reflection. Moving the tested generator across spectator marks swaps the Charlie branch exactly at odd parity.

[Lines 135 to 216](papers/shared-controls/main.tex#L135-L216)  
Distinct marked modes fix the order. Count balance determines both common multiplicities.

[Lines 218 to 256](papers/shared-controls/main.tex#L218-L256)  
Each contribution has degree at most six at fixed parity. Only seven differences per parity are required and nonnegative Newton coefficients cover the entire half-line.

[Lines 258 to 277](papers/shared-controls/main.tex#L258-L277)  
Pullback of the string reflections establishes the same score for both plaintexts.

## [018 · A coherent choice of two local phases and a physical violation from 214 keys](papers/coherent-phases/main.pdf)

[TeX source](papers/coherent-phases/main.tex)

[Lines 60 to 92](papers/coherent-phases/main.tex#L60-L92)  
The changes are on isolated blocks. In the rotated two-flag basis the off-diagonal entry uses the difference of the original projections.

[Lines 94 to 151](papers/coherent-phases/main.tex#L94-L151)  
Only equal flags occur and the extra mode index preserves both counts.

[Lines 153 to 189](papers/coherent-phases/main.tex#L153-L189)  
A repeated pair halves its orbit size. Changing at most one mode bounds the score degree by four, including a two-exception source. Nonnegative forward differences extend the certificate over each parity. Neither receiver needs the opposite flag.

## [063 · Fixing both branch counts in a Clifford splitting strategy](papers/fixed-counts/main.pdf)

[TeX source](papers/fixed-counts/main.tex)

[Lines 60 to 120](papers/fixed-counts/main.tex#L60-L120)  
The flips match the Pauli changes and preserve both counts. The orthonormal leaf modes make the occupation norm a sum with multinomial weights.

[Lines 122 to 162](papers/fixed-counts/main.tex#L122-L162)  
Per-string amplitudes must be multiplied by these weights and by the number of possible tested positions for a transition.

[Lines 164 to 200](papers/fixed-counts/main.tex#L164-L200)  
Both common occupations stay positive, so the support is fixed and the score comparison is polynomial of degree at most four on each parity. Newton interpolation needs only nonnegative integer arguments.

Further derivation in this text  
[Line 201](papers/fixed-counts/main.tex#L201)

## [010 · Sparse matrices between Boolean layers and the spectral profile of Johnson graphs](papers/boolean-layers/main.pdf)

[TeX source](papers/boolean-layers/main.tex)

[Lines 72 to 109](papers/boolean-layers/main.tex#L72-L109)  
Conditional bit entropies sum to at most the joint entropy. On the lower branch the inverse binary entropy is convex. The concave composite $`c(r)=\sqrt{x(r)(1-x(r))}`$ with $`x(r)=H_2^{-1}(r)`$ gives the cube estimate with factor two.

[Lines 110 to 146](papers/boolean-layers/main.tex#L110-L146)  
The commutator ensures normalized steps exist on both sides until the asserted depth. The sine eigenvector cancels that factor of two. The entrywise path domination needs only nonnegative input.

[Lines 148 to 194](papers/boolean-layers/main.tex#L148-L194)  
The two blocks use opposite density biases. Biregularity gives the geometric mean of degrees. A bounded loss of classes at the ends of the growing window is negligible.

## Boundary of the claim

The smallest violating key count lies between 77 and 179 inclusive. Its exact location and the exact limiting score remain open. The claim concerns one candidate for unclonable encryption.

## Scope of the verification

A score of $`17/32`$ ties at 256 and first wins at 257. The smaller starting point combines separate constructions for 179, 180–181, 182 and the remaining counts. It is a sufficient starting point.

## Model and boundary checks

A direct sum puts the two receiver menus into one reflection family. The constant score ties the benchmark at 256 keys. The finite corrections and other resources cover different intervals, so coverage from 179 does not establish minimality.

## Additional checks

The auxiliary isometry is applied before disclosure. The two wrong-ordering signs cancel across families. Checked the coverage at 179, 180 and 181, 182, and the larger-key range separately. The constant 17/32 alone first beats the benchmark at 257.

### [cubic-measurement](papers/cubic-measurement/main.tex)

Verified the active-index phases and the right-action order. Projection precedes appending the generator on the right. Duplicate marked target symbols cancel under exchange of positions. The target multiplicity counts preimages per ordered string. The Frobenius error coefficient is below 1/25 before taking the square root.

### [five-excitations](papers/five-excitations/main.tex)

The active-site frequency is $`x_l/K`$ for a source string class. The signed radical expression is evaluated before division by the common norm, using the lower radical endpoint for positive coefficients and the upper endpoint for negative ones.

### [fixed-counts](papers/fixed-counts/main.tex)

The degree of each norm contribution is at most three and K adds one. The forward differences through degree four suffice by the Newton formula on nonnegative integers. The commuting string lifts implement both success projections before discarding the joint workspace.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C120 | cubic | Routine | Pass | [Replay](repro/receipts/cubic/algebra.py.txt) |
| C121 | collective | Routine | Pass | [Replay](repro/receipts/collective/check.py.txt) |
| C122 | collective | Routine | Pass | [Replay](repro/receipts/collective/enhanced.py.txt) |
| C123 | basis | Routine | Pass | [Replay](repro/receipts/basis/verify.py.txt) |
| C124 | incidence | Routine | Pass | [Replay](repro/receipts/incidence/check.py.txt) |
| C125 | benchmark | Routine | Pass | [Replay](repro/receipts/benchmark/benchmark.py.txt) |
| C126 | bridge | Routine | Pass | [Replay](repro/receipts/bridge/check.py.txt) |
| C127 | bridge | Routine | Pass | [Replay](repro/receipts/bridge/phase_check.py.txt) |
| C128 | bridge | Routine | Pass | [Replay](repro/receipts/bridge/syndrome_check.py.txt) |
| C129 | bridge | Routine | Pass | [Replay](repro/receipts/bridge/edge.py.txt) |
| C130 | bridge | Routine | Pass | [Replay](repro/receipts/bridge/cross_edge.py.txt) |
| C131 | reflection | Routine | Pass | [Replay](repro/receipts/reflection/verify_clifford.py.txt) |
| C132 | reflection | Routine | Pass | [Replay](repro/receipts/reflection/verify_gain.py.txt) |
| C133 | reflection | Routine | Pass | [Replay](repro/receipts/reflection/verify_physical.py.txt) |
| C134 | memory | Routine | Pass | [Replay](repro/receipts/memory/check.py.txt) |
| C135 | memory | Routine | Pass | [Replay](repro/receipts/memory/physical.py.txt) |
| D001 | cubic | Extended | Pass | [Replay](repro/receipts/D001-recalculation.txt) · [Reference](repro/cubic/integer.txt) |
| D002 | floating | Extended | Pass | [Replay](repro/receipts/floating/numeric.py.txt) |
| S042 | [Program](proofs/layers.py) | Supplementary | Pass | [Replay](repro/receipts/S042-recalculation.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
