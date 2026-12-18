# Q22 / Mathematical review

Commuting limits, tail algebras and degree-six constraints

[Statement](Q22.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Averaging the 68-key bound of Botteron over all subsets excludes the specified coherent score for every larger key count. The four-coordinate approximation obstruction uses its own estimate starting at 523.

At $`K=523`$ the finite penalty plus $`4/300`$ is less than $`0.4142135`$. At $`522`$ the same sum exceeds $`0.4142136`$. The test applies to the projected vector. The coherent vector has second entry $`1/2`$ in place of one.

At 523 keys the four-error test is strict. Conditional fairness alone is insufficient for the posterior estimate, as the readable-register example shows.

The local reflections are compared with [Botteron](https://arxiv.org/abs/2612.27196v1)'s Appendix A in the complementary-labels paper. His Theorem 5.2 concerns physical success in the uniform limit. The finite four-moment exclusion has a different target.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [047 · An exchangeable moment certificate for the anticommuting guessing game](papers/exchangeable-obstruction/main.pdf)

[TeX source](papers/exchangeable-obstruction/main.tex)

[Lines 62 to 120](papers/exchangeable-obstruction/main.tex#L62-L120)  
Label agreement contributes the alternating sign with unit multiplicity. Disjoint injections give the comparison, including the no-private-slot case. Inversion applies to a full kernel, independently of realizability.

[Lines 122 to 178](papers/exchangeable-obstruction/main.tex#L122-L178)  
Only positivity of the selected rows is required. The most negative adjustment is minus 58, so the first allowable denominator is 58.

[Lines 181 to 213](papers/exchangeable-obstruction/main.tex#L181-L213)  
Flags retain the Clifford twirl signs. The upper prior comparison is a clipped simplex argument.

[Lines 215 to 236](papers/exchangeable-obstruction/main.tex#L215-L236)  
The functional calculus uses the sign zero at the origin and three anticommutations before passing to absolute values.

## [046 · The structure of exchangeable limits in the anticommuting guessing game](papers/exchangeable-limits/main.pdf)

[TeX source](papers/exchangeable-limits/main.tex)

[Lines 65 to 98](papers/exchangeable-limits/main.tex#L65-L98)  
The attached Bell pair cancels both extra Pauli signs. Moving the finite set to fresh labels proves the intersection identity, and orthogonal remainders give strong averages.

[Lines 100 to 136](papers/exchangeable-limits/main.tex#L100-L136)  
The two-coordinate block conditions are necessary. Central support is taken in the opposite family before checking invariance under the first.

[Lines 138 to 170](papers/exchangeable-limits/main.tex#L138-L170)  
Optimization in t is on a commuting compression.

[Lines 172 to 221](papers/exchangeable-limits/main.tex#L172-L221)  
The opposite signs give four ordered pairs and the cross axes eight. The filtered vector uses both signed coordinates in the lower-case convention. Its forbidden moments do not exclude a score alone.

## [035 · A finite degree-six moment obstruction for anticommuting guessing strategies](papers/degree-six/main.pdf)

[TeX source](papers/degree-six/main.tex)

[Lines 63 to 81](papers/degree-six/main.tex#L63-L81)  
Degree counts include both outer conjugating letters in the fourth power term.

[Lines 83 to 112](papers/degree-six/main.tex#L83-L112)  
The Gaussian multiplier comes from a centered conjugation of variance one over four times the squared width. Sandwich before integrating.

[Lines 114 to 139](papers/degree-six/main.tex#L114-L139)  
The equal-label constant in U changes the anticommutator. The three replacement costs are 16, 32 and 16 over K, added to 12 over K.

[Lines 141 to 156](papers/degree-six/main.tex#L141-L156)  
All four error allowances must be subtracted from the gap. At 523 the penalty plus the four tolerances is below 0.4142135. At 522 this estimate is inconclusive.

## [154 · Central spectral bounds and a one-sided tail factor in the anticommuting guessing game](papers/spectral-tail/main.pdf)

[TeX source](papers/spectral-tail/main.tex)

[Lines 71 to 126](papers/spectral-tail/main.tex#L71-L126)  
Every spectral band meets the near-maximal subspace with full central support. Extension from this subspace uses commutation with the entire opposite algebra, including its conjugating unitaries.

[Lines 131 to 157](papers/spectral-tail/main.tex#L131-L157)  
The commutator is an off-diagonal Gram entry. On the zero-defect kernel it vanishes and the kernel reduces the joint term.

[Lines 161 to 218](papers/spectral-tail/main.tex#L161-L218)  
The nonsymmetric leaf operator fixes the reference vector. Its self-adjoint enlargement fails the unrestricted operator comparison while satisfying the compressed one.

[Lines 220 to 287](papers/spectral-tail/main.tex#L220-L287)  
The scalar compression uses a type I factor on invariant vectors. Finite tensor factors require the separate one-label dimension hypothesis.

## [017 · Coherence between tail sectors in the anticommuting guessing game](papers/coherence/main.pdf)

[TeX source](papers/coherence/main.tex)

[Lines 71 to 99](papers/coherence/main.tex#L71-L99)  
A tail element is fixed pointwise by finite permutations. Strong averaging of covariant entries stays in every tail.

[Lines 101 to 161](papers/coherence/main.tex#L101-L161)  
The support projection commutes with the opposite reflection. Multiplying by matrix units proves the scalar compressions sector by sector. In the cyclic space one factor reduces the subspace, sufficient to compress the ordered product. A common peripheral vector needs additional unitaries.

[Lines 165 to 211](papers/coherence/main.tex#L165-L211)  
Central support transports orthogonality. The two spectral cutoffs are separated by strict inequalities.

[Lines 213 to 280](papers/coherence/main.tex#L213-L280)  
The odd second-moment estimates hold independently on the two sectors, yet the nonzero joint matrix element contradicts the cubic filter test.

## [026 · Two complementary sources give a joint guessing probability of 17/32 for Clifford encryption](papers/complementary-labels/main.pdf)

[TeX source](papers/complementary-labels/main.tex)

[Lines 78 to 133](papers/complementary-labels/main.tex#L78-L133)  
Check the orthogonal three by three blocks and the two imaginary signs. The joint matrix has entry sum three for each fixed bit pair.

[Lines 135 to 185](papers/complementary-labels/main.tex#L135-L185)  
Different peripheral factors can be contracted separately despite the shared center. Orthogonality of the one-leaf perturbations kills all off-diagonal terms. Dropping the remaining positive projection gives the claimed gain.

[Lines 186 to 232](papers/complementary-labels/main.tex#L186-L232)  
The string reflections implement right multiplication. Complex conjugation on the entangled input and separate summands realize the identical-tuple convention.

## Boundary of the claim

A degree-six inequality excludes four projected moments from 523 keys onward. A distinct coherent vector supplies the formal score, which cannot be recovered from those four moments. For the uniform physical game the independent transfer bound in CRY-01-Q23 excludes the coherent score throughout the stated range. At 523 keys the four-error test is strict. Conditional fairness alone is insufficient for the posterior estimate, as the readable-register example shows.

## Model and boundary checks

The smallest integer certified by the displayed monotone error estimate is 523. This is a statement about the four projected moments. Restoring opposite central signs can change the score while preserving all four data.

## Additional checks

The coherent score and the four projected moments refer to different vectors. The two restored central signs give different scores for identical moments. For the uniform physical game the separate [transfer bound in CRY-01-Q23](https://github.com/yangyangguang1991-tech/cryptography-01/blob/main/entries/Q23/papers/transfer-moments/main.pdf) already rules out that score throughout the stated range.

For an exact check of the final comparison, 2/5 + 4/300 equals 31/75. Squaring after adding one reduces the strict inequality to 106 squared less than twice 75 squared. The integer margin is 14.

### [degree-six](papers/degree-six/main.tex)

The smoothing normal has standard deviation $`1/(2\sigma)`$, giving mean absolute value $`1/(\sqrt{2\pi}\,\sigma)`$. The final replacement costs 16+32+16 in addition to 12, all divided by K. The penalty decreases beyond 523.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C123 | basis | Routine | Pass | [Replay](repro/receipts/basis/verify.py.txt) |
| C193 | central | Routine | Pass | [Replay](repro/receipts/central/check.py.txt) |
| C194 | finite | Routine | Pass | [Replay](repro/receipts/finite/check.py.txt) |
| D024 | orbit-upper | Extended | Pass | [Replay](repro/receipts/orbit-upper/verify.py.txt) |
| D025 | orbit-upper | Extended | Pass | [Replay](repro/receipts/orbit-upper/independent.py.txt) |
| D026 | orbit-upper | Extended | Pass | [Replay](repro/receipts/orbit-upper/permuted.py.txt) |
| D027 | orbit-upper | Extended | Pass | [Replay](repro/receipts/orbit-upper/second.py.txt) |
| S040 | [Program](proofs/vectors.py) | Supplementary | Pass | [Replay](repro/receipts/S040-recalculation.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Exact example

Bracket the first integer passing the moment penalty with all four tolerances included. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.

S040 also tests the separate score comparison at 525 keys. The calculation here checks the tighter endpoint at 523.

## Finite scope check

Run `python -I -B proofs/scope.py` in this entry folder. The [calculation](proofs/scope.py) uses only the Python standard library. Compare its output with the [reference values](proofs/scope.json). This check illustrates a condition in the argument. The claim and proof are in the local papers.
