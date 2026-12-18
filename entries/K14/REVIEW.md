# K14 / Mathematical review

Joint processing versus block products

[Statement](K14.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Thirteen two-coordinate channels cover the first 26 sites. Remaining sites can be ignored. This suffices for every larger length, including odd lengths, without any claim of minimality.

The two-site construction and the general partition obstruction have different length conditions. At $`t=1`$ the general inequality allows length 18, but it does not promise a two-site realization there. Exclusion of product channels uses the strict inequality $`x>1`$.

The obstruction uses the four-letter XOR source, positive integer block size and retained block outputs without further joint processing.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [082 · Joint Eve channels strictly outperform product channels for two stochastic bits on the four-letter source](papers/joint-channel/main.pdf)

[TeX source](papers/joint-channel/main.tex)

[Lines 54 to 108](papers/joint-channel/main.tex#L54-L108)  
A singleton active position kills the two-letter contrast. For product processing the local row span has codimension at most one. Light averaging eliminates the codimension case by heavy sign reversal, and affine independence excludes the full span.

[Lines 110 to 152](papers/joint-channel/main.tex#L110-L152)  
After centering, the tilted average shifts by H tensor H over 96 times (1+x) squared. A varying marginal supplies an independent direction. One contraction removes the second tensor, giving rank at least $`2^{m-1}`$.

[Lines 154 to 175](papers/joint-channel/main.tex#L154-L175)  
At m=13 this exceeds 200m+1. Rational elimination applies to each finite output pattern and invertible minor. Independent extra samples cannot help the product observer.

## [072 · Growing block size is necessary for products of Eve channels on the four-letter Renner–Wolf source](papers/growing-blocks/main.pdf)

[TeX source](papers/growing-blocks/main.tex)

[Lines 54 to 115](papers/growing-blocks/main.tex#L54-L115)  
Contracting the complement against raw rows isolates the all-heavy term and the class terms crossing the boundary. A fully shared label then forces two disagreeing signs.

[Lines 117 to 161](papers/growing-blocks/main.tex#L117-L161)  
A maximal short support is isolated by decomposable annihilators. Two fresh blocks kill the long tensors, and 2t+1 centered factors kill all low-order terms. This gives a rank bound after projection.

[Lines 163 to 195](papers/growing-blocks/main.tex#L163-L195)  
At k=10t+8 the parameter count is strictly lower than the retained rank. Cramer degrees include the free coefficients. Base encoding and the Eisenstein degree avoid all exceptional images simultaneously. Compact posterior supports also justify the finite-output reduction.

Further derivation in this text  
[Line 73](papers/growing-blocks/main.tex#L73)

## [002 · Adaptive class information and spectral erasure at all lengths](papers/adaptive-class/main.pdf)

[TeX source](papers/adaptive-class/main.tex)

[Lines 74 to 99](papers/adaptive-class/main.tex#L74-L99)  
The hidden and revealed residuals lie along different contrasts. Only matching nonempty signatures give conditional covariance.

[Lines 101 to 134](papers/adaptive-class/main.tex#L101-L134)  
At a decision-tree leaf the unobserved signs remain fair. Under independent algebraic variation of the two lists, no other pair contributes the same coefficient monomial. The deletion rule preserves all feasible hidden subsets before the monotone tests.

[Lines 136 to 156](papers/adaptive-class/main.tex#L136-L156)  
The equal-means obstruction follows by averaging the conditional variance over the postprocessed record, using the zero average residual separately at each mask.

## [109 · A necessary and sufficient parity test against the full opposite word](papers/parity-test/main.pdf)

[TeX source](papers/parity-test/main.tex)

[Lines 76 to 116](papers/parity-test/main.tex#L76-L116)  
The three one-position output vectors are linearly independent. Comparing the empty support separately forces the score to be known at each output. Once the score is fixed the remaining signed sums are necessary and sufficient.

[Lines 123 to 157](papers/parity-test/main.tex#L123-L157)  
Global reversal pairs the parity signs but a decision leaf covering the all-positive word must be a singleton. In the product obstruction an averaged light slice still has opposite heavy coefficients on the full outer product.

## Boundary of the claim

The product obstruction uses $`x>1`$. Joint processing in the examples works already for $`x\ge1`$. The length 26 is a sufficient construction length. The general estimate alone does not make it minimal. The obstruction uses the four-letter XOR source, positive integer block size and retained block outputs without further joint processing.

## Scope of the verification

The rank obstruction uses a finite union of minor charts. A result for bounded block size cannot be reduced to one fixed block decomposition without proof.

## Model and boundary checks

For 13 coordinate pairs the rank bound 4,096 exceeds 2,601 parameters. Omitting an odd last coordinate is allowed. The exclusion requires $`x>1`$ and retention of the entire block output. Further joint processing changes that model.

## Additional checks

The rank argument removes at most two short-support factors, two long products and 2t+1 centered factors. At t=1 and k=18 the general dimension inequality reads 2048>1801. The explicit length-26 construction has its own hypotheses.

### [growing-blocks](papers/growing-blocks/main.tex)

Independent block posteriors give a product support. Continuity extends minors from almost everywhere to the whole support. Caratheodory reduction within that support preserves every surviving tuple. The polynomial degree count then uses finitely many minors and the base expansion has no carries.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C086 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/adaptive-class.cjs.txt) |
| C087 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/growing-blocks.cjs.txt) |
| C088 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/joint-channel.cjs.txt) |
| C089 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/parity-test.cjs.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
