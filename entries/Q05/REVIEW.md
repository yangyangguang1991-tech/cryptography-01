# Q05 / Mathematical review

Limiting values in general dimension and finite priors

[Statement](Q05.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

A posterior bound requires a fair bit and the prescribed conditional state at each supported flag and key. The splitter receives only that ciphertext and flag. The strict limiting estimate $`0.5437938734`$ from Botteron improves the local $`0.543857349`$ limit estimate. The independent finite bound keeps its intercept $`0.543858479`$.

Averaging restrictions to uniform subsets gives the monotonicity direction. At atom cap $`a`$, extreme priors fill $`\lfloor1/a\rfloor`$ atoms and at most one residual atom. The diffuse-prior limit uses this squeeze. The sharper limiting constant and the estimate with a finite atom correction have different certificates.

Conditioning must preserve the specified input state. The prefix argument allows ties and zero weights. A better limit alone does not improve the intercept of a finite-prior estimate.

[Botteron](https://arxiv.org/abs/2612.27196v1), Proposition 5.1 and Theorem 5.2, gives the stronger uniform-limit upper bound $`0.5437938734`$ (strict). The diffuse-prior limit theorem here transfers this improvement to the same limit. It supplies no replacement intercept for the finite-prior estimate. The complementary-labels paper compares the local reflections from Appendix A.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [172 · A finite certificate for the uniform spectral bound](papers/uniform-transfer/main.pdf)

[TeX source](papers/uniform-transfer/main.tex)

[Lines 81 to 94](papers/uniform-transfer/main.tex#L81-L94)  
Balanced direct sums permit a continuous path to constant menus, giving an exact target eigenvalue even if the original strategy merely exceeds it. Averaging the right eigenvector equations is valid on formal words. The four commuting sign probabilities give both endpoints for a.

[Lines 96 to 109](papers/uniform-transfer/main.tex#L96-L109)  
Each unmatched mark forces the opposite choice. There are 2j-f fixed labels and r+s-u-2j+f free choices, giving exponent u-f after normalization. Only positivity of these compressions is required.

[Lines 111 to 123](papers/uniform-transfer/main.tex#L111-L123)  
The equations have degree one in reciprocal size. The matching polynomials have degree at most eight. The nine Bernstein support tests maximize an affine function on the exact a interval and the other moment boxes, including reciprocal size zero.

## [056 · Finite-key and nonuniform bounds for anticommuting encodings by interpolation of moment certificates](papers/finite-priors/main.pdf)

[TeX source](papers/finite-priors/main.tex)

[Lines 62 to 101](papers/finite-priors/main.tex#L62-L101)  
The signed letters have no relation across distinct labels within one family beyond cancellation of adjacent repetitions. Independent disjoint blocks produce the affine positive combination with overlap at least one over the number of blocks.

[Lines 112 to 133](papers/finite-priors/main.tex#L112-L133)  
The interpolation correction uses the difference of two slopes before taking absolute values, with the earlier slope first.

[Lines 136 to 180](papers/finite-priors/main.tex#L136-L180)  
The small-key estimate follows by squaring the weighted sum. Restriction preserves expected success and the prefix mixture telescopes to the largest posterior atom. This conditional application requires a fair sign and the same prescribed state even after conditioning on the flag.

Further derivation in this text  
[Line 63](papers/finite-priors/main.tex#L63) · [Line 93](papers/finite-priors/main.tex#L93) · [Line 146](papers/finite-priors/main.tex#L146) · [Line 148](papers/finite-priors/main.tex#L148) · [Lines 174 to 177](papers/finite-priors/main.tex#L174-L177) · [Line 180](papers/finite-priors/main.tex#L180)

## [026 · Two complementary sources give a joint guessing probability of 17/32 for Clifford encryption](papers/complementary-labels/main.pdf)

[TeX source](papers/complementary-labels/main.tex)

[Lines 78 to 133](papers/complementary-labels/main.tex#L78-L133)  
Check the orthogonal three by three blocks and the two imaginary signs. The joint matrix has entry sum three for each fixed bit pair.

[Lines 135 to 185](papers/complementary-labels/main.tex#L135-L185)  
Different peripheral factors can be contracted separately despite the shared center. Orthogonality of the one-leaf perturbations kills all off-diagonal terms. Dropping the remaining positive projection gives the claimed gain.

[Lines 186 to 232](papers/complementary-labels/main.tex#L186-L232)  
The string reflections implement right multiplication. Complex conjugation on the entangled input and separate summands realize the identical-tuple convention.

## [127 · An explicit counterexample to the anticommuting monogamy bound](papers/rational-reflections/main.pdf)

[TeX source](papers/rational-reflections/main.tex)

[Lines 72 to 118](papers/rational-reflections/main.tex#L72-L118)  
The phase of the controlled word removes the extra generator. Pull back the joint transition separately, since compressing a product need not multiply compressions.

[Lines 120 to 167](papers/rational-reflections/main.tex#L120-L167)  
The order-four orthogonal blocks yield Hermitian reflections after dilation. Pairing their entries against the maximally entangled label gives the same four branch sums.

[Lines 169 to 205](papers/rational-reflections/main.tex#L169-L205)  
The center compression removes the unexcited component. The single-site projection supplies the extra squared-over-mean term and the final polynomials are positive starting at 218.

## Boundary of the claim

The limit is bounded, with no claim of attaining either upper estimate. The nonuniform statement alone gives the weaker limiting constant for diffuse priors. The transfer script and the originating dual are separate from the physical construction. The classical-flag extension requires conditional fairness and the original ciphertext at each supported key, sign and flag.

## Scope of the verification

For a flag known before splitting, the plaintext must be fair at each supported key and flag. Given key, plaintext and flag, the conditional ciphertext must equal the prescribed state with no extra correlated input. The five-key construction reaches one under fairness alone.

## Model and boundary checks

A conditional ciphertext can disclose information even when the averaged state and the conditional signs pass their tests. Conditioning on a flag must preserve the specified state for every supported key and sign. The sharper asymptotic constant applies to a uniform prior.

## Additional checks

Restricting a fixed strategy to a uniform subset preserves its average. Convexity and the vertices of the capped simplex squeeze a diffuse prior between two uniform values. The tighter limiting upper bound uses its own transfer certificate.

### [finite-priors](papers/finite-priors/main.tex)

The alternating row interpolation uses mr at least K-6. In the physical realization the two crossing signs cancel, giving commuting algebras. Reading their common block leaves all success projectors intact. For the clipped simplex any two fractional coordinates can move oppositely.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C123 | basis | Routine | Pass | [Replay](repro/receipts/basis/verify.py.txt) |
| C131 | reflection | Routine | Pass | [Replay](repro/receipts/reflection/verify_clifford.py.txt) |
| C132 | reflection | Routine | Pass | [Replay](repro/receipts/reflection/verify_gain.py.txt) |
| C133 | reflection | Routine | Pass | [Replay](repro/receipts/reflection/verify_physical.py.txt) |
| C154 | analytic-limit | Routine | Pass | [Replay](repro/receipts/analytic-limit/verify-limit.py.txt) |
| C155 | analytic-limit | Routine | Pass | [Replay](repro/receipts/analytic-limit/verify-upper.py.txt) |
| C156 | uniform | Routine | Pass | [Replay](repro/receipts/uniform/verify-transfer.py.txt) |
| C157 | priors | Routine | Pass | [Replay](repro/receipts/priors/check.py.txt) |
| D024 | orbit-upper | Extended | Pass | [Replay](repro/receipts/orbit-upper/verify.py.txt) |
| D025 | orbit-upper | Extended | Pass | [Replay](repro/receipts/orbit-upper/independent.py.txt) |
| D026 | orbit-upper | Extended | Pass | [Replay](repro/receipts/orbit-upper/permuted.py.txt) |
| D027 | orbit-upper | Extended | Pass | [Replay](repro/receipts/orbit-upper/second.py.txt) |
| S038 | [Program](proofs/flag.py) | Supplementary | Pass | [Replay](repro/receipts/S038-recalculation.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
