# Q02 / Mathematical review

Unrestricted physical success probabilities for finitely many keys

[Statement](Q02.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

In the noiseless case squaring the nonnegative sides gives $`(K-2)^2\le4K`$, whose largest integral solution is seven. The separate certificates in this entry stop at 70. Botteron's degree-five argument continues through 76.

Conjugation by a second generator proves tracelessness only from two keys onward. In the noiseless comparison, squaring is legitimate for $`K\ge2`$ and gives $`K^2-8K+4\le0`$. Its larger root is $`4+2\sqrt3<8`$. The Botteron and Conway arguments are separated from the certificates beginning at eight.

For one fair key the generator must be traceless. A fourth-level cutoff does not exclude a higher-degree proof of the physical value.

[Botteron](https://arxiv.org/abs/2612.27196v1), Theorem 4.1 and Appendix B.2, gives equality through 76 keys, with degree-five squares for 71 through 76. Our fourth-level proof ends at 70. Combining the two bounds with the construction in [CRY-01-Q01](https://github.com/yangyangguang1991-tech/cryptography-01/blob/main/entries/Q01/article.pdf) leaves 77 through 178 undecided by this comparison.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [042 · An Exact Sum-of-Squares Proof for the Eight-Observable Anticommuting Monogamy-of-Entanglement Game](papers/eight-observables/main.pdf)

[TeX source](papers/eight-observables/main.tex)

[Lines 78 to 177](papers/eight-observables/main.tex#L78-L177)  
Both dilations use a common embedding for every key. The expansion of the two successful outcomes has normalization one over four.

[Lines 179 to 307](papers/eight-observables/main.tex#L179-L307)  
Retain the order of the mixed terms in the square identities. The derangement ensures each auxiliary letter sum squares to twice the identity.

[Lines 309 to 393](papers/eight-observables/main.tex#L309-L393)  
The fourth powers cancel upon adding the two auxiliary forms. The three exterior coefficients are strictly positive. A positive eigenstate gives attainment in the monogamy model.

[Lines 395 to 430](papers/eight-observables/main.tex#L395-L430)  
This particular attaining strategy need not have a maximally mixed reference.

## [098 · An Exact Rational Certificate for the Nine-Observable Anticommuting Monogamy-of-Entanglement Game](papers/nine-observables/main.pdf)

[TeX source](papers/nine-observables/main.tex)

[Lines 72 to 134](papers/nine-observables/main.tex#L72-L134)  
The winning objective is the constant quarter plus the algebraic score divided by 36. A sum eigenstate attains the upper target.

[Lines 136 to 204](papers/nine-observables/main.tex#L136-L204)  
Reduction uses no same-family commutations. Strict Frobenius residual below one forces invertibility of the congruence, and projection removes the complementary identity.

[Lines 206 to 228](papers/nine-observables/main.tex#L206-L228)  
The alternative positivity proof reconstructs the entire Gram matrix by positive averages. The four block dimensions alone would not justify the inference.

## [149 · Exact Certificates Through Sixteen Observables and a Strict Level-Two NPA Gap at Seventeen](papers/sixteen-observables/main.pdf)

[TeX source](papers/sixteen-observables/main.tex)

[Lines 76 to 141](papers/sixteen-observables/main.tex#L76-L141)  
The nineteen-coordinate model here is for the indicated larger key counts. Symmetrization is performed on the universal word algebra.

[Lines 143 to 205](papers/sixteen-observables/main.tex#L143-L205)  
Congruence positivity and all affine trace coefficients give the dual bound. Independent field sign tests avoid comparisons between rounded roots.

[Lines 207 to 298](papers/sixteen-observables/main.tex#L207-L298)  
Reconstruction of the identity as well as the moment matrix excludes a residual nullspace. Testing a sum of squares against this feasible functional rules out degree-two factors at 17.

## [069 · Exact monogamy values through forty anticommuting tests via a level-three certificate](papers/forty-tests/main.pdf)

[TeX source](papers/forty-tests/main.tex)

[Lines 65 to 98](papers/forty-tests/main.tex#L65-L98)  
Dilation and the transposed Choi construction give the physical upper bound. The two private-name pools have different matching denominators. The restricted blocks need only be necessary.

[Lines 101 to 127](papers/forty-tests/main.tex#L101-L127)  
Both integer identities imply exact annihilation at the benchmark moments, fixing the constant after correction.

[Lines 129 to 158](papers/forty-tests/main.tex#L129-L158)  
The integer approximate inverse has residual operator norm below one half. The exact right inverse changes triangular coefficients by less than the available positive margin, even after the square-root-of-two cost of symmetric filling.

## [140 · A length-four certificate and recovery of both sign registers for seventy anticommuting tests](papers/seventy-tests/main.pdf)

[TeX source](papers/seventy-tests/main.tex)

[Lines 64 to 111](papers/seventy-tests/main.tex#L64-L111)  
Each pair of injection patterns has a unique partial matching. Strict diagonal dominance of the congruence implies invertibility and positivity of the original multiplier. The three orbit sums give the exact operator coefficients.

[Lines 113 to 133](papers/seventy-tests/main.tex#L113-L133)  
Removing the two squares produces the disagreement penalty. The small and intermediate ranges need separate arguments.

[Lines 135 to 159](papers/seventy-tests/main.tex#L135-L159)  
Move each suffix to the other receiver in reversed order before applying a state-dependent commutator bound. The sign and matching projections commute. Squared vector errors control their failure probability.

Further derivation in this text  
[Line 126](papers/seventy-tests/main.tex#L126)

## [089 · The exact level-two threshold for anticommuting encodings](papers/level-two/main.pdf)

[TeX source](papers/level-two/main.tex)

[Lines 63 to 106](papers/level-two/main.tex#L63-L106)  
The first-level scalar calculation distinguishes the endpoint test from the strict gain after seven. The physical reduction includes both normalized ciphertexts and unrestricted states.

[Lines 107 to 136](papers/level-two/main.tex#L107-L136)  
Full matchings survive the zero-sum contraction. At order two both mark permutations are available, so positivity on the seed block suffices. Inclusion-exclusion reconstructs each finite matrix from the limiting tests.

[Lines 138 to 188](papers/level-two/main.tex#L138-L188)  
Congruences suffice for the dual. The primal intervals instead require full positivity and restriction from the upper anchor.

[Lines 190 to 232](papers/level-two/main.tex#L190-L232)  
Stabilizer averaging preserves a specified nonzero eigenvector coordinate.

Further derivation in this text  
[Lines 92 to 104](papers/level-two/main.tex#L92-L104)

## Boundary of the claim

The fourth-level gap at 71 marks the end of this proof of physical equality. It supplies no physical violation at 71. At degree five Botteron proves equality through 76. The comparison leaves 77 through 178 unsettled. The trivial one-key case is treated separately.

## Scope of the verification

The noiseless comparison with Conway covers keys 2 through 7. The larger range is supported by the attached finite identities. Failure of one relaxation at 71 gives no physical strategy.

## Model and boundary checks

Conway's noiseless sign test covers two through seven keys. Its failure at eight is a boundary of that argument. For the fourth level, integer square roots at 49 and 64 require a non-strict equality branch. A gap in the relaxation does not give a physical strategy.

## Additional checks

The endpoint derivative in the first moment relaxation changes sign between seven and eight. The one-key normalized encoding needs a traceless generator. For larger K the direct measurements attain the bound for either plaintext. The upper certificates use independent ranges through 16, 40 and 70.

### [sixteen-observables](papers/sixteen-observables/main.tex)

There are nineteen moment coordinates only once four distinct labels fit. For 17 the signed witness excludes a degree-two upper identity, and attaining degree three requires the separate upper certificate. Coincidence to four decimals cannot establish equality.

### [seventy-tests](papers/seventy-tests/main.tex)

Checked the falling factorial count for a joint partial matching. The dual row tests are strict even at square K, where vanishing quadratic-field pairs need separate care. The reserve identity uses the average of the centered squares and the square of the total.

### [level-two](papers/level-two/main.tex)

The two family signs and the constant/centered label spaces give three Schur constraints. At t=1 the derivative is $`1-(K-2)/(2\sqrt K)`$. The one-key case is handled separately, and the channel reduction needs uniform conditional plaintext probabilities.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C136 | seventy | Routine | Pass | [Replay](repro/receipts/seventy/agreement.py.txt) |
| C137 | forty | Routine | Pass | [Replay](repro/receipts/forty/exact.py.txt) |
| C138 | four-gap | Routine | Pass | [Replay](repro/receipts/four-gap/check.py.txt) |
| C139 | four-gap | Routine | Pass | [Replay](repro/receipts/four-gap/young.py.txt) |
| C140 | nine | Routine | Pass | [Replay](repro/receipts/nine/verify-moe9-certificate.py.txt) |
| C141 | nine | Routine | Pass | [Replay](repro/receipts/nine/verify-moe9-blocks.py.txt) |
| C142 | level-two | Routine | Pass | [Replay](repro/receipts/level-two/check.py.txt) |
| C143 | level-two | Routine | Pass | [Replay](repro/receipts/level-two/fixed.py.txt) |
| C144 | nine-audit | Routine | Pass | [Replay](repro/receipts/nine-audit/verify-moe9-blocks-independent.py.txt) |
| C145 | nine-audit | Routine | Pass | [Replay](repro/receipts/nine-audit/verify-moe9-independent.py.txt) |
| C146 | levels-audit | Routine | Pass | [Replay](repro/receipts/levels-audit/npa17_author_model_audit.py.txt) |
| C147 | levels-audit | Routine | Pass | [Replay](repro/receipts/levels-audit/npa17_full_reynolds.py.txt) |
| C148 | levels-audit | Routine | Pass | [Replay](repro/receipts/levels-audit/verify-moe8-16-duals-independent.py.txt) |
| C149 | face-audit | Routine | Pass | [Replay](repro/receipts/face-audit/face_alt.py.txt) |
| D003 | seventy | Extended | Pass | [Replay](repro/receipts/D003-recalculation.txt) · [Reference](repro/seventy/range.txt) |
| D004 | seventy | Extended | Pass | [Replay](repro/receipts/D004-recalculation.txt) · [Reference](repro/seventy/endpoint.txt) |
| S022 | [Program](proofs/reserve.py) | Supplementary | Pass | [Replay](repro/receipts/S022-recalculation.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
