# Secret-key rates, source models and quantum side information

Information and Computation: Classical and Quantum · **Cryptography, Volume I** · CRY-01

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

[All subjects](../README.md) · [Catalog](../CATALOG.md) · [Verification](../CHECKS.md)

## CRY-01-R01 · One-way key thresholds for four-letter and Latin-square sources

For the Latin-square source the one-way rate in either direction is positive exactly at $`x<1/3`$. Simulation of the legitimate marginal channel from Eve's marginal channel is possible exactly at $`x\ge1/2`$. For four letters $`x=8a`$, giving $`1/24`$ and $`1/16`$.

For four letters the interval $`1/24\le a<\sqrt2/8`$ has zero one-way rate but positive two-way rate using the external two-symbol witness in Appendix H of Pauwels, Gisin and Renner. Simulation requires more noise than vanishing one-way rate.

[Entry](../entries/R01/README.md) · [Technical papers from page 3](../entries/R01/R01.pdf#page=3) · [Review](../entries/R01/REVIEW.md) · [Evidence](../entries/R01/EVIDENCE.md)

## CRY-01-R02 · Closed form for intrinsic information of Latin-square sources

For order $`q`$ put $`t=x/(1+x)`$. Intrinsic information in bits equals $`(1-t)\log_2(q)/2+f(t)`$, where $`f(t)=1-h_2(t)`$ for $`t\le1/2`$ and zero thereafter.

For four letters at $`x\ge1`$ the answer is $`1/[2(1+x)]`$. This is a key-rate upper bound. Its strict positivity cannot decide distillability.

[Entry](../entries/R02/README.md) · [Technical papers from page 3](../entries/R02/R02.pdf#page=3) · [Review](../entries/R02/REVIEW.md) · [Evidence](../entries/R02/EVIDENCE.md)

## CRY-01-R03 · A covariance criterion for positive two-way key rates

A finite memoryless classical source has positive two-way rate exactly when some finite power has a positive-mass rectangle and local signs $`h,k`$ with $`\small 4\operatorname{Cov}(h,k)>\operatorname{Var}(\mathbb E[h+k\mid Z])`$ after conditioning. Allowing nonnegative acceptance weights and real scores gives the same existence test.

The blocklength is existential. A finite negative search cannot decide zero rate in general. For a fixed rational rectangle the real-score test is a rational symmetric-matrix sign test.

[Entry](../entries/R03/README.md) · [Technical papers from page 3](../entries/R03/R03.pdf#page=3) · [Review](../entries/R03/REVIEW.md) · [Evidence](../entries/R03/EVIDENCE.md)

## CRY-01-R04 · Reducing the high-noise zero-rate question to a uniform 14-cell source

Write $`S_q(x)`$ for the unrestricted two-way rate. For $`0\le x\le y`$, $`(1+y)S_q(y)\le(1+x)S_q(x)`$. In the four-letter model zero rate for every $`x\ge\sqrt2`$ is equivalent to zero rate on a single uniform fourteen-cell source.

The reduction preserves the quantifier over all finite blocklengths. Monotonicity gives an initial interval of positivity. It does not by itself decide membership at a boundary or the uniform source's rate.

[Entry](../entries/R04/README.md) · [Technical papers from page 2](../entries/R04/R04.pdf#page=2) · [Review](../entries/R04/REVIEW.md) · [Evidence](../entries/R04/EVIDENCE.md)

## CRY-01-R05 · Minimum size of a positive-rate witness at high noise

For the uniform fourteen-cell critical source consider a witness with disjoint deterministic lists on one side and nonnegative filters on the other. We exclude such witnesses at one and two copies, and at arbitrary length when the two lists on the specified side contain at most five words in total.

Both deterministic sides of a prospective witness must use at least six words and at least three copies under these exclusions. Neither a three-copy witness nor the same five-word exclusion for every weighted presentation follows. The case enumeration is included with its orbit data and verification code.

[Entry](../entries/R05/README.md) · [Technical papers from page 3](../entries/R05/R05.pdf#page=3) · [Review](../entries/R05/REVIEW.md) · [Evidence](../entries/R05/EVIDENCE.md)

## CRY-01-R06 · Further exclusions using codewords, weights and small supports

For the four-letter source and a one-copy binary filter with disjoint deterministic lists on one side and arbitrary nonnegative weights on the other, the critical cross weight is $`x=\sqrt2`$. Additional restricted tests concern small codebooks, three-copy linear cosets and identical equally weighted six-word sets on both sides at lengths two and three.

The enumeration excludes positive quadratic directions at the tested rectangles with equal weights on a common set of six words. Nonpositive curvature there leaves finite-amplitude overlapping witnesses undecided. Unequal weights, different supports and unbounded codebooks remain outside that enumeration. No unrestricted zero-rate inference follows.

[Entry](../entries/R06/README.md) · [Technical papers from page 3](../entries/R06/R06.pdf#page=3) · [Review](../entries/R06/REVIEW.md) · [Evidence](../entries/R06/EVIDENCE.md)

## CRY-01-R07 · Computability of the critical noise for a fixed number of words

For the four-letter XOR source and nonnegative local filter weights, fix $`m\ge2`$ and bound the number of distinct words used on a specified side across its two logical filters by $`m`$. The restricted positivity set is $`[0,\xi_m)`$, with a computable threshold, real algebraic when finite. In particular $`\xi_2=\xi_3=\sqrt2`$.

The finite reduction is needed before elimination. The unrestricted endpoint is $`\sup_m\xi_m`$, since any finite witness uses finitely many words. Computability or algebraicity of the supremum does not follow.

[Entry](../entries/R07/README.md) · [Technical papers from page 3](../entries/R07/R07.pdf#page=3) · [Review](../entries/R07/REVIEW.md) · [Evidence](../entries/R07/EVIDENCE.md)

## CRY-01-R08 · Information revealed by a public interactive transcript

Merge the two light symbols of one party to form $`U=u(X)`$ and retain both heavy labels. Among protocols with $`I(X^n;F\mid U^n)=o(n)`$ for public transcript $`F`$, the four-letter rate is positive exactly at $`a<1/8`$.

The complete letters may be reused at extraction. The restriction applies to public discussion. The interval $`1/8\le a<\sqrt2/8`$ admits an unrestricted positive-rate witness.

[Entry](../entries/R08/README.md) · [Technical papers from page 2](../entries/R08/R08.pdf#page=2) · [Review](../entries/R08/REVIEW.md) · [Evidence](../entries/R08/EVIDENCE.md)

## CRY-01-R09 · Two-way simulation for partitions and finite group quotients

For class-preserving local partitions of a Latin-square source the intrinsic information is $`f(t)+(1-t)C/2`$, with $`t=x/(1+x)`$ and $`f(t)=1-h_2(t)`$ up to one half and zero above it. Here $`C`$ is the lower convex envelope at the uniform label law of the sum of the light- and heavy-block mutual informations as functions of the posterior label law.

The convex optimization applies to arbitrary class-preserving partitions. The stronger equivalence of secret-key rates uses the group structure. It leaves the quotient's numerical two-way rate to be determined.

[Entry](../entries/R09/README.md) · [Technical papers from page 3](../entries/R09/R09.pdf#page=3) · [Review](../entries/R09/REVIEW.md) · [Evidence](../entries/R09/EVIDENCE.md)

## CRY-01-R10 · Coherent quantum lifts of four-letter sources and local dimension reduction

For the specified coherent lift of the four-letter distribution, write $`v=x/\sqrt2`$. The state is entangled for every finite $`v\ge0`$ and has positive partial transpose exactly when $`v\ge1`$. For $`v\ge1`$, projecting either party onto the orthogonal complement of any complex line contained entirely in one class yields a separable operator.

The projection removes one complex line lying entirely within either class on one side. Lines mixing the two classes are outside the result. The quantum statement gives no classical zero-key conclusion. Both matching vectors have squared norm three. The mixture uses their unnormalized outer products.

[Entry](../entries/R10/README.md) · [Technical papers from page 2](../entries/R10/R10.pdf#page=2) · [Review](../entries/R10/REVIEW.md) · [Evidence](../entries/R10/EVIDENCE.md)

## CRY-01-R11 · A pairwise criterion for multiletter sources with quantum side information

Let $`P`$ be a finite joint law with $`P_{ii}>0`$ for every $`i`$. Suppose Eve receives pure correct states with Gram matrix $`G`$ and distinct orthogonal error flags also orthogonal to the correct states. Assume the probability matrix can be symmetrized by positive diagonal scaling and phases of the correct vectors can be chosen so that $`G_{ij}=\prod_{S:\,|S\cap\{i,j\}|=1}c_S`$ for distinct $`i,j`$, with one factor $`c_S\in(0,1]`$ per cut. An empty product is one. Positive rate is equivalent to a pair with $`|G_{ij}|^2>\sqrt{P_{ij}P_{ji}/(P_{ii}P_{jj})}`$.

The stated structural hypotheses suffice for the converse. We assume positive diagonal masses for the tested letters and do not claim necessity of each condition. The external zero-rate criterion and its application here have distinct scopes. An arbitrary Gram matrix need not have a cut representation.

[Entry](../entries/R11/README.md) · [Technical papers from page 2](../entries/R11/R11.pdf#page=2) · [Review](../entries/R11/REVIEW.md) · [Evidence](../entries/R11/EVIDENCE.md)

## CRY-01-R12 · A directed-cycle criterion for asymmetric flags

On matches Eve sees one common flag and on errors the ordered pair. With positive diagonal masses $`d_i`$, absence of a directed cycle with $`\prod P_{ij}<\prod d_i`$ characterizes zero intrinsic information and separability of the corresponding coherent state. A violating cycle of length two or three suffices for positive key.

On at most three symbols the short cycles exhaust simple cycles. On four cyclic labels take weights $`1,1/2,4,4`$ by displacement. All short tests pass and the forward four-cycle has product $`1/16`$. The longer-cycle positive-key question is left open. The equivalence uses one common matching flag and distinct ordered error flags. Other disclosures need a separate analysis.

[Entry](../entries/R12/README.md) · [Technical papers from page 3](../entries/R12/R12.pdf#page=3) · [Review](../entries/R12/REVIEW.md) · [Evidence](../entries/R12/EVIDENCE.md)

## CRY-01-R13 · Critical zero-rate certificates and a five-symbol obstruction

For a pairwise critical source with positive diagonal and mutually orthogonal error flags perpendicular to the span of all matching states, the auxiliary zero-rate certificate exists exactly when the nonzero-overlap components are cliques, their directed triangle products balance, and nonnegative subset weights satisfy the singleton, pair and triple moment equations in each component. Four-letter restrictions may all pass even when the full five-letter source fails.

The five-letter source and every positive finite tensor power of it fail this certificate test. Each four-letter restriction has a certificate, which also tensors on that restriction. It does not establish positive distillable key for the five-letter example. The error flags must be mutually orthogonal and perpendicular to every matching state. Pairwise orthogonality alone leaves the model underspecified.

[Entry](../entries/R13/README.md) · [Technical papers from page 3](../entries/R13/R13.pdf#page=3) · [Review](../entries/R13/REVIEW.md) · [Evidence](../entries/R13/EVIDENCE.md)
