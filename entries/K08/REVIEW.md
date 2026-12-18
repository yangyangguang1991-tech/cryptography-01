# K08 / Mathematical review

Eliminating private randomness across all blocklengths

[Statement](K08.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

At a fixed auxiliary record a nonzero Fourier character can have conditional mean of magnitude one. Its average absolute conditional mean is $`(x/(1+x))^{32}`$. Permitting an increase of blocklength is essential.

On a side not determined by Eve, the posterior collision probability averaged over Eve's label is strictly below one. Independent auxiliary blocks raise this number to a power. The two output bits have a fixed alphabet, so the continuity error need not depend on the size of Eve's processed alphabet.

Independent reserve blocks give conditional factorization. The table is fixed before choosing the channel and the assertion ranges over all lengths.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [122 · Separating one copy and eliminating local coins on blocks](papers/private-coins/main.pdf)

[TeX source](papers/private-coins/main.tex)

[Lines 81 to 90](papers/private-coins/main.tex#L81-L90)  
Compactness concerns the convex hull of posterior cost pairs. The equal-diagonal test gives the necessary cross mass. At the endpoint each deterministic case is a nonnegative mixture of products, and extra cells may remain isolated.

[Lines 92 to 112](papers/private-coins/main.tex#L92-L112)  
Completing the square gives minima 113 and 497. The positive discriminant margins refer to 4ac minus b squared. At x=26/25 the normalized lower bound is 33/17. Each of the 31 characters uses 32 independent flags. Disjoint reserves ensure product randomness conditional on the flags. Covariance costs at most three times variation since the Eve marginals coincide.

[Lines 115 to 122](papers/private-coins/main.tex#L115-L122)  
Randomized tables are fixed after averaging, before optimizing the channel. The entropy continuity estimate uses dimensions 2,2,4, independently of the degraded alphabet.

## Boundary of the claim

The blocklength changes. The equivalence is consistent with strict separation at a given length.

## Scope of the verification

Independent extra blocks on the two sides are needed for the variance bound. The resulting change of blocklength matters when comparing deterministic rules.

## Model and boundary checks

When Eve determines one side, keeping the record suffices. Otherwise use disjoint auxiliary blocks for the two tables. The construction changes the length from $`n`$ to $`n+2m`$, so the equivalence ranges over all lengths.

## Additional checks

Averaging squared random-table errors produces the posterior collision powers on disjoint auxiliary blocks. The continuity bound uses the binary output alphabet, so it stays uniform as the degradation alphabet grows.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C079 | example | Routine | Pass | [Replay](repro/receipts/example/k08.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
