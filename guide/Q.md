# Quantum guessing, encryption and moment bounds

Information and Computation: Classical and Quantum · **Cryptography, Volume I** · CRY-01

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

[All subjects](../README.md) · [Catalog](../CATALOG.md) · [Verification](../CHECKS.md)

## CRY-01-Q01 · A physical counterexample to the universal anticommuting encryption bound

For each finite anticommuting family with $`K\ge2`$, a physical distribution channel followed by two separated measurements attains $`17/32`$ on each key and bit. The combined constructions give a candidate counterexample to the uniform bound of Botteron et al., Conjecture 1, for every $`K\ge179`$.

The smallest violating key count lies between 77 and 179 inclusive. Its exact location and the exact limiting score remain open. The claim concerns one candidate for unclonable encryption.

[Entry](../entries/Q01/README.md) · [Technical papers from page 3](../entries/Q01/Q01.pdf#page=3) · [Review](../entries/Q01/REVIEW.md) · [Evidence](../entries/Q01/EVIDENCE.md)

## CRY-01-Q02 · Unrestricted physical success probabilities for finitely many keys

For a uniformly chosen key, the optimal physical probability of joint success is $`p_K=(1+1/\sqrt K)/2`$ for $`1\le K\le70`$. We give an attaining strategy and verify matching upper bounds by finite moment certificates.

The fourth-level gap at 71 marks the end of this proof of physical equality. It supplies no physical violation at 71. At degree five Botteron proves equality through 76. The comparison leaves 77 through 178 unsettled. The trivial one-key case is treated separately.

[Entry](../entries/Q02/README.md) · [Technical papers from page 3](../entries/Q02/Q02.pdf#page=3) · [Review](../entries/Q02/REVIEW.md) · [Evidence](../entries/Q02/EVIDENCE.md)

## CRY-01-Q03 · Exact thresholds for moment relaxations at levels two through four

In the signed moment hierarchy the second, third and fourth relaxations coincide with $`p_K`$ precisely through $`K=16,40,70`$ respectively. The least successful levels on 2 through 7, 8 through 16, 17 through 40 and 41 through 70 are respectively 1, 2, 3 and 4.

Feasible truncated moments need not have a quantum realization. The first relaxation gap cannot identify the first physical counterexample. The bounds quoted here refer to the particular normalization in the papers.

[Entry](../entries/Q03/README.md) · [Technical papers from page 3](../entries/Q03/Q03.pdf#page=3) · [Review](../entries/Q03/REVIEW.md) · [Evidence](../entries/Q03/EVIDENCE.md)

## CRY-01-Q04 · Structure of optimal strategies and robust recovery

For each $`2\le K\le70`$ at equality in the uniform game, both local sign registers can be recovered up to local isometries. For fixed $`K`$ the trace-distance exponents in the score deficit are $`1/2`$ for general-channel Choi states and $`1/4`$ for the isometric realization analyzed here.

Constants can depend on $`K`$. These are Choi-state comparisons in the stated models. The finite reserve check alone gives neither optimality of the exponents nor a worst-input channel norm bound. Sharpness requires the reverse examples.

[Entry](../entries/Q04/README.md) · [Technical papers from page 3](../entries/Q04/Q04.pdf#page=3) · [Review](../entries/Q04/REVIEW.md) · [Evidence](../entries/Q04/EVIDENCE.md)

## CRY-01-Q05 · Limiting values in general dimension and finite priors

Our certificate places the limit of the nonincreasing uniform values in $`[17/32,0.543857349]`$. Botteron gives the stronger strict upper bound $`0.5437938734`$ on the limit. The same limit holds along every sequence of priors with largest atom tending to zero. A different estimate for arbitrary priors gives $`\omega(\pi)\le0.543858479`$ $`{}+1.96\max_i\pi_i`$.

The limit is bounded, with no claim of attaining either upper estimate. The nonuniform statement alone gives the weaker limiting constant for diffuse priors. The transfer script and the originating dual are separate from the physical construction. The classical-flag extension requires conditional fairness and the original ciphertext at each supported key, sign and flag.

[Entry](../entries/Q05/README.md) · [Technical papers from page 3](../entries/Q05/Q05.pdf#page=3) · [Review](../entries/Q05/REVIEW.md) · [Evidence](../entries/Q05/EVIDENCE.md)

## CRY-01-Q06 · Infinite-key limits of the second and third relaxations

Let the number of keys grow with the relaxation level fixed. The limiting value at level two lies in $`[0.579982990556,`$ $`0.579982991141]`$. At level three the enclosure is $`[0.555608130893996,`$ $`0.555608130894325]`$.

The enclosures concern the two relaxations. They are neither closed forms nor confidence intervals for a limiting physical score.

[Entry](../entries/Q06/README.md) · [Technical papers from page 2](../entries/Q06/Q06.pdf#page=2) · [Review](../entries/Q06/REVIEW.md) · [Evidence](../entries/Q06/EVIDENCE.md)

## CRY-01-Q07 · Exclusion and modification of a fixed resource at 179 keys

At $`K=179`$ the fixed-state fourth-moment polynomial on the two-scale box is bounded above by $`0.537312762906904<p_{179}`$. A different state and a cubic spectral-sign readout give a physical lower score of $`0.537376682259633>p_{179}`$.

The exclusion concerns the fixed resource, family and box. The new witness changes the state and measurement. Both computations were run from their own inputs. The floating-point cross-check is diagnostic.

[Entry](../entries/Q07/README.md) · [Technical papers from page 3](../entries/Q07/Q07.pdf#page=3) · [Review](../entries/Q07/REVIEW.md) · [Evidence](../entries/Q07/EVIDENCE.md)

## CRY-01-Q08 · Separating formal moments from physical values at 100 keys

At $`K=100`$ a distance-eight formal moment functional has score $`55414587/10^8`$. Every physical strategy has score below $`55414177593/10^{11}`$. The separation is strictly greater than $`409407/10^{11}`$.

This separates a formal feasible point from the physical supremum at the same key count. No physical strategy is obtained from that point. The independent fourth-level examples in the tail suite serve a different comparison. Only the empty tail stores both mixed signs. The extra block is equivalent to its neighbor. A formal positive point need not have a physical realization.

[Entry](../entries/Q08/README.md) · [Technical papers from page 3](../entries/Q08/Q08.pdf#page=3) · [Review](../entries/Q08/REVIEW.md) · [Evidence](../entries/Q08/EVIDENCE.md)

## CRY-01-Q09 · Arbitrary-rank Clifford directions on one side

If one receiver's measurements admit common blocks of Clifford directions and constant answers, the uniform optimum over this class equals $`p_K`$ for every $`K`$. The Clifford rank may grow with $`K`$.

The common decomposition is an assumption. General higher-dimensional reflections need not have that representation. Weighted variants require the additional hypotheses in the proof.

[Entry](../entries/Q09/README.md) · [Technical papers from page 2](../entries/Q09/Q09.pdf#page=2) · [Review](../entries/Q09/REVIEW.md) · [Evidence](../entries/Q09/EVIDENCE.md)

## CRY-01-Q10 · Asymptotically optimal bounds with a dimension constraint on one side

In the fair encryption game, let one receiver have total dimension at most $`b`$, including readable classical records, and leave the other unrestricted. If $`b\ge2`$ eventually and $`b^2\log b=o(\sqrt K)`$, the optimal uniform joint bias $`2\omega_K-1`$ is $`(1+o(1))/\sqrt K`$. At $`b=1`$ it is exactly zero for every $`K`$.

The upper bound also holds with a free referee state. In that model a top eigenstate and constant answers attain the benchmark even at dimension one. In encryption, any input-dependent classical flag contributes to the dimension. Dimension counts every readable flag. In the scalar fair-input case optimal bias vanishes even though deliberately opposite answers have negative bias.

[Entry](../entries/Q10/README.md) · [Technical papers from page 2](../entries/Q10/Q10.pdf#page=2) · [Review](../entries/Q10/REVIEW.md) · [Evidence](../entries/Q10/EVIDENCE.md)

## CRY-01-Q11 · Schmidt number, fixed local dimensions and a three-dimensional receiver

For uniform keys, joint success cannot exceed $`p_K`$ if the Schmidt number $`s`$ across the referee versus both receivers is at most $`1+\sqrt K`$. For arbitrary priors $`s\le3`$ suffices for the corresponding prior-dependent bound. When both local dimensions are at most three, the uniform optimum is $`p_K`$.

Mixed-state Schmidt number is a minimax over decompositions. It is neither the rank of a mixed marginal nor the pure-state rank between the two receivers. The program checks finite instances.

[Entry](../entries/Q11/README.md) · [Technical papers from page 3](../entries/Q11/Q11.pdf#page=3) · [Review](../entries/Q11/REVIEW.md) · [Evidence](../entries/Q11/EVIDENCE.md)

## CRY-01-Q12 · Finite optimization for arbitrary sign graphs on one side

When one side's reflection pairs have specified commuting or anticommuting signs, arbitrary-prior optimization reduces to a finite semidefinite program. Complete multipartite graphs with uniform probabilities within each part admit a second-order cone reduction.

The graph signs are part of the input to this reduction. The special multipartite formula uses uniformity inside parts. This supplies no finite-dimensional algorithm for unrestricted pairs of menus.

[Entry](../entries/Q12/README.md) · [Technical papers from page 3](../entries/Q12/Q12.pdf#page=3) · [Review](../entries/Q12/REVIEW.md) · [Evidence](../entries/Q12/EVIDENCE.md)

## CRY-01-Q13 · Local bipartite graphs, grouping and tree constructions

One sufficient uniform-key condition at one receiver is a pairwise commuting or anticommuting reflection menu whose anticommutation graph induces a bipartite graph on each open neighborhood. The class optimum is $`p_K`$.

The hypothesis concerns the open neighborhoods of the anticommutation graph of one menu. A fixed menu can have a smaller value than the optimum over the entire class.

[Entry](../entries/Q13/README.md) · [Technical papers from page 2](../entries/Q13/Q13.pdf#page=2) · [Review](../entries/Q13/REVIEW.md) · [Evidence](../entries/Q13/EVIDENCE.md)

## CRY-01-Q14 · Nonuniform keys and collision parameters

For a known prior $`\pi`$, set $`r=\|\pi\|_2`$. The first real Gram relaxation has value $`(1+r)/2`$ exactly when $`\sum_{i:\pi_i>0}\pi_i/(r+\pi_i)\le2`$. This criterion suffices for physical equality. Fixing $`r`$ alone need not specify the prior.

A shared collision probability does not give a classification of all physical values. Pairwise restrictions on the receiver measurements give a separate optimization. A moment upper bound requires an attaining strategy for equality. Failure of the criterion establishes a gap only in the relaxation. The classical-flag extension requires conditional fairness and the original ciphertext at each supported key, sign and flag.

[Entry](../entries/Q14/README.md) · [Technical papers from page 3](../entries/Q14/Q14.pdf#page=3) · [Review](../entries/Q14/REVIEW.md) · [Evidence](../entries/Q14/EVIDENCE.md)

## CRY-01-Q15 · Signed prediction regions for a single receiver

For one receiver and referee-receiver Schmidt number at most two, the attainable signed biases are exactly $`\{c\in[-1,1]^K:\sum_i c_i^2\le3\}`$. Measurements may be Hermitian contractions. One qubit suffices with a free referee. With a maximally mixed referee we allow a classical record in addition to the qubit.

The dimension of the full output and the Schmidt number impose different constraints. To preserve the maximally mixed marginal, mix the orthogonal Pauli planes with their dimension weights and send the plane index. The bias region is marginal and gives no product formula for joint success.

[Entry](../entries/Q15/README.md) · [Technical papers from page 2](../entries/Q15/Q15.pdf#page=2) · [Review](../entries/Q15/REVIEW.md) · [Evidence](../entries/Q15/EVIDENCE.md)

## CRY-01-Q16 · Bessel inequalities and graph relaxations for two qubits

For two qubit receivers the maximum physical Bessel sum is three. The graph optimum $`18/5`$ and the reduced graph upper certificate $`81/25`$ both exceed this physical value. The uniform game in the two-qubit class attains $`p_K`$.

A counterexample using dimension three on one side cannot contradict a two-qubit result. Bounds for the graph relaxation, physical Bessel sum and density overlap concern three different optimizations.

[Entry](../entries/Q16/README.md) · [Technical papers from page 3](../entries/Q16/Q16.pdf#page=3) · [Review](../entries/Q16/REVIEW.md) · [Evidence](../entries/Q16/EVIDENCE.md)

## CRY-01-Q17 · Partial transpose and entanglement needed for violations

If either specified referee-receiver marginal has positive partial transpose, the weighted joint score cannot exceed $`(1+\|\pi\|_2)/2`$. A violation therefore needs negative partial transpose across both such cuts.

The converse implication from two negative partial transposes to a winning strategy is unavailable. Entanglement of formation, relative entropy and regularized Rains quantities are separate measures with separate hypotheses. The fourth-power inequality holds without a prior. Uniformity enters when deducing a bound in terms of the uniform joint score. No corresponding fourth-power bound for the regularized Rains quantity is asserted.

[Entry](../entries/Q17/README.md) · [Technical papers from page 3](../entries/Q17/Q17.pdf#page=3) · [Review](../entries/Q17/REVIEW.md) · [Evidence](../entries/Q17/EVIDENCE.md)

## CRY-01-Q18 · Exact scope of the quadratic comparison

A proposed quadratic comparison for the anticommuting game fails on physical reflection families. Its valid-prior restrictions and the conjugate Clifford spectrum describe the reach of this proof method.

Invalidating this intermediate comparison alone does not disprove the original monogamy inequality. A physical counterexample to the game must compare its actual joint winning probability with the benchmark.

[Entry](../entries/Q18/README.md) · [Technical papers from page 2](../entries/Q18/Q18.pdf#page=2) · [Review](../entries/Q18/REVIEW.md) · [Evidence](../entries/Q18/EVIDENCE.md)

## CRY-01-Q19 · Several receivers and the nonsignalling relaxation

For $`R\ge2`$ receivers and $`K\ge2`$ keys, the nonsignalling assemblage value is $`(1+\max_x\sum_i\pi_i x_i)/2`$, where the squares of the largest $`\min(R,K)`$ absolute coordinates of $`x`$ sum to at most one. Uniform keys give $`(1+1/\sqrt{\min(R,K)})/2`$.

The construction specifies an assemblage on every question tuple. It need not arise from local quantum measurements. Additional extendibility or pair-sampling requirements change the comparison.

[Entry](../entries/Q19/README.md) · [Technical papers from page 2](../entries/Q19/Q19.pdf#page=2) · [Review](../entries/Q19/REVIEW.md) · [Evidence](../entries/Q19/EVIDENCE.md)

## CRY-01-Q20 · Finite groups, alternating groups and matrix cubes

The operator supremum has equivalent formulations through finite groups of arbitrarily large girth, a second exterior power of the standard alternating-group representation and an operator-valued cube.

The optimization remains a supremum over growing representations. No uniform finite dimension, convergence rate for all strategies or finite stopping algorithm is inferred. The bits range over the full cube and are independent under uniform counting. Optimized vertex weights can correlate them. For odd $`K`$ the induced signs have product one at every vertex. The exterior-square map intertwines the winning operator.

[Entry](../entries/Q20/README.md) · [Technical papers from page 2](../entries/Q20/Q20.pdf#page=2) · [Review](../entries/Q20/REVIEW.md) · [Evidence](../entries/Q20/EVIDENCE.md)

## CRY-01-Q21 · Odd-polynomial duality with one receiver fixed

Fix the referee observables and Bob's reflections in a monogamy-of-entanglement game. With no prescribed referee marginal, the odd-polynomial dual equals twice the optimal joint success probability over shared states and Charlie's finite-dimensional binary measurements. Compressing each generator before forming products can change the optimum.

The order of fixing, optimizing and compressing is part of the statement. The recovery on a nondegenerate locus does not imply continuity at every degenerate representation.

[Entry](../entries/Q21/README.md) · [Technical papers from page 2](../entries/Q21/Q21.pdf#page=2) · [Review](../entries/Q21/REVIEW.md) · [Evidence](../entries/Q21/EVIDENCE.md)

## CRY-01-Q22 · Commuting limits, tail algebras and degree-six constraints

Exchangeable limits impose central spectral and degree-six restrictions in addition to positivity of low moments. For $`K\ge523`$ the specified four moments of a single-label model cannot all be matched within $`1/300`$.

A degree-six inequality excludes four projected moments from 523 keys onward. A distinct coherent vector supplies the formal score, which cannot be recovered from those four moments. For the uniform physical game the independent transfer bound in CRY-01-Q23 excludes the coherent score throughout the stated range. At 523 keys the four-error test is strict. Conditional fairness alone is insufficient for the posterior estimate, as the readable-register example shows.

[Entry](../entries/Q22/README.md) · [Technical papers from page 3](../entries/Q22/Q22.pdf#page=3) · [Review](../entries/Q22/REVIEW.md) · [Evidence](../entries/Q22/EVIDENCE.md)

## CRY-01-Q23 · Local changes, transfer between subgames and disagreement bounds

The collection of local tests gives restrictions from subgames, single-key readout changes, simultaneous changes and receiver disagreement. A separate odd-copy parity representation preserves the score when the copies share a key and the sign string is uniform conditional on its product.

These necessary conditions do not characterize global optimality. The parity sign is positive at even length. Numerical failure to improve a local strategy supplies no proof. Independent keys or a nonuniform law within a parity class require a separate argument.

[Entry](../entries/Q23/README.md) · [Technical papers from page 3](../entries/Q23/Q23.pdf#page=3) · [Review](../entries/Q23/REVIEW.md) · [Evidence](../entries/Q23/EVIDENCE.md)

## CRY-01-Q24 · Minimum operator Schmidt rank for Bell-sign guessing with independent sources

In independent-source Bell-sign guessing a strict advantage over one half requires operator Schmidt rank at least four for each full reflection, allowing complex entries. Rank four on both sides is attainable with real entries. For coherent unitary flip blocks, exact ranks $`(r,s)`$ admit a strict advantage precisely when $`\min(r,s)\ge3`$ and $`\max(r,s)\ge4`$. Thus the two minimal ordered pairs are $`(3,4)`$ and $`(4,3)`$.

The result determines the onset of strict advantage in the two specified models. It leaves the unrestricted optimum above those thresholds open.

[Entry](../entries/Q24/README.md) · [Technical papers from page 2](../entries/Q24/Q24.pdf#page=2) · [Review](../entries/Q24/REVIEW.md) · [Evidence](../entries/Q24/EVIDENCE.md)

## CRY-01-Q25 · A partial-transpose criterion for assisted Bell guessing

Let the source be separable across $`RA:FB`$, where the $`d`$-dimensional systems $`R,F`$ are measured in a maximally entangled basis. For every helper outcome $`g`$ assume that the partial transpose of the joint effect $`E_g`$ on $`AB`$ with respect to $`A`$ is nonnegative on all vectors of Schmidt rank at most two. The average guessing probability is then at most $`1/d`$.

The score $`10/19`$ in the postselected example is conditional. The herald probability and a rule on failure would be needed for an unconditional comparison.

[Entry](../entries/Q25/README.md) · [Technical papers from page 2](../entries/Q25/Q25.pdf#page=2) · [Review](../entries/Q25/REVIEW.md) · [Evidence](../entries/Q25/EVIDENCE.md)

## CRY-01-Q26 · Finite classical memory for Haar-distributed keys

For a Haar-random conjugate of a balanced traceless reflection $`D`$ in even dimension $`d`$, suppose one complete receiver marginal is measure-and-prepare with at most $`L`$ outcomes, where $`L\ge1`$ is an integer. The optimal joint bias is $`\max_{r_1+\cdots+r_L=d}\sum_j A_{r_j}/d`$ over nonnegative integer ranks, with $`A_r=\mathbb E_U|\operatorname{Tr}(P_r UDU^\dagger)|`$ for any rank-$`r`$ orthogonal projection $`P_r`$.

The restriction is classical outcome count, not preserved quantum memory. A discrete subgroup comparison at the second moment need not persist at higher moments. Zeros pad shorter rank lists. For $`d=2`$ and $`L=1`$ the only rank is two, with bias zero by tracelessness.

[Entry](../entries/Q26/README.md) · [Technical papers from page 2](../entries/Q26/Q26.pdf#page=2) · [Review](../entries/Q26/REVIEW.md) · [Evidence](../entries/Q26/EVIDENCE.md)

## CRY-01-Q27 · Design measurements and balanced bits

Given a fair sign conditional on each key, suppose both receivers obtain only the classical outcome of a weighted rank-one projective two-design measured before disclosure. Then the joint guessing value for balanced reflection bits is at most $`1/2+1/(2\sqrt{d+1})`$. For one balanced bit a finite weighted measurement attains equality in every even dimension.

This is a finite weighted construction for a single prescribed bit. It does not establish existence of symmetric informationally complete measurements in general dimensions.

[Entry](../entries/Q27/README.md) · [Technical papers from page 2](../entries/Q27/Q27.pdf#page=2) · [Review](../entries/Q27/REVIEW.md) · [Evidence](../entries/Q27/EVIDENCE.md)

## CRY-01-Q28 · Optimality of 17/32 for a fixed pair of complementary sources

Fix the two complementary helper sources of the construction. Even with arbitrary additional input-independent shared entanglement, the optimum joint success for this fixed problem is $`17/32`$.

The helper sources are fixed. Modifying their state or allowing a different cross-register construction changes the feasible set. This value is not an unrestricted upper bound on the original encryption game.

[Entry](../entries/Q28/README.md) · [Technical papers from page 3](../entries/Q28/Q28.pdf#page=3) · [Review](../entries/Q28/REVIEW.md) · [Evidence](../entries/Q28/EVIDENCE.md)

## CRY-01-Q29 · Two parity representations and bounded-degree Majorana products

A family of reflections with pairwise commuting or anticommuting signs admits a two-way isometric parity representation. For encryption assume tracelessness for each key. A uniformly bounded product length on keys of fixed positive total prior mass suffices for a constant advantage in the construction. The constructions preserve scores in both directions without requiring mutually inverse unitaries.

Algebraic representation does not alone control the row weights. The advantage claim requires that additional bound and does not classify every Pauli ensemble.

[Entry](../entries/Q29/README.md) · [Technical papers from page 3](../entries/Q29/Q29.pdf#page=3) · [Review](../entries/Q29/REVIEW.md) · [Evidence](../entries/Q29/EVIDENCE.md)

## CRY-01-Q30 · Error tolerance for repeated anticommuting measurements

We derive a corollary of the monogamy and concentration bounds. Let $`N`$ count positions where two receivers both guess correctly for independent uniform keys on $`n`$ referee registers. For $`v=1/K+(1-1/K)/\sqrt2`$ and $`v<q\le1`$, $`\small \Pr(N\ge nq)\le\exp[-nD(q\Vert v)]`$.

This corollary allows errors in the answers. The referee uses ideal projective measurements, with independent uniform questions independent of the initial state. Receivers may make joint measurements over the entire question string and the initial state may correlate registers. The tail parameter is not a claimed exact one-shot value.

[Entry](../entries/Q30/README.md) · [Technical papers from page 3](../entries/Q30/Q30.pdf#page=3) · [Review](../entries/Q30/REVIEW.md) · [Evidence](../entries/Q30/EVIDENCE.md)

## CRY-01-Q31 · Sparse matrices between Boolean layers and Johnson graphs

Consider two Boolean layers with source density tending to $`\tau`$ and base-two log size budgets per coordinate tending to $`r,u`$. Delete $`a`$ elements and insert $`b`$ elements, for fixed nonnegative integers $`a,b`$ with $`a+b>0`$. The maximum incidence norm divided by $`n^{a+b}`$ tends to $`[x(1-x)]^{(a+b)/2}/(a!b!)`$, where $`0\le x\le1/2`$ and $`H_2(x)=\min(r,u,H_2(\tau))`$.

Whole-cube spectral estimates are prior inputs. If either entropy rate is zero, only the normalized leading term vanishes. The argument does not address growing distances or lower-order terms. On the lower branch the inverse binary entropy is convex. The spectral composite is concave. The distance is fixed in the limit.

[Entry](../entries/Q31/README.md) · [Technical papers from page 2](../entries/Q31/Q31.pdf#page=2) · [Review](../entries/Q31/REVIEW.md) · [Evidence](../entries/Q31/EVIDENCE.md)

## CRY-01-Q32 · Direct Clifford encoding and storage for coherent branches

In the designated coherent-branch encoding a separate shift register is unnecessary. Write $`b\ge1,c\ge1/2`$ for base-two log support-dimension budgets per key. Take the largest $`x\in[0,1/2]`$ satisfying $`1+H_2(x)\le b`$ and $`1/2+x+H_2(x)\le c`$. For these budgets the optimal limiting score in this encoding is $`\tfrac{31+\sqrt{1+32x(1-x)}}{64}`$.

At $`x=1/2`$ the limiting expression is exactly $`17/32`$. The finite-key strict gain may tend to zero. This is a storage curve for the fixed representation and decoder, counted on full-rank spin input.

[Entry](../entries/Q32/README.md) · [Technical papers from page 3](../entries/Q32/Q32.pdf#page=3) · [Review](../entries/Q32/REVIEW.md) · [Evidence](../entries/Q32/EVIDENCE.md)

## CRY-01-Q33 · Rational reflections on the original ciphertext

An isometric distribution channel uses the original ciphertext and one parity phase. Two rational reflection blocks of order 48 attain $`17/32`$ for every key and bit. For $`K\ge218`$ a four-moment refinement gives at least $`17/32+4/(7K)`$.

This is a shorter realization of the same candidate counterexample family. The block order 48 excludes the ciphertext and other registers. The refined inequality here does not account for the distinct 179-key witness.

[Entry](../entries/Q33/README.md) · [Technical papers from page 2](../entries/Q33/Q33.pdf#page=2) · [Review](../entries/Q33/REVIEW.md) · [Evidence](../entries/Q33/EVIDENCE.md)
