# Boolean functions, secret sharing and prediction

Information and Computation: Classical and Quantum · **Cryptography, Volume I** · CRY-01

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

[All subjects](../README.md) · [Catalog](../CATALOG.md) · [Verification](../CHECKS.md)

## CRY-01-A01 · Worst-case inner-product extraction with biased seeds in four regimes

Let $`X\in\mathbb F_2^n`$ have $`H_{\min}(X)\ge2`$, where $`n\ge3`$ and $`t=2^{n-3}`$. Assume $`S\in\mathbb F_2^n\setminus\{0\}`$ is independent of $`X`$ and $`\max_s\Pr[S=s]\le c`$ with $`1/(8t-1)\le c\le1`$. Twice the largest total variation distance of $`(S,S\cdot X)`$ from $`(S,U_1)`$ is successively $`(3t-1)c`$, $`(1+(t-1)c)/2`$, $`(2t-1)c`$ and $`1`$. The transitions occur at the reciprocals of $`5t-1`$, $`3t-1`$ and $`2t-1`$, in that order. For $`t=1`$ the last transition is at the endpoint $`c=1`$.

Independence is imposed throughout the optimization. A pointwise bound on the largest posterior atom implies the same bound on average guessing probability. The reverse need not hold. A distance bound proved under the pointwise hypothesis need not extend to the average constraint alone. The finite check enumerates all quadruples for three and four bits.

