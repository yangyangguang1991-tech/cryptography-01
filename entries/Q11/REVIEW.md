# Q11 / Mathematical review

Schmidt number, fixed local dimensions and a three-dimensional receiver

[Statement](Q11.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Both local systems in the qutrit comparison have dimension at most three. The large-key estimate uses $`15\le2\sqrt K`$ from 57 onwards. The finite certificates cover the remaining key counts.

A complex support of rank $`s`$ has real dimension $`2s`$ in the projection step. The relevant bipartition separates the referee from both receivers together. A mixture argument uses the largest Schmidt rank in a chosen pure-state decomposition. The qutrit result uses additional dimension and finite-key estimates.

Realification doubles the rank. The three-dimensional span bound starts at 57 keys. The smaller instances need the finite certificates.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [031 · Two disagreement bounds and a partial-transpose test](papers/correlation-tests/main.pdf)

[TeX source](papers/correlation-tests/main.tex)

[Lines 81 to 95](papers/correlation-tests/main.tex#L81-L95)  
Commutator cancellation is between half-sum and half-difference, with an inequality for nondilated contractions. Real Bessel bounds the column norm squared by twice the support dimension. Keeping the quadratic disagreement term gives the strict rank obstruction.

[Lines 97 to 99](papers/correlation-tests/main.tex#L97-L99)  
The scaled input costs $`2rd+2d_2`$. Jensen gives a coefficient below one at seven. The real image loses one scalar dimension. For qutrits $`15\le2\sqrt K`$ starts at 57. Smaller keys require the separate finite bounds.

[Lines 101 to 106](papers/correlation-tests/main.tex#L101-L106)  
Reversing Bob's factors negates the commutators. Expanding the two squares leaves the PSD contraction residual. Positivity on just one marginal suffices.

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

Mixed-state Schmidt number is a minimax over decompositions. It is neither the rank of a mixed marginal nor the pure-state rank between the two receivers. The program checks finite instances.

## Scope of the verification

The bipartition groups both receivers together. The realified support used in the norm argument has twice the complex dimension.

## Model and boundary checks

The overlap budget $`3d/2`$ is weaker at dimension one, equal to the preceding budget at two and stronger above two. Realification doubles the rank. The bound for a pair of three-dimensional spaces also uses separate certificates below 57 keys.

## Additional checks

The Schmidt decomposition is across the referee and both receivers jointly. The real projection doubles the complex support dimension. For mixtures the pure-state bound is averaged within a valid decomposition, independently of the mixed marginal rank.

### [overlap](papers/overlap/main.tex)

Nonzero eigenvectors of a density give weighted real Bloch vectors. In the nontrivial equality branch the real and imaginary interference directions are orthonormal and both normal to the common axis. A reflecting compression cannot leak out of its support.

### [spectral-stability](papers/spectral-stability/main.tex)

The rank-three compression of a traceless four-dimensional reflection has eigenvalues 1,-1,-a. Four biases of 5/6 and one of 2/3 give 29/9. The example concerns a marginal receiver and cannot be inserted as a joint-success strategy.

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
| C142 | level-two | Routine | Pass | [Replay](repro/receipts/level-two/check.py.txt) |
| C143 | level-two | Routine | Pass | [Replay](repro/receipts/level-two/fixed.py.txt) |
| C146 | levels-audit | Routine | Pass | [Replay](repro/receipts/levels-audit/npa17_author_model_audit.py.txt) |
| C147 | levels-audit | Routine | Pass | [Replay](repro/receipts/levels-audit/npa17_full_reynolds.py.txt) |
| C148 | levels-audit | Routine | Pass | [Replay](repro/receipts/levels-audit/verify-moe8-16-duals-independent.py.txt) |
| C149 | face-audit | Routine | Pass | [Replay](repro/receipts/face-audit/face_alt.py.txt) |
| C153 | stability | Routine | Pass | [Replay](repro/receipts/stability/verify-clifford-stability.py.txt) |
| C163 | rank | Routine | Pass | [Replay](repro/receipts/rank/schmidt-checks.py.txt) |
| C164 | memory-tests | Routine | Pass | [Replay](repro/receipts/memory-tests/verify-memory.py.txt) |
| C165 | memory-audit | Routine | Pass | [Replay](repro/receipts/memory-audit/verify-clifford-overlap.py.txt) |
| C166 | memory-audit | Routine | Pass | [Replay](repro/receipts/memory-audit/verify-clifford-memory.py.txt) |
| D003 | seventy | Extended | Pass | [Replay](repro/receipts/D003-recalculation.txt) · [Reference](repro/seventy/range.txt) |
| D004 | seventy | Extended | Pass | [Replay](repro/receipts/D004-recalculation.txt) · [Reference](repro/seventy/endpoint.txt) |
| S024 | [Program](proofs/reserve.py) | Supplementary | Pass | [Replay](repro/receipts/S024-recalculation.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
