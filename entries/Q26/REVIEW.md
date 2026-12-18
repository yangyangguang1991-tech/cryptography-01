# Q26 / Mathematical review

Finite classical memory for Haar-distributed keys

[Statement](Q26.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

With four dimensions and two outputs, two equal ranks give $`1/5`$ bias. With four outputs the bias is $`3/8`$. The rounding argument permits a new orthogonal measurement and keeps the total rank fixed.

At fixed trace an extreme effect has at most one fractional eigenvalue. The sum of all fractional parts is an integer because the effects sum to the identity. Joint rounding preserves the sum of the effect traces. Some resulting rank partition admits a new projective measurement with at least the original bias. At one outcome the trace of the balanced reflection vanishes.

The trace budget survives rounding. A new orthogonal decomposition realizes the rounded ranks. The original directions need not be orthogonal.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [074 · Classical outcome budgets for a Haar key](papers/haar-memory/main.pdf)

[TeX source](papers/haar-memory/main.tex)

[Lines 83 to 91](papers/haar-memory/main.tex#L83-L91)  
The accessible outcome upper bounds the entire marginal, and broadcasting that outcome attains the reduction. Rounding eigenvalues at fixed trace gives a bound only. Coupling the fractional traces with their exact integer sum is what turns the bound into an attainable projective partition.

[Lines 93 to 99](papers/haar-memory/main.tex#L93-L99)  
Splitting ranks yields saturation at d. Integrating the symmetric beta density with the derivative of $`u^n(1-u)^n`$ gives the central binomial coefficient divided by $`4^n`$.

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

## Boundary of the claim

The restriction is classical outcome count, not preserved quantum memory. A discrete subgroup comparison at the second moment need not persist at higher moments. Zeros pad shorter rank lists. For $`d=2`$ and $`L=1`$ the only rank is two, with bias zero by tracelessness.

## Scope of the verification

The rank list has exactly $`L`$ nonnegative integers summing to $`d`$. Padding with zeros is allowed. For a single outcome the bias is zero by tracelessness.

## Model and boundary checks

Round ranks jointly to preserve the sum of their traces. The determinant density includes the square of the Vandermonde factor. A single classical outcome has zero bias. Rank-one saturation concerns the classical output budget.

## Additional checks

The convex spectral objective is bounded by interpolation at adjacent integer traces. The fractional parts have integral sum, so their simultaneous rounding uses a convex combination of fixed-cardinality subsets. A projective measurement realizes the selected ranks.

### [overlap](papers/overlap/main.tex)

Nonzero eigenvectors of a density give weighted real Bloch vectors. In the nontrivial equality branch the real and imaginary interference directions are orthonormal and both normal to the common axis. A reflecting compression cannot leak out of its support.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C165 | memory-audit | Routine | Pass | [Replay](repro/receipts/memory-audit/verify-clifford-overlap.py.txt) |
| C166 | memory-audit | Routine | Pass | [Replay](repro/receipts/memory-audit/verify-clifford-memory.py.txt) |
| C202 | haar | Routine | Pass | [Replay](repro/receipts/haar/verify-haar.py.txt) |
| C203 | haar | Routine | Pass | [Replay](repro/receipts/haar/verify-twirl.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Finite scope check

Run `python -I -B proofs/scope.py` in this entry folder. The [calculation](proofs/scope.py) uses only the Python standard library. Compare its output with the [reference values](proofs/scope.json). This check illustrates a condition in the argument. The claim and proof are in the local papers.