[Entry](../entries/A01/README.md) · [Technical papers from page 3](../entries/A01/A01.pdf#page=3) · [Review](../entries/A01/REVIEW.md) · [Evidence](../entries/A01/EVIDENCE.md)

## CRY-01-A02 · Classical and quantum gaps in three-bit privacy amplification

For a uniform nonzero three-bit seed independent of the joint system of the source and its side information, set the guessing-probability budget to $`1/4`$. The largest distances from a fair inner-product bit with no, classical and quantum information are $`1/7`$, $`9/56`$ and $`1/(2\sqrt7)`$ respectively. A qubit suffices for the last value.

The Walsh program checks the two classical statements. The independent quantum argument has separate hypotheses. The three numerical optima refer to this dimension and this entropy budget.

[Entry](../entries/A02/README.md) · [Technical papers from page 2](../entries/A02/A02.pdf#page=2) · [Review](../entries/A02/REVIEW.md) · [Evidence](../entries/A02/EVIDENCE.md)

## CRY-01-A03 · Four-party thresholds under weak privacy and binary classification

In zero-error sharing of a bit with equality of unauthorized supports, the minimum possible largest share alphabet for threshold three out of four is four. Every threshold $`3\le t<n`$ requires at least one alphabet of size four or larger. Binary alphabets suffice exactly at $`t=1,n`$.

Bogdanov and Chen, Theorem 1, give the four-symbol upper bound. Here the exclusion uses ordered supports without anonymity. Equal supports do not require equal probabilities. We claim no priority.

[Entry](../entries/A03/README.md) · [Technical papers from page 3](../entries/A03/A03.pdf#page=3) · [Review](../entries/A03/REVIEW.md) · [Evidence](../entries/A03/EVIDENCE.md)

## CRY-01-A04 · Erasure prediction curves for fair secrets on seven and eight bits

Let $`f`$ be a balanced sign on independent fair bits. Independently of the input, reveal the bits independently with common probability $`p`$ and maximize $`\Phi=\mathbb E|\mathbb E[f\mid\text{view}]|`$. For $`0\le p\le1/2`$ and $`x=p/(1-p)`$ the optimum in each of dimensions seven and eight is the maximum over the corresponding coefficient vectors in Section 1 of the entry article, evaluated as $`\sum_k a_k x^k/[2^n(1+x)^n]`$. Prediction succeeds with probability $`(1+\Phi)/2`$.

The nine coefficients of B can also be obtained directly from weights $`(9,8,7,6,6,5,4,4)`$. That calculation only establishes attainment. The sorting reduction and the exhaustive envelope checks establish the upper bound. Ivanisvili and Xie already gave a five-bit counterexample at $`p=0.40`$. This result uses a different dimension and an entire interval.

[Entry](../entries/A04/README.md) · [Technical papers from page 3](../entries/A04/A04.pdf#page=3) · [Review](../entries/A04/REVIEW.md) · [Evidence](../entries/A04/EVIDENCE.md)

## CRY-01-A05 · An infinite separation from odd functions and balanced halfspaces

Retain each coordinate independently with probability $`p`$, independently of the input. For every sufficiently large multiple of four $`n`$, one balanced sign beats every odd sign in erasure prediction throughout $`0<p\le1/(n^5+1)`$. Odd signs include the balanced affine thresholds. Separately, eight is the least dimension admitting a strict separation for some $`p\in(0,1/2]`$.

The small interval shrinks with dimension. The two-pair finite tests and the eight-bit exhaustive proof have different roles. Earlier majority counterexamples alone do not give separation from every odd function.

[Entry](../entries/A05/README.md) · [Technical papers from page 3](../entries/A05/A05.pdf#page=3) · [Review](../entries/A05/REVIEW.md) · [Evidence](../entries/A05/EVIDENCE.md)

## CRY-01-A06 · Optimal perturbation by one opposite-sign swap of majority

Assume independent fair signs and an independent mask with permutation-invariant law, including independent retention with probability $`p`$. For odd $`n`$ exchange the labels of one positive and one negative input of majority. Flipping $`u,-u`$ with $`\sum u_i=1`$ maximizes the erasure prediction bias over this entire class simultaneously for every retention probability $`0\le p\le1`$.

Gopi's boundary construction and the five-dimensional counterexample of Ivanisvili and Xie precede this comparison. It concerns exactly one exchange. It does not optimize arbitrary balanced truth tables. The finite program also compares small dimensions to a larger majority.

[Entry](../entries/A06/README.md) · [Technical papers from page 2](../entries/A06/A06.pdf#page=2) · [Review](../entries/A06/REVIEW.md) · [Evidence](../entries/A06/EVIDENCE.md)

## CRY-01-A07 · Critical perturbations of Gaussian stability for majority

Let $`m`$ be majority on odd $`n`$ fair signs and write $`S_f(\rho)=\mathbb E f(X)f(Y)`$ for independent coordinate pairs of correlation $`\rho`$. Let $`R`$ be the smallest Hamming fraction of edits giving $`S_f(\rho)<2\arcsin(\rho)/\pi`$. For fixed $`0<\rho<1`$, the limits of $`nR`$ for unrestricted and monotone edits respectively are $`\rho/(4\pi\sqrt{1-\rho^2})`$ and $`\rho/(8\sqrt{1-\rho^2}\arcsin\rho)`$.

The limiting statements are research claims. The local calculations test the spectrum, margins and constructions at finite dimensions. They cannot establish uniformity in a moving correlation or sharpness of the separate erasure radius.

[Entry](../entries/A07/README.md) · [Technical papers from page 2](../entries/A07/A07.pdf#page=2) · [Review](../entries/A07/REVIEW.md) · [Evidence](../entries/A07/EVIDENCE.md)

## CRY-01-A08 · A conditional spectral bound for affine threshold functions

For independent coordinate retention with probability $`p`$, if every balanced sign in odd dimension obeys the revised Gaussian erasure bound for $`0<p<1/2`$, every affine threshold sign $`f`$ obeys $`W_0(f)+W_1(f)\ge 2/\pi`$. Here $`W_j`$ sums squared Walsh coefficients of degree $`j`$.

The singleton weight alone does not determine the full erasure curve. The finite spectral comparison is restricted to the specified classes and cannot be used as a nine-variable optimum over all balanced signs. The executable examples check 20 affine lifts and 60 erasure comparisons. The implication is proved analytically and assumes the revised conjecture.

[Entry](../entries/A08/README.md) · [Technical papers from page 3](../entries/A08/A08.pdf#page=3) · [Review](../entries/A08/REVIEW.md) · [Evidence](../entries/A08/EVIDENCE.md)

## CRY-01-A09 · Biased-seed extraction with quantum side information of arbitrary dimension

For an $`n`$-bit classical $`X`$ with $`n\ge2`$ and quantum side information $`E`$ of arbitrary finite dimension, assume unsmoothed $`H_{\min}(X\mid E)\ge n-1`$ and an independent public nonzero binary seed with law $`q`$. When the optimization ranges over all finite dimensions of $`E`$, the largest trace distance of the inner product from a fair bit given the seed and side system is $`\|q\|_2/2`$.

Uniform seeds give $`1/(2\sqrt{2^n-1})`$. The three-bit instance is $`1/(2\sqrt7)`$. The entropy assumption varies with dimension. Fixed entropy two for an unassisted source defines a different optimization. The upper bound holds in every finite dimension. Its optimum allows the dimension to vary and need not be attained in a prescribed dimension.

[Entry](../entries/A09/README.md) · [Technical papers from page 2](../entries/A09/A09.pdf#page=2) · [Review](../entries/A09/REVIEW.md) · [Evidence](../entries/A09/EVIDENCE.md)

## CRY-01-A10 · The constant-field conjecture in the secret-sharing appendix

We reprove a consequence of Proposition 6.1 of Adams and Hyde. Let $`q`$ be prime, $`d\ge1`$ divide $`q-1`$, and $`T`$ be transcendental over $`\mathbb F_q`$. For every monic $`f\in\mathbb F_q[X]`$ of degree $`d`$, the splitting field of $`f(X)-T`$ over $`\mathbb F_q(T)`$ has constant field $`\mathbb F_q`$.

This deduction uses Adams and Hyde, Proposition 6.1, and Micheli, Propositions 3.1 and 3.3. The weighted bound applies to sufficiently large primes at fixed degree. We claim no priority.

[Entry](../entries/A10/README.md) · [Technical papers from page 3](../entries/A10/A10.pdf#page=3) · [Review](../entries/A10/REVIEW.md) · [Evidence](../entries/A10/EVIDENCE.md)
