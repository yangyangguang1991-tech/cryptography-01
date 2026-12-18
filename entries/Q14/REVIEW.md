# Q14 / Mathematical review

Nonuniform keys and collision parameters

[Statement](Q14.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

At a supported flag the sign is conditionally uniform and the ciphertext law is unchanged given the key and sign. No other correlated input is supplied. Failure of the posterior criterion gives a relaxation gap only.

After zero-weight keys are removed, the secular sum is decreasing. Substitution of $`2r`$ gives half the sum in the criterion. At the uniform prior this sum before halving equals $`K/(1+\sqrt K)`$, giving the boundary between seven and eight. A larger relaxation value need not be realized physically.

A central replacement improves four times the winning projection minus the identity. The prior tests must be applied separately after conditioning.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [177 · Weighted moment optima and the exact scope of a square comparison](papers/weighted-squares/main.pdf)

[TeX source](papers/weighted-squares/main.tex)

[Lines 81 to 106](papers/weighted-squares/main.tex#L81-L106)  
Expanding the h-weighted variance gives the first relaxation bound. In the supercritical case $`\lambda N`$ is the h-average of $`\lambda/(\lambda+2p_i)`$, exceeding one half. The rank-one G is semidefinite, and the added diagonal makes F definite.

[Lines 108 to 134](papers/weighted-squares/main.tex#L108-L134)  
The row identity reduces to $`X_a^2`$ plus a weighted sum of $`P_i`$. The inverse is taken at a positive shift. The two projections have equal trace and their cubic difference forces a positive eigenvalue. The constructed unit directions suppress only off-diagonal terms by t, producing t times l before normalization.

[Lines 136 to 146](papers/weighted-squares/main.tex#L136-L146)  
The two interpolation remainders have opposite signs. Taking the large-alphabet limit yields L(L-1). On the conjugate pair the s=2 test changes sign between even K=10 and 12. The incidence eigenvalue controls X-Q independently of the failed square comparison.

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

## [176 · Two-key compression and an exact weighted value for anticommuting receiver measurements](papers/weighted-pair/main.pdf)

[TeX source](papers/weighted-pair/main.tex)

[Lines 70 to 92](papers/weighted-pair/main.tex#L70-L92)  
Compression removes the referee linear terms because the untouched receiver separates the sign sectors. The two compressed signs cancel in the product.

[Lines 94 to 138](papers/weighted-pair/main.tex#L94-L138)  
The flag swap realizes the Gram matrix and tracing the flags erases all cross terms, preserving the required marginal. The secular equation decreases from infinity to zero.

[Lines 139 to 208](papers/weighted-pair/main.tex#L139-L208)  
Fractional coverage can be trimmed vertex by vertex. Central labels commute with the remaining game, so conditioning is legitimate. The two ranges overlap since the square estimate only needs n minus two at most twice the square root of K.

## Boundary of the claim

A shared collision probability does not give a classification of all physical values. Pairwise restrictions on the receiver measurements give a separate optimization. A moment upper bound requires an attaining strategy for equality. Failure of the criterion establishes a gap only in the relaxation. The classical-flag extension requires conditional fairness and the original ciphertext at each supported key, sign and flag.

## Model and boundary checks

Conditioning can destroy the equality criterion. Give one key half the mass and distribute the rest equally over 257 keys. The full sum is at most $`3/2`$, while the tail posterior alone gives $`257/(1+\sqrt{257})>2`$.

## Additional checks

Conditional fairness, the original conditional ciphertext and absence of additional correlated inputs justify averaging the finite-prior upper bound. Test the first-level equality condition separately for each supported posterior.

### [weighted-squares](papers/weighted-squares/main.tex)

The active matrix G is an outer product. It may be singular. The bound $`\lambda N>1/2`$ forces each $`d_i`$ below one half, which gives strict definiteness of F through its diagonal increment. The interpolation remainder for f squared has the opposite sign to that for f.

### [finite-priors](papers/finite-priors/main.tex)

The alternating row interpolation uses mr at least K-6. In the physical realization the two crossing signs cancel, giving commuting algebras. Reading their common block leaves all success projectors intact. For the clipped simplex any two fractional coordinates can move oppositely.

### [weighted-pair](papers/weighted-pair/main.tex)

The weighted rank-one comparison gives the root $`\sum_i p_i/(s-p_i)=1`$. A fractional clique may pass excess weight to its subset lacking the overcovered vertex, which leaves every other coverage unchanged. This uses the specified anticommutation graph.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C157 | priors | Routine | Pass | [Replay](repro/receipts/priors/check.py.txt) |
| D024 | orbit-upper | Extended | Pass | [Replay](repro/receipts/orbit-upper/verify.py.txt) |
| D025 | orbit-upper | Extended | Pass | [Replay](repro/receipts/orbit-upper/independent.py.txt) |
| D026 | orbit-upper | Extended | Pass | [Replay](repro/receipts/orbit-upper/permuted.py.txt) |
| D027 | orbit-upper | Extended | Pass | [Replay](repro/receipts/orbit-upper/second.py.txt) |
| S027 | [Program](proofs/example.py) | Supplementary | Pass | [Replay](repro/receipts/S027-recalculation.txt) |
| S039 | [Program](proofs/flag.py) | Supplementary | Pass | [Replay](repro/receipts/S039-recalculation.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Exact example

Check that a supported posterior can fail the equality test even when the prior passes. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.

## Finite scope check

Run `python -I -B proofs/scope.py` in this entry folder. The [calculation](proofs/scope.py) uses only the Python standard library. Compare its output with the [reference values](proofs/scope.json). This check illustrates a condition in the argument. The claim and proof are in the local papers.
