# K07 / Mathematical review

Separating deterministic and randomized binarizations

[Statement](K07.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The quantifiers are universal over deterministic one-letter pairs, then existential over channels. The four cross types are indexed independently of the two shared polynomials. Each cross type occurs twice.

The block accounting is $`1+62+62=125`$. The two auxiliary lists have to be disjoint for conditional independence of the local randomizations. The strict lower margin at $`26/25`$ must survive the entire approximation error, averaged over the output slices for each fixed channel.

For each fixed channel the perturbation bound averages over its outputs. A rare individual slice can have much larger error.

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

The length 125 is sufficient. No minimum length or positive key rate is claimed. The local program verifies the integer inequalities, including the perturbation margin. For each fixed channel the perturbation bound averages over its outputs. A rare individual slice can have much larger error.

## Scope of the verification

The indicator test first requires $`x\ge1`$. The perturbed correlation example certifies its stated length without proving minimality or a positive key rate.

## Model and boundary checks

Each nonzero character uses 32 columns. Subtract the three variation losses after taking the worst endpoint. The remaining covariance slack certifies a sufficient blocklength of 125, without excluding shorter blocks.

## Additional checks

The scaled strict margin at 26/25 is 792/25. Each nonzero Fourier character uses 32 auxiliary coordinates, and the two disjoint lists of 62 leave one core site out of 125. For each channel the perturbation estimate is averaged over outputs. The resulting bound is uniform over channels.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C078 | separation | Routine | Pass | [Replay](repro/receipts/separation/separation.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
