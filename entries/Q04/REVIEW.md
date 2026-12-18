# Q04 / Mathematical review

Structure of optimal strategies and robust recovery

[Statement](Q04.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The estimates for a general Choi state and for the stated isometry use different powers of the deficit. Converting either estimate into a worst-input norm would require additional control.

The diagonal reserve must control both directions of receiver disagreement. Projection to the optimal subspace may spoil the reference marginal, so an exact repair is required. Passing from leakage to trace distance and then lifting an isometry incurs two separate square roots. Constants are for fixed key count.

Recovery is measured on normalized Choi states for fixed key count. A larger interval of known game values does not extend either stability exponent.

[Botteron](https://arxiv.org/abs/2612.27196v1)'s Theorem 4.1 gives the physical value through 76. Equality of optimal scores alone yields neither our stability constants nor the rigidity assertion for 71 through 76.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [129 · Sharp stability exponents for reference marginal correction in Clifford splitting](papers/reference-marginal/main.pdf)

[TeX source](papers/reference-marginal/main.tex)

[Lines 65 to 84](papers/reference-marginal/main.tex#L65-L84)  
Restrict equality of the label score with the stated affine expression to matching labels.

[Lines 85 to 117](papers/reference-marginal/main.tex#L85-L117)  
The all-minus character is absent from the marginal defect. Bounding the square of the reciprocal multiplier and using operator monotonicity yields a positive completion. Its filter commutes with the sector projection.

[Lines 119 to 125](papers/reference-marginal/main.tex#L119-L125)  
Purifying the added mass costs a second square root.

[Lines 127 to 158](papers/reference-marginal/main.tex#L127-L158)  
Orthogonal original Bob labels remove coherence from Charlie's changed-label statistics. The balanced ideal law forces a nonvanishing distance even after local isometries.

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

## [069 · Exact monogamy values through forty anticommuting tests via a level-three certificate](papers/forty-tests/main.pdf)

[TeX source](papers/forty-tests/main.tex)

[Lines 65 to 98](papers/forty-tests/main.tex#L65-L98)  
Dilation and the transposed Choi construction give the physical upper bound. The two private-name pools have different matching denominators. The restricted blocks need only be necessary.

[Lines 101 to 127](papers/forty-tests/main.tex#L101-L127)  
Both integer identities imply exact annihilation at the benchmark moments, fixing the constant after correction.

[Lines 129 to 158](papers/forty-tests/main.tex#L129-L158)  
The integer approximate inverse has residual operator norm below one half. The exact right inverse changes triangular coefficients by less than the available positive margin, even after the square-root-of-two cost of symmetric filling.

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

Constants can depend on $`K`$. These are Choi-state comparisons in the stated models. The finite reserve check alone gives neither optimality of the exponents nor a worst-input channel norm bound. Sharpness requires the reverse examples.

## Scope of the verification

The two reserve directions have different dimensions, 23 and 61. S019 checks both at every count with the stronger subtraction restricted to 70. D003 and D004 concern the separate identities.

## Model and boundary checks

A receiver word must be reversed when transferred through the other party. Positive completion and filtering restore the reference marginal after projection. The distance estimate is for the normalized Choi state, with the pure-target exponent handled separately.

## Additional checks

The two removed squares sum to K times the sum of the squared local differences. Their reserve controls disagreement linearly in score loss. Weight to state distance and coherent lifting use separate square roots with constants depending on K.

### [seventy-tests](papers/seventy-tests/main.tex)

Checked the falling factorial count for a joint partial matching. The dual row tests are strict even at square K, where vanishing quadratic-field pairs need separate care. The reserve identity uses the average of the centered squares and the square of the total.

### [spectral-stability](papers/spectral-stability/main.tex)

The rank-three compression of a traceless four-dimensional reflection has eigenvalues 1,-1,-a. Four biases of 5/6 and one of 2/3 give 29/9. The example concerns a marginal receiver and cannot be inserted as a joint-success strategy.

### [level-two](papers/level-two/main.tex)

The two family signs and the constant/centered label spaces give three Schur constraints. At t=1 the derivative is $`1-(K-2)/(2\sqrt K)`$. The one-key case is handled separately, and the channel reduction needs uniform conditional plaintext probabilities.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C136 | seventy | Routine | Pass | [Replay](repro/receipts/seventy/agreement.py.txt) |
| C137 | forty | Routine | Pass | [Replay](repro/receipts/forty/exact.py.txt) |
| C142 | level-two | Routine | Pass | [Replay](repro/receipts/level-two/check.py.txt) |
| C143 | level-two | Routine | Pass | [Replay](repro/receipts/level-two/fixed.py.txt) |
| C146 | levels-audit | Routine | Pass | [Replay](repro/receipts/levels-audit/npa17_author_model_audit.py.txt) |
| C147 | levels-audit | Routine | Pass | [Replay](repro/receipts/levels-audit/npa17_full_reynolds.py.txt) |
| C148 | levels-audit | Routine | Pass | [Replay](repro/receipts/levels-audit/verify-moe8-16-duals-independent.py.txt) |
| C149 | face-audit | Routine | Pass | [Replay](repro/receipts/face-audit/face_alt.py.txt) |
| C153 | stability | Routine | Pass | [Replay](repro/receipts/stability/verify-clifford-stability.py.txt) |
| D003 | seventy | Extended | Pass | [Replay](repro/receipts/D003-recalculation.txt) · [Reference](repro/seventy/range.txt) |
| D004 | seventy | Extended | Pass | [Replay](repro/receipts/D004-recalculation.txt) · [Reference](repro/seventy/endpoint.txt) |
| S019 | [Program](proofs/reserve.py) | Supplementary | Pass | [Replay](repro/receipts/S019-recalculation.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
