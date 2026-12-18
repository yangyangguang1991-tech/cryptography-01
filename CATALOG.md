# Cryptography, Volume I · Catalog

Information and Computation: Classical and Quantum · **CRY-01** · First edition v1.0.0

[Entry index](README.md) · [Offline search](index.html) · [PDF guide](Guide.pdf) · [Checks](CHECKS.md)

## [Quantum guessing, encryption and moment bounds](guide/Q.md)

### [CRY-01-Q01 · A physical counterexample to the universal anticommuting encryption bound](entries/Q01/README.md)

For each finite anticommuting family with $`K\ge2`$, a physical distribution channel followed by two separated measurements attains $`17/32`$ on each key and bit. The combined constructions give a candidate counterexample to the uniform bound of Botteron et al., Conjecture 1, for every $`K\ge179`$.

**Scope**  
The smallest violating key count lies between 77 and 179 inclusive. Its exact location and the exact limiting score remain open. The claim concerns one candidate for unclonable encryption.

[Reading copy](entries/Q01/Q01.pdf) · [Page map](entries/Q01/EVIDENCE.md) · [Review](entries/Q01/REVIEW.md) · [Reproduction](entries/Q01/REPRODUCE.md)

### [CRY-01-Q02 · Unrestricted physical success probabilities for finitely many keys](entries/Q02/README.md)

For a uniformly chosen key, the optimal physical probability of joint success is $`p_K=(1+1/\sqrt K)/2`$ for $`1\le K\le70`$. We give an attaining strategy and verify matching upper bounds by finite moment certificates.

**Scope**  
The fourth-level gap at 71 marks the end of this proof of physical equality. It supplies no physical violation at 71. At degree five Botteron proves equality through 76. The comparison leaves 77 through 178 unsettled. The trivial one-key case is treated separately.

[Reading copy](entries/Q02/Q02.pdf) · [Page map](entries/Q02/EVIDENCE.md) · [Review](entries/Q02/REVIEW.md) · [Reproduction](entries/Q02/REPRODUCE.md)

### [CRY-01-Q03 · Exact thresholds for moment relaxations at levels two through four](entries/Q03/README.md)

In the signed moment hierarchy the second, third and fourth relaxations coincide with $`p_K`$ precisely through $`K=16,40,70`$ respectively. The least successful levels on 2 through 7, 8 through 16, 17 through 40 and 41 through 70 are respectively 1, 2, 3 and 4.

**Scope**  
Feasible truncated moments need not have a quantum realization. The first relaxation gap cannot identify the first physical counterexample. The bounds quoted here refer to the particular normalization in the papers.

[Reading copy](entries/Q03/Q03.pdf) · [Page map](entries/Q03/EVIDENCE.md) · [Review](entries/Q03/REVIEW.md) · [Reproduction](entries/Q03/REPRODUCE.md)

### [CRY-01-Q04 · Structure of optimal strategies and robust recovery](entries/Q04/README.md)

For each $`2\le K\le70`$ at equality in the uniform game, both local sign registers can be recovered up to local isometries. For fixed $`K`$ the trace-distance exponents in the score deficit are $`1/2`$ for general-channel Choi states and $`1/4`$ for the isometric realization analyzed here.

**Scope**  
Constants can depend on $`K`$. These are Choi-state comparisons in the stated models. The finite reserve check alone gives neither optimality of the exponents nor a worst-input channel norm bound. Sharpness requires the reverse examples.

[Reading copy](entries/Q04/Q04.pdf) · [Page map](entries/Q04/EVIDENCE.md) · [Review](entries/Q04/REVIEW.md) · [Reproduction](entries/Q04/REPRODUCE.md)

### [CRY-01-Q05 · Limiting values in general dimension and finite priors](entries/Q05/README.md)

Our certificate places the limit of the nonincreasing uniform values in $`[17/32,0.543857349]`$. Botteron gives the stronger strict upper bound $`0.5437938734`$ on the limit. The same limit holds along every sequence of priors with largest atom tending to zero. A different estimate for arbitrary priors gives $`\omega(\pi)\le0.543858479`$ $`{}+1.96\max_i\pi_i`$.

**Scope**  
The limit is bounded, with no claim of attaining either upper estimate. The nonuniform statement alone gives the weaker limiting constant for diffuse priors. The transfer script and the originating dual are separate from the physical construction. The classical-flag extension requires conditional fairness and the original ciphertext at each supported key, sign and flag.

[Reading copy](entries/Q05/Q05.pdf) · [Page map](entries/Q05/EVIDENCE.md) · [Review](entries/Q05/REVIEW.md) · [Reproduction](entries/Q05/REPRODUCE.md)

### [CRY-01-Q06 · Infinite-key limits of the second and third relaxations](entries/Q06/README.md)

Let the number of keys grow with the relaxation level fixed. The limiting value at level two lies in $`[0.579982990556,`$ $`0.579982991141]`$. At level three the enclosure is $`[0.555608130893996,`$ $`0.555608130894325]`$.

**Scope**  
The enclosures concern the two relaxations. They are neither closed forms nor confidence intervals for a limiting physical score.

[Reading copy](entries/Q06/Q06.pdf) · [Page map](entries/Q06/EVIDENCE.md) · [Review](entries/Q06/REVIEW.md) · [Reproduction](entries/Q06/REPRODUCE.md)

### [CRY-01-Q07 · Exclusion and modification of a fixed resource at 179 keys](entries/Q07/README.md)

At $`K=179`$ the fixed-state fourth-moment polynomial on the two-scale box is bounded above by $`0.537312762906904<p_{179}`$. A different state and a cubic spectral-sign readout give a physical lower score of $`0.537376682259633>p_{179}`$.

**Scope**  
The exclusion concerns the fixed resource, family and box. The new witness changes the state and measurement. Both computations were run from their own inputs. The floating-point cross-check is diagnostic.

[Reading copy](entries/Q07/Q07.pdf) · [Page map](entries/Q07/EVIDENCE.md) · [Review](entries/Q07/REVIEW.md) · [Reproduction](entries/Q07/REPRODUCE.md)

### [CRY-01-Q08 · Separating formal moments from physical values at 100 keys](entries/Q08/README.md)

At $`K=100`$ a distance-eight formal moment functional has score $`55414587/10^8`$. Every physical strategy has score below $`55414177593/10^{11}`$. The separation is strictly greater than $`409407/10^{11}`$.

**Scope**  
This separates a formal feasible point from the physical supremum at the same key count. No physical strategy is obtained from that point. The independent fourth-level examples in the tail suite serve a different comparison. Only the empty tail stores both mixed signs. The extra block is equivalent to its neighbor. A formal positive point need not have a physical realization.

[Reading copy](entries/Q08/Q08.pdf) · [Page map](entries/Q08/EVIDENCE.md) · [Review](entries/Q08/REVIEW.md) · [Reproduction](entries/Q08/REPRODUCE.md)

### [CRY-01-Q09 · Arbitrary-rank Clifford directions on one side](entries/Q09/README.md)

If one receiver's measurements admit common blocks of Clifford directions and constant answers, the uniform optimum over this class equals $`p_K`$ for every $`K`$. The Clifford rank may grow with $`K`$.

**Scope**  
The common decomposition is an assumption. General higher-dimensional reflections need not have that representation. Weighted variants require the additional hypotheses in the proof.

[Reading copy](entries/Q09/Q09.pdf) · [Page map](entries/Q09/EVIDENCE.md) · [Review](entries/Q09/REVIEW.md) · [Reproduction](entries/Q09/REPRODUCE.md)

### [CRY-01-Q10 · Asymptotically optimal bounds with a dimension constraint on one side](entries/Q10/README.md)

In the fair encryption game, let one receiver have total dimension at most $`b`$, including readable classical records, and leave the other unrestricted. If $`b\ge2`$ eventually and $`b^2\log b=o(\sqrt K)`$, the optimal uniform joint bias $`2\omega_K-1`$ is $`(1+o(1))/\sqrt K`$. At $`b=1`$ it is exactly zero for every $`K`$.

**Scope**  
The upper bound also holds with a free referee state. In that model a top eigenstate and constant answers attain the benchmark even at dimension one. In encryption, any input-dependent classical flag contributes to the dimension. Dimension counts every readable flag. In the scalar fair-input case optimal bias vanishes even though deliberately opposite answers have negative bias.

[Reading copy](entries/Q10/Q10.pdf) · [Page map](entries/Q10/EVIDENCE.md) · [Review](entries/Q10/REVIEW.md) · [Reproduction](entries/Q10/REPRODUCE.md)

### [CRY-01-Q11 · Schmidt number, fixed local dimensions and a three-dimensional receiver](entries/Q11/README.md)

For uniform keys, joint success cannot exceed $`p_K`$ if the Schmidt number $`s`$ across the referee versus both receivers is at most $`1+\sqrt K`$. For arbitrary priors $`s\le3`$ suffices for the corresponding prior-dependent bound. When both local dimensions are at most three, the uniform optimum is $`p_K`$.

**Scope**  
Mixed-state Schmidt number is a minimax over decompositions. It is neither the rank of a mixed marginal nor the pure-state rank between the two receivers. The program checks finite instances.

[Reading copy](entries/Q11/Q11.pdf) · [Page map](entries/Q11/EVIDENCE.md) · [Review](entries/Q11/REVIEW.md) · [Reproduction](entries/Q11/REPRODUCE.md)

### [CRY-01-Q12 · Finite optimization for arbitrary sign graphs on one side](entries/Q12/README.md)

When one side's reflection pairs have specified commuting or anticommuting signs, arbitrary-prior optimization reduces to a finite semidefinite program. Complete multipartite graphs with uniform probabilities within each part admit a second-order cone reduction.

**Scope**  
The graph signs are part of the input to this reduction. The special multipartite formula uses uniformity inside parts. This supplies no finite-dimensional algorithm for unrestricted pairs of menus.

[Reading copy](entries/Q12/Q12.pdf) · [Page map](entries/Q12/EVIDENCE.md) · [Review](entries/Q12/REVIEW.md) · [Reproduction](entries/Q12/REPRODUCE.md)

### [CRY-01-Q13 · Local bipartite graphs, grouping and tree constructions](entries/Q13/README.md)

One sufficient uniform-key condition at one receiver is a pairwise commuting or anticommuting reflection menu whose anticommutation graph induces a bipartite graph on each open neighborhood. The class optimum is $`p_K`$.

**Scope**  
The hypothesis concerns the open neighborhoods of the anticommutation graph of one menu. A fixed menu can have a smaller value than the optimum over the entire class.

[Reading copy](entries/Q13/Q13.pdf) · [Page map](entries/Q13/EVIDENCE.md) · [Review](entries/Q13/REVIEW.md) · [Reproduction](entries/Q13/REPRODUCE.md)

### [CRY-01-Q14 · Nonuniform keys and collision parameters](entries/Q14/README.md)

For a known prior $`\pi`$, set $`r=\|\pi\|_2`$. The first real Gram relaxation has value $`(1+r)/2`$ exactly when $`\sum_{i:\pi_i>0}\pi_i/(r+\pi_i)\le2`$. This criterion suffices for physical equality. Fixing $`r`$ alone need not specify the prior.

**Scope**  
A shared collision probability does not give a classification of all physical values. Pairwise restrictions on the receiver measurements give a separate optimization. A moment upper bound requires an attaining strategy for equality. Failure of the criterion establishes a gap only in the relaxation. The classical-flag extension requires conditional fairness and the original ciphertext at each supported key, sign and flag.

[Reading copy](entries/Q14/Q14.pdf) · [Page map](entries/Q14/EVIDENCE.md) · [Review](entries/Q14/REVIEW.md) · [Reproduction](entries/Q14/REPRODUCE.md)

### [CRY-01-Q15 · Signed prediction regions for a single receiver](entries/Q15/README.md)

For one receiver and referee-receiver Schmidt number at most two, the attainable signed biases are exactly $`\{c\in[-1,1]^K:\sum_i c_i^2\le3\}`$. Measurements may be Hermitian contractions. One qubit suffices with a free referee. With a maximally mixed referee we allow a classical record in addition to the qubit.

**Scope**  
The dimension of the full output and the Schmidt number impose different constraints. To preserve the maximally mixed marginal, mix the orthogonal Pauli planes with their dimension weights and send the plane index. The bias region is marginal and gives no product formula for joint success.

[Reading copy](entries/Q15/Q15.pdf) · [Page map](entries/Q15/EVIDENCE.md) · [Review](entries/Q15/REVIEW.md) · [Reproduction](entries/Q15/REPRODUCE.md)

### [CRY-01-Q16 · Bessel inequalities and graph relaxations for two qubits](entries/Q16/README.md)

For two qubit receivers the maximum physical Bessel sum is three. The graph optimum $`18/5`$ and the reduced graph upper certificate $`81/25`$ both exceed this physical value. The uniform game in the two-qubit class attains $`p_K`$.

**Scope**  
A counterexample using dimension three on one side cannot contradict a two-qubit result. Bounds for the graph relaxation, physical Bessel sum and density overlap concern three different optimizations.

[Reading copy](entries/Q16/Q16.pdf) · [Page map](entries/Q16/EVIDENCE.md) · [Review](entries/Q16/REVIEW.md) · [Reproduction](entries/Q16/REPRODUCE.md)

### [CRY-01-Q17 · Partial transpose and entanglement needed for violations](entries/Q17/README.md)

If either specified referee-receiver marginal has positive partial transpose, the weighted joint score cannot exceed $`(1+\|\pi\|_2)/2`$. A violation therefore needs negative partial transpose across both such cuts.

**Scope**  
The converse implication from two negative partial transposes to a winning strategy is unavailable. Entanglement of formation, relative entropy and regularized Rains quantities are separate measures with separate hypotheses. The fourth-power inequality holds without a prior. Uniformity enters when deducing a bound in terms of the uniform joint score. No corresponding fourth-power bound for the regularized Rains quantity is asserted.

[Reading copy](entries/Q17/Q17.pdf) · [Page map](entries/Q17/EVIDENCE.md) · [Review](entries/Q17/REVIEW.md) · [Reproduction](entries/Q17/REPRODUCE.md)

### [CRY-01-Q18 · Exact scope of the quadratic comparison](entries/Q18/README.md)

A proposed quadratic comparison for the anticommuting game fails on physical reflection families. Its valid-prior restrictions and the conjugate Clifford spectrum describe the reach of this proof method.

**Scope**  
Invalidating this intermediate comparison alone does not disprove the original monogamy inequality. A physical counterexample to the game must compare its actual joint winning probability with the benchmark.

[Reading copy](entries/Q18/Q18.pdf) · [Page map](entries/Q18/EVIDENCE.md) · [Review](entries/Q18/REVIEW.md) · [Reproduction](entries/Q18/REPRODUCE.md)

### [CRY-01-Q19 · Several receivers and the nonsignalling relaxation](entries/Q19/README.md)

For $`R\ge2`$ receivers and $`K\ge2`$ keys, the nonsignalling assemblage value is $`(1+\max_x\sum_i\pi_i x_i)/2`$, where the squares of the largest $`\min(R,K)`$ absolute coordinates of $`x`$ sum to at most one. Uniform keys give $`(1+1/\sqrt{\min(R,K)})/2`$.

**Scope**  
The construction specifies an assemblage on every question tuple. It need not arise from local quantum measurements. Additional extendibility or pair-sampling requirements change the comparison.

[Reading copy](entries/Q19/Q19.pdf) · [Page map](entries/Q19/EVIDENCE.md) · [Review](entries/Q19/REVIEW.md) · [Reproduction](entries/Q19/REPRODUCE.md)

### [CRY-01-Q20 · Finite groups, alternating groups and matrix cubes](entries/Q20/README.md)

The operator supremum has equivalent formulations through finite groups of arbitrarily large girth, a second exterior power of the standard alternating-group representation and an operator-valued cube.

**Scope**  
The optimization remains a supremum over growing representations. No uniform finite dimension, convergence rate for all strategies or finite stopping algorithm is inferred. The bits range over the full cube and are independent under uniform counting. Optimized vertex weights can correlate them. For odd $`K`$ the induced signs have product one at every vertex. The exterior-square map intertwines the winning operator.

[Reading copy](entries/Q20/Q20.pdf) · [Page map](entries/Q20/EVIDENCE.md) · [Review](entries/Q20/REVIEW.md) · [Reproduction](entries/Q20/REPRODUCE.md)

### [CRY-01-Q21 · Odd-polynomial duality with one receiver fixed](entries/Q21/README.md)

Fix the referee observables and Bob's reflections in a monogamy-of-entanglement game. With no prescribed referee marginal, the odd-polynomial dual equals twice the optimal joint success probability over shared states and Charlie's finite-dimensional binary measurements. Compressing each generator before forming products can change the optimum.

**Scope**  
The order of fixing, optimizing and compressing is part of the statement. The recovery on a nondegenerate locus does not imply continuity at every degenerate representation.

[Reading copy](entries/Q21/Q21.pdf) · [Page map](entries/Q21/EVIDENCE.md) · [Review](entries/Q21/REVIEW.md) · [Reproduction](entries/Q21/REPRODUCE.md)

### [CRY-01-Q22 · Commuting limits, tail algebras and degree-six constraints](entries/Q22/README.md)

Exchangeable limits impose central spectral and degree-six restrictions in addition to positivity of low moments. For $`K\ge523`$ the specified four moments of a single-label model cannot all be matched within $`1/300`$.

**Scope**  
A degree-six inequality excludes four projected moments from 523 keys onward. A distinct coherent vector supplies the formal score, which cannot be recovered from those four moments. For the uniform physical game the independent transfer bound in CRY-01-Q23 excludes the coherent score throughout the stated range. At 523 keys the four-error test is strict. Conditional fairness alone is insufficient for the posterior estimate, as the readable-register example shows.

[Reading copy](entries/Q22/Q22.pdf) · [Page map](entries/Q22/EVIDENCE.md) · [Review](entries/Q22/REVIEW.md) · [Reproduction](entries/Q22/REPRODUCE.md)

### [CRY-01-Q23 · Local changes, transfer between subgames and disagreement bounds](entries/Q23/README.md)

The collection of local tests gives restrictions from subgames, single-key readout changes, simultaneous changes and receiver disagreement. A separate odd-copy parity representation preserves the score when the copies share a key and the sign string is uniform conditional on its product.

**Scope**  
These necessary conditions do not characterize global optimality. The parity sign is positive at even length. Numerical failure to improve a local strategy supplies no proof. Independent keys or a nonuniform law within a parity class require a separate argument.

[Reading copy](entries/Q23/Q23.pdf) · [Page map](entries/Q23/EVIDENCE.md) · [Review](entries/Q23/REVIEW.md) · [Reproduction](entries/Q23/REPRODUCE.md)

### [CRY-01-Q24 · Minimum operator Schmidt rank for Bell-sign guessing with independent sources](entries/Q24/README.md)

In independent-source Bell-sign guessing a strict advantage over one half requires operator Schmidt rank at least four for each full reflection, allowing complex entries. Rank four on both sides is attainable with real entries. For coherent unitary flip blocks, exact ranks $`(r,s)`$ admit a strict advantage precisely when $`\min(r,s)\ge3`$ and $`\max(r,s)\ge4`$. Thus the two minimal ordered pairs are $`(3,4)`$ and $`(4,3)`$.

**Scope**  
The result determines the onset of strict advantage in the two specified models. It leaves the unrestricted optimum above those thresholds open.

[Reading copy](entries/Q24/Q24.pdf) · [Page map](entries/Q24/EVIDENCE.md) · [Review](entries/Q24/REVIEW.md) · [Reproduction](entries/Q24/REPRODUCE.md)

### [CRY-01-Q25 · A partial-transpose criterion for assisted Bell guessing](entries/Q25/README.md)

Let the source be separable across $`RA:FB`$, where the $`d`$-dimensional systems $`R,F`$ are measured in a maximally entangled basis. For every helper outcome $`g`$ assume that the partial transpose of the joint effect $`E_g`$ on $`AB`$ with respect to $`A`$ is nonnegative on all vectors of Schmidt rank at most two. The average guessing probability is then at most $`1/d`$.

**Scope**  
The score $`10/19`$ in the postselected example is conditional. The herald probability and a rule on failure would be needed for an unconditional comparison.

[Reading copy](entries/Q25/Q25.pdf) · [Page map](entries/Q25/EVIDENCE.md) · [Review](entries/Q25/REVIEW.md) · [Reproduction](entries/Q25/REPRODUCE.md)

### [CRY-01-Q26 · Finite classical memory for Haar-distributed keys](entries/Q26/README.md)

For a Haar-random conjugate of a balanced traceless reflection $`D`$ in even dimension $`d`$, suppose one complete receiver marginal is measure-and-prepare with at most $`L`$ outcomes, where $`L\ge1`$ is an integer. The optimal joint bias is $`\max_{r_1+\cdots+r_L=d}\sum_j A_{r_j}/d`$ over nonnegative integer ranks, with $`A_r=\mathbb E_U|\operatorname{Tr}(P_r UDU^\dagger)|`$ for any rank-$`r`$ orthogonal projection $`P_r`$.

**Scope**  
The restriction is classical outcome count, not preserved quantum memory. A discrete subgroup comparison at the second moment need not persist at higher moments. Zeros pad shorter rank lists. For $`d=2`$ and $`L=1`$ the only rank is two, with bias zero by tracelessness.

[Reading copy](entries/Q26/Q26.pdf) · [Page map](entries/Q26/EVIDENCE.md) · [Review](entries/Q26/REVIEW.md) · [Reproduction](entries/Q26/REPRODUCE.md)

### [CRY-01-Q27 · Design measurements and balanced bits](entries/Q27/README.md)

Given a fair sign conditional on each key, suppose both receivers obtain only the classical outcome of a weighted rank-one projective two-design measured before disclosure. Then the joint guessing value for balanced reflection bits is at most $`1/2+1/(2\sqrt{d+1})`$. For one balanced bit a finite weighted measurement attains equality in every even dimension.

**Scope**  
This is a finite weighted construction for a single prescribed bit. It does not establish existence of symmetric informationally complete measurements in general dimensions.

[Reading copy](entries/Q27/Q27.pdf) · [Page map](entries/Q27/EVIDENCE.md) · [Review](entries/Q27/REVIEW.md) · [Reproduction](entries/Q27/REPRODUCE.md)

### [CRY-01-Q28 · Optimality of 17/32 for a fixed pair of complementary sources](entries/Q28/README.md)

Fix the two complementary helper sources of the construction. Even with arbitrary additional input-independent shared entanglement, the optimum joint success for this fixed problem is $`17/32`$.

**Scope**  
The helper sources are fixed. Modifying their state or allowing a different cross-register construction changes the feasible set. This value is not an unrestricted upper bound on the original encryption game.

[Reading copy](entries/Q28/Q28.pdf) · [Page map](entries/Q28/EVIDENCE.md) · [Review](entries/Q28/REVIEW.md) · [Reproduction](entries/Q28/REPRODUCE.md)

### [CRY-01-Q29 · Two parity representations and bounded-degree Majorana products](entries/Q29/README.md)

A family of reflections with pairwise commuting or anticommuting signs admits a two-way isometric parity representation. For encryption assume tracelessness for each key. A uniformly bounded product length on keys of fixed positive total prior mass suffices for a constant advantage in the construction. The constructions preserve scores in both directions without requiring mutually inverse unitaries.

**Scope**  
Algebraic representation does not alone control the row weights. The advantage claim requires that additional bound and does not classify every Pauli ensemble.

[Reading copy](entries/Q29/Q29.pdf) · [Page map](entries/Q29/EVIDENCE.md) · [Review](entries/Q29/REVIEW.md) · [Reproduction](entries/Q29/REPRODUCE.md)

### [CRY-01-Q30 · Error tolerance for repeated anticommuting measurements](entries/Q30/README.md)

We derive a corollary of the monogamy and concentration bounds. Let $`N`$ count positions where two receivers both guess correctly for independent uniform keys on $`n`$ referee registers. For $`v=1/K+(1-1/K)/\sqrt2`$ and $`v<q\le1`$, $`\small \Pr(N\ge nq)\le\exp[-nD(q\Vert v)]`$.

**Scope**  
This corollary allows errors in the answers. The referee uses ideal projective measurements, with independent uniform questions independent of the initial state. Receivers may make joint measurements over the entire question string and the initial state may correlate registers. The tail parameter is not a claimed exact one-shot value.

[Reading copy](entries/Q30/Q30.pdf) · [Page map](entries/Q30/EVIDENCE.md) · [Review](entries/Q30/REVIEW.md) · [Reproduction](entries/Q30/REPRODUCE.md)

### [CRY-01-Q31 · Sparse matrices between Boolean layers and Johnson graphs](entries/Q31/README.md)

Consider two Boolean layers with source density tending to $`\tau`$ and base-two log size budgets per coordinate tending to $`r,u`$. Delete $`a`$ elements and insert $`b`$ elements, for fixed nonnegative integers $`a,b`$ with $`a+b>0`$. The maximum incidence norm divided by $`n^{a+b}`$ tends to $`[x(1-x)]^{(a+b)/2}/(a!b!)`$, where $`0\le x\le1/2`$ and $`H_2(x)=\min(r,u,H_2(\tau))`$.

**Scope**  
Whole-cube spectral estimates are prior inputs. If either entropy rate is zero, only the normalized leading term vanishes. The argument does not address growing distances or lower-order terms. On the lower branch the inverse binary entropy is convex. The spectral composite is concave. The distance is fixed in the limit.

[Reading copy](entries/Q31/Q31.pdf) · [Page map](entries/Q31/EVIDENCE.md) · [Review](entries/Q31/REVIEW.md) · [Reproduction](entries/Q31/REPRODUCE.md)

### [CRY-01-Q32 · Direct Clifford encoding and storage for coherent branches](entries/Q32/README.md)

In the designated coherent-branch encoding a separate shift register is unnecessary. Write $`b\ge1,c\ge1/2`$ for base-two log support-dimension budgets per key. Take the largest $`x\in[0,1/2]`$ satisfying $`1+H_2(x)\le b`$ and $`1/2+x+H_2(x)\le c`$. For these budgets the optimal limiting score in this encoding is $`\tfrac{31+\sqrt{1+32x(1-x)}}{64}`$.

**Scope**  
At $`x=1/2`$ the limiting expression is exactly $`17/32`$. The finite-key strict gain may tend to zero. This is a storage curve for the fixed representation and decoder, counted on full-rank spin input.

[Reading copy](entries/Q32/Q32.pdf) · [Page map](entries/Q32/EVIDENCE.md) · [Review](entries/Q32/REVIEW.md) · [Reproduction](entries/Q32/REPRODUCE.md)

### [CRY-01-Q33 · Rational reflections on the original ciphertext](entries/Q33/README.md)

An isometric distribution channel uses the original ciphertext and one parity phase. Two rational reflection blocks of order 48 attain $`17/32`$ for every key and bit. For $`K\ge218`$ a four-moment refinement gives at least $`17/32+4/(7K)`$.

**Scope**  
This is a shorter realization of the same candidate counterexample family. The block order 48 excludes the ciphertext and other registers. The refined inequality here does not account for the distinct 179-key witness.

[Reading copy](entries/Q33/Q33.pdf) · [Page map](entries/Q33/EVIDENCE.md) · [Review](entries/Q33/REVIEW.md) · [Reproduction](entries/Q33/REPRODUCE.md)

## [Distribution testing, zero knowledge and communication](guide/F.md)

### [CRY-01-F01 · One-round statistical zero knowledge for farness of arbitrary distributions](entries/F01/README.md)

Two isolated provers know one distribution each on $`k`$ letters. For arbitrary fixed $`0\le a<e\le1`$ distinguish total variation at most $`a`$ from at least $`e`$. With fixed positive correctness and simulation errors, one simultaneous question and answer per prover suffice with $`O(1)`$ samples for each of verifier and simulator and $`O(\log k)`$ communication. The simulation is for the honest verifier. In the base protocol the perfect individual simulator is given the prover's role.

**Scope**  
Candidate answer to Open Problem 4 on page 22 of arXiv:2611.26951v1. The ECCC numbering differs. Honest-verifier simulation includes all coins and samples. Malicious deviations are a separate question, numbered 2 in that version. The constants need not be uniform as the thresholds approach each other.

[Reading copy](entries/F01/F01.pdf) · [Page map](entries/F01/EVIDENCE.md) · [Review](entries/F01/REVIEW.md) · [Reproduction](entries/F01/REPRODUCE.md)

### [CRY-01-F02 · Separate sample budgets for a malicious verifier and a simulator](entries/F02/README.md)

Use $`M`$ for the sample cap on honest and deviating verifiers and $`S`$ for the simulator. For fixed thresholds, decision error in $`(0,1/8]`$ and simulation error in $`[0,1/8]`$, $`S=\Omega(M)`$. For $`0<a<e<1`$ also $`S=\Omega(\min\{\tfrac{k}{\log(2+M)},\tfrac{k^2}{M^2}\})`$. For $`a=0<e<1`$ also $`S=\Omega(k/\sqrt M)`$.

**Scope**  
Classical capped verifier, $`k\ge3`$, positive correctness error and possibly zero simulation error. The disjoint endpoint requires its own argument. This is a farness-specific tradeoff.

[Reading copy](entries/F02/F02.pdf) · [Page map](entries/F02/EVIDENCE.md) · [Review](entries/F02/REVIEW.md) · [Reproduction](entries/F02/REPRODUCE.md)

### [CRY-01-F03 · Sample regimes for malicious verifiers with comparable budgets](entries/F03/README.md)

For the two-distribution malicious-verifier problem, minimize the larger sample budget. At fixed $`0\le a<e<1`$ and fixed small errors the order is $`k^{2/3}`$. At fixed $`a<e=1`$ it is $`\sqrt k`$.

**Scope**  
The two budgets may have different constant factors. The cap on deviating verifiers remains the verifier budget. We do not require the same numerical cap for the simulator. Changing $`a`$, $`e`$ or confidence with $`k`$ requires the separate inequalities and their constants. No simultaneous time optimum is claimed. The relative-interior polynomial argument needs the far threshold below one. Ignored real draws still contribute to the degree.

[Reading copy](entries/F03/F03.pdf) · [Page map](entries/F03/EVIDENCE.md) · [Review](entries/F03/REVIEW.md) · [Reproduction](entries/F03/REPRODUCE.md)

### [CRY-01-F04 · Communication near optimal honest-verifier privacy](entries/F04/README.md)

For fixed $`0<a<e<1`$, $`0<s<c<1`$ and sufficiently large fixed sample cap $`m`$, approaching optimum honest simulation error costs $`(2n+o(1))\log_2 k`$ worst-case bits as $`k`$ grows. Here $`n=m`$ unless the boundary randomization permits the deletion of one trial, as specified below. We require $`B_m(s)>c`$ and the finite inequalities in the supporting communication proof, including its test for a randomized boundary. They hold for all sufficiently large $`m`$ in this interior range. The converse allows a single sampling simulator with worst-case budget $`o(\sqrt{k})`$. The construction uses at most $`n`$ simulator draws. Both communication schedules count all transmitted bits and expose no free timing information.

**Scope**  
The converse uses fixed local algorithms at each alphabet size. For classical strategies selected separately for each far pair, it requires a simulator on each side using the local law and a constant number of opposite samples. Both full-tape simulation errors, including shared coins, must vanish. The endpoint $`a=0`$ requires separate conditions.

[Reading copy](entries/F04/F04.pdf) · [Page map](entries/F04/EVIDENCE.md) · [Review](entries/F04/REVIEW.md) · [Reproduction](entries/F04/REPRODUCE.md)

### [CRY-01-F05 · Finite-communication feasibility and obstructions to equality](entries/F05/README.md)

For $`0\le a<e<1`$ and $`0<s<c<1`$, there exist finite classical communication trees at sample budget $`m`$, one for each alphabet size $`k`$, that meet near acceptance at most $`s`$ and far acceptance at least $`c`$ on general alphabets exactly when $`c<B_m(s)`$. For each $`k`$ the same local honest rules apply to every input pair, each rule using only its own distribution and allowed randomness.

**Scope**  
The attainable binary testing curve alone cannot settle equality on general alphabets. The entangled extension requires input-independent initial resources and the stated soundness model. If strategies can depend on the pair, take $`a=0`$, $`e=s=1/2`$, $`m=1`$. A prover can hardwire a maximum-posterior source table and guess the origin of a fair mixture draw. Near identical laws give success $`1/2`$ against any table, and far success is at least $`3/4=B_1(s)`$. This removes the strict boundary in that example.

[Reading copy](entries/F05/F05.pdf) · [Page map](entries/F05/EVIDENCE.md) · [Review](entries/F05/REVIEW.md) · [Reproduction](entries/F05/REPRODUCE.md)

### [CRY-01-F06 · Best simulation error at a finite sample budget](entries/F06/README.md)

Fix $`0\le a<e<1`$, $`0<s<c<1`$ and total sample cap $`m\ge1`$ with strict binomial feasibility. One simulator per alphabet size must approximate the full view uniformly over far pairs with $`o(\sqrt k)`$ draws. The error infimum is $`\min_z\sup_\mu\min_{\theta\in\mathcal A_\mu}\mathcal L_\mu(\theta,z)`$. For rational parameters finite linear programs approximate it from both sides.

**Scope**  
The simulator distribution precedes the choice of reliability law. The table may depend on that law. Exact rational programs require rational input parameters. A finite protocol need not attain the infimum. For context, at $`a=0`$, $`0<e<1`$ and sufficiently large fixed $`m`$, the separate CRY-01-F05 theorem gives equality to its thinning benchmark for $`s/c>1/2`$ and a strict improvement for $`s/c\le1/2`$. Strict improvement at zero near distance requires a far threshold below one. The disjoint endpoint permits exact simulation in the stated example.

[Reading copy](entries/F06/F06.pdf) · [Page map](entries/F06/EVIDENCE.md) · [Review](entries/F06/REVIEW.md) · [Reproduction](entries/F06/REPRODUCE.md)

### [CRY-01-F07 · Joint costs of near-zero privacy error and correctness](entries/F07/README.md)

For $`k\ge2`$ and fixed $`0\le a<e<1`$, let $`L=1+\log(1/\delta)`$ and $`H=1+\log(1/\eta)`$ for correctness and honest simulation errors. Take $`0<\delta\le\delta_0<1/2`$ for fixed $`\delta_0`$, and $`H=\infty`$ at $`\eta=0`$. Count $`B=\max(s,T)`$ for verifier and simulator worst-case draw caps $`s,T`$. With two isolated classical provers who know their respective laws, the optimal common sample order is $`L+\min\{H,k^{2/3}L^{1/3}\}`$ for general inputs. The flat case, with each law uniform on an unknown support, replaces the last term by $`\sqrt{kL}`$.

**Scope**  
The result counts the larger of the verifier and simulator worst-case sample caps. The proof fixes the two distance thresholds and an upper bound below one half on the correctness error. Time and communication can increase.

[Reading copy](entries/F07/F07.pdf) · [Page map](entries/F07/EVIDENCE.md) · [Review](entries/F07/REVIEW.md) · [Reproduction](entries/F07/REPRODUCE.md)

### [CRY-01-F08 · Fixed verifier budgets and large-budget limits](entries/F08/README.md)

Fix $`0\le e_1<e_2<1`$ and decision error $`0<\delta<1/2`$. With a fixed honest-verifier sample cap, sufficiently demanding full-view simulation can require an expected $`\Omega(k)`$ simulator samples. For a sufficiently large constant cap, $`O(k)`$ samples suffice for perfect simulation.

**Scope**  
The two budgets belong to different parties. Joint growth can be sublinear even when a fixed verifier budget forces a linear simulator. With a forced equal split between sampling ports only the stated exponential comparison persists.

[Reading copy](entries/F08/F08.pdf) · [Page map](entries/F08/EVIDENCE.md) · [Review](entries/F08/REVIEW.md) · [Reproduction](entries/F08/REPRODUCE.md)

### [CRY-01-F09 · Communication overhead from both complete random tapes](entries/F09/README.md)

Fix $`0\le a<e<1`$, a constant verifier sample cap and targets $`0<s<c<1`$. Let $`R_n(u,v;\alpha)`$ be the maximum power against $`\mathrm{Bin}(n,v)`$ at size $`\alpha`$ under $`\mathrm{Bin}(n,u)`$. Set $`p=(1+a)/2`$, $`r=(1+e)/2`$, $`J=\min\{n:R_n(p,r;s)\ge c\}`$ and $`\Delta=c-R_{J-1}(p,r;s)`$. A single simulator for the given side must simulate its full prover view on every far pair to total variation error $`\delta+o(1)`$ with at most $`M`$ opposite samples for fixed $`M`$. For a fixed schedule, $`\Phi_M(\delta)<\Delta`$ forces at least $`J\log_2 k-O(1)`$ bits on the opposite link. Variable lengths require a joint condition.

**Scope**  
The statement permits separately selected classical strategies. Removing shared tape from the simulated view permits a roughly single-address construction. One link alone does not establish the sum.

[Reading copy](entries/F09/F09.pdf) · [Page map](entries/F09/EVIDENCE.md) · [Review](entries/F09/REVIEW.md) · [Reproduction](entries/F09/REPRODUCE.md)

### [CRY-01-F10 · Multiple rounds, feedback and prior entanglement](entries/F10/README.md)

Write $`J`$ for the minimum number of independent Bernoulli trials admitting a test at parameters $`(1+a)/2,(1+e)/2`$ for the required size and power. For $`0\le a<e<1`$, $`0\le s<c\le1`$, finite $`J`$, fixed sample cap $`m\ge J`$ and targets $`c-o(1),s+o(1)`$, the optimal leading total cost is $`2J`$ in units of $`\log_2 k`$ for fixed schedules with separate local honest rules. The number of rounds may grow. This holds for classical rules and for prior entanglement of uniformly bounded Schmidt rank.

**Scope**  
The rank bound weakens with growing $`r`$. The general commuting case is left at its own coefficient. The fraction involving $`J-1`$ has no meaning at $`J=1`$.

[Reading copy](entries/F10/F10.pdf) · [Page map](entries/F10/EVIDENCE.md) · [Review](entries/F10/REVIEW.md) · [Reproduction](entries/F10/REPRODUCE.md)

### [CRY-01-F11 · How many samples can short communication exploit?](entries/F11/README.md)

For fixed sample cap, an arbitrary-round classical farness transcript needs $`\Omega(k^J)`$ possible records. Here $`J`$ is the least number of Bernoulli trials meeting the acceptance targets at success parameters $`(1+a)/2,(1+e)/2`$.

**Scope**  
Records include routing, framing and stopping decisions. A binary tree charging all of these gives a total cost of at least $`J\log_2 k-O(1)`$ bits. With unbounded free framing we assert only a record count. Directional estimates require more structure, such as uniform local honesty across inputs or the stated full-view simulation guarantees. The transcript-count lower bound includes $`e=1`$. The stronger two-link claim requires $`e<1`$.

[Reading copy](entries/F11/F11.pdf) · [Page map](entries/F11/EVIDENCE.md) · [Review](entries/F11/REVIEW.md) · [Reproduction](entries/F11/REPRODUCE.md)

### [CRY-01-F12 · Constant-round protocols for arbitrary tolerance and error](entries/F12/README.md)

For general distributions on $`k\ge2`$ letters, $`0\le a<e\le1`$ and correctness error $`0<\delta<1/3`$, the minimax total verifier sample count in this model is $`\Theta((1-a)\log(1/\delta)/(e-a)^2)`$. The upper bound gives perfect simulation of the honest verifier and of each individual honest prover. The latter simulator knows which prover it simulates. The lower bound also applies without privacy.

**Scope**  
The dependence on a narrowing threshold gap must be retained. The one-round fixed-error result has different quantifiers. No uniform communication optimum is inferred. Individual simulation is for a specified role. A common simulator is given the role explicitly.

[Reading copy](entries/F12/F12.pdf) · [Page map](entries/F12/EVIDENCE.md) · [Review](entries/F12/REVIEW.md) · [Reproduction](entries/F12/REPRODUCE.md)

### [CRY-01-F13 · A general transformation for malicious-verifier perfect zero knowledge](entries/F13/README.md)

The conversion uses effective access to the bounded classical verifier, enough to enumerate its finite decision tree. Each isolated prover can evaluate cumulative masses of its own law and sample exactly. On rational grids finite enumeration supplies the bounded verifier's game value. Reference samples and delayed masking give exact simulation at increased resource cost. The relevant finite game values must be approximable effectively. The simulation guarantee covers the specified bounded classical deviations.

**Scope**  
The finite bounds must be effective. Exact simulation means zero statistical distance. The compilation permits increased sample, communication and computational costs. The first opening of each pair has a uniform masked vector. The partner is then fixed by the XOR constraint. Both masks need not remain independent.

[Reading copy](entries/F13/F13.pdf) · [Page map](entries/F13/EVIDENCE.md) · [Review](entries/F13/REVIEW.md) · [Reproduction](entries/F13/REPRODUCE.md)

### [CRY-01-F14 · Commitments, private comparisons and two-stage quantum soundness](entries/F14/README.md)

For a two-exchange threshold test with $`n`$ draws per port, $`2n`$ in total, private comparison and compressed commitments give polynomial transmitted length in $`n`$ and $`\log k`$. The set of possible table indices may still have exponential size.

**Scope**  
Two exchanges and a longer masked protocol have different timing. A product value for an independent table game is a separate assertion. A bound on a particular opening length is not a protocol-independent optimum. Individual simulation is for a specified role. A common simulator is given the role explicitly.

[Reading copy](entries/F14/F14.pdf) · [Page map](entries/F14/EVIDENCE.md) · [Review](entries/F14/REVIEW.md) · [Reproduction](entries/F14/REPRODUCE.md)

### [CRY-01-F15 · Cheating beyond entanglement and hidden positions](entries/F15/README.md)

For each target error choose a finite verifier budget, then hold it fixed over alphabet sizes. Sampling precedes the questions. At each size $`2N`$ one full-view simulator must work on every far input using $`o(\sqrt N)`$ samples. For fixed thresholds $`0\le a<e\le1`$, the one-round region for arbitrarily small constant errors against pooled or nonsignalling answers is $`a<e^2`$. The construction has fixed sample budgets independent of alphabet size. For $`a\ge e^2`$, fixed verifier budget and one simulator using $`o(\sqrt N)`$ samples on alphabets of size $`2N`$, the completeness and nonsignalling soundness probabilities satisfy $`c-s\le5\sqrt{13\eta}+o(1)`$ at uniform full-view error $`\eta`$. A time-ordered nonsignalling response also defeats one specified staged test.

**Scope**  
These are distinct adversarial models. The sparse-support bound permits hidden positions and extra draws for a fixed verifier budget. It gives no corresponding impossibility for ordinary classical or entangled cheaters, or for arbitrary growth of the verifier budget with the domain. The exhibited response is specific to its original protocol.

[Reading copy](entries/F15/F15.pdf) · [Page map](entries/F15/EVIDENCE.md) · [Review](entries/F15/REVIEW.md) · [Reproduction](entries/F15/REPRODUCE.md)

### [CRY-01-F16 · Lower degree of the test does not imply fewer samples](entries/F16/README.md)

As in Wästlund's coin-flipping example, the degree of a success polynomial can be strictly smaller than its minimum number of Bernoulli trials. In particular $`z^3+(1-z)^3`$ needs three trials although its ordinary degree is two.

**Scope**  
This rules out inferring trial count solely from the degree of the averaged transcript. The additional origin-guessing analysis concerns posterior-optimal answers under its own mask.

[Reading copy](entries/F16/F16.pdf) · [Page map](entries/F16/EVIDENCE.md) · [Review](entries/F16/REVIEW.md) · [Reproduction](entries/F16/REPRODUCE.md)

### [CRY-01-F17 · Single-prover parallel repetition and arbitrary rewards](entries/F17/README.md)

One classical prover answers independent finite tests in parallel. For any coordinatewise nondecreasing reward the optimum is obtained by independent optimal play. For general rewards the stated inclusions hold for every collection of independent tests with the given acceptance intervals. Both bounds are sharp across such collections.

**Scope**  
Independence of verifier experiments and the single-prover model matter. General rewards require the full set comparison. This argument does not solve multiprover parallel repetition.

[Reading copy](entries/F17/F17.pdf) · [Page map](entries/F17/EVIDENCE.md) · [Review](entries/F17/REVIEW.md) · [Reproduction](entries/F17/REPRODUCE.md)

### [CRY-01-F18 · Exponential advantage of joint answers and the critical window](entries/F18/README.md)

For a nonmonotone acceptance set in independent classical tests, separate success and coordinated failure can both be exponentially small. With fixed free-coordinate probability $`0<\alpha<1`$ and equiprobable forced signs, the transition for the maximum coordinated success over all acceptance sets of size $`2^{m-r}`$ occurs near $`r=\alpha m`$.

**Scope**  
Failure refers to missing a joint acceptance set. It does not mean the union of single-test rejections. Coordinatewise increasing rewards have a different product law. For $`m=6r`$ and $`\alpha=1/3`$, require equality within $`r`$ disjoint pairs. The correct size holds, yet the coordinated value is $`(7/9)^r`$ since a pair fails precisely on opposite forced signs.

[Reading copy](entries/F18/F18.pdf) · [Page map](entries/F18/EVIDENCE.md) · [Review](entries/F18/REVIEW.md) · [Reproduction](entries/F18/REPRODUCE.md)

### [CRY-01-F19 · Threshold tails for independent finite-field challenges](entries/F19/README.md)

Allow local classical responses with shared randomness or local quantum measurements on a shared state, without communication. For each independent challenge take uniform $`x`$ in the field of order eight and an independent fair bit $`b`$. One player sees only the field-element string and the other only the bit string. The players separately return $`c,p`$ in the field and win if $`c+p=bx`$. If $`N`$ counts wins in $`n`$ coordinates, $`\small \Pr(N\ge nq)\le\exp[-nD(q\Vert v)]`$ for $`v=(1+7/\sqrt2)/8<q\le1`$. The complete question strings are mutually independent and independent of the shared state.

**Scope**  
For arbitrary nonsignalling answers the conclusion fails. Draw the first answer string uniformly and set the second to the coordinatewise target minus the first. Both marginals are uniform for every question pair, yet every coordinate wins.

[Reading copy](entries/F19/F19.pdf) · [Page map](entries/F19/EVIDENCE.md) · [Review](entries/F19/REVIEW.md) · [Reproduction](entries/F19/REPRODUCE.md)

### [CRY-01-F20 · Optimal risk for a fixed comparison prior](entries/F20/README.md)

For two explicitly specified coordinate priors, the optimal Bayes error with a hard budget of $`S`$ adaptive queries equals one half of the expected minimum of two likelihoods under the fair reference law. The hypotheses have equal prior, and each hidden sign is drawn once and retained. At $`a=1`$ the two ports have disjoint supports conditional on the signs, yet the hypotheses can have overlapping observation laws. At this endpoint the error is $`\frac12\mathbb E[2^{J-T}]`$, where $`T`$ counts core records and $`J`$ counts occupied boxes.

**Scope**  
The proof specifies a fixed equal-prior experiment with retained independent signs. The risk is for this experiment only. The finite calculations test its formulas. No unrestricted minimax or priority claim is made.

[Reading copy](entries/F20/F20.pdf) · [Page map](entries/F20/EVIDENCE.md) · [Review](entries/F20/REVIEW.md) · [Reproduction](entries/F20/REPRODUCE.md)

### [CRY-01-F21 · Additional communication in one-round farness verification](entries/F21/README.md)

First choose a nondecreasing binomial test and a draw count $`m`$ with slack for the target errors. For this fixed $`m`$ as $`k`$ grows, the one-round protocol sends two copies of the sample addresses using $`2m\lceil\log_2 k\rceil`$ bits. Its remaining communication is bounded by $`(1+\log\log(4k))^{O(m)}`$.

**Scope**  
General distributions and an honest verifier. The overhead excludes the sample names. Its degree depends on $`m`$. The two-stage construction achieves a smaller overhead under a different round constraint. Individual simulation is for a specified role. A common simulator is given the role explicitly.

[Reading copy](entries/F21/F21.pdf) · [Page map](entries/F21/EVIDENCE.md) · [Review](entries/F21/REVIEW.md) · [Reproduction](entries/F21/REPRODUCE.md)

### [CRY-01-F22 · Additional communication in two-stage farness verification](entries/F22/README.md)

For fixed distance thresholds and errors a two-stage farness test uses $`O(1+\log\log(4k))`$ additional bits after the two transmissions of the sample names. It allows commuting-operator cheating, perfect privacy for each prover with its role specified and statistical simulation of the honest verifier's full view.

**Scope**  
The comparison is accompanied by a table whose length is exponential in the fixed sample count. The argument uses two stages. It does not give the same overhead for a single simultaneous exchange. Individual simulation is for a specified role. A common simulator is given the role explicitly.

[Reading copy](entries/F22/F22.pdf) · [Page map](entries/F22/EVIDENCE.md) · [Review](entries/F22/REVIEW.md) · [Reproduction](entries/F22/REPRODUCE.md)

### [CRY-01-F23 · Private simultaneous comparison with perfect transcript privacy](entries/F23/README.md)

Two senders each hold an $`n`$-bit integer. With a shared random tape hidden from the referee, one simultaneous message each gives comparison error below $`1/8`$ and exact transcript simulation from the true comparison bit. Each link and total encoding randomness have order $`n`$.

**Scope**  
Perfect transcript privacy coexists with nonzero decoding error. Ball, Podolskii and Prior, arXiv:2612.15483v1, consider a different multiparty one-bit-input setting. No zero-error optimum is asserted.

[Reading copy](entries/F23/F23.pdf) · [Page map](entries/F23/EVIDENCE.md) · [Review](entries/F23/REVIEW.md) · [Reproduction](entries/F23/REPRODUCE.md)

### [CRY-01-F24 · An affine criterion for preserving table-game values under all priors](entries/F24/README.md)

In normalized column encodings over a binary extension field the affine-hull criterion preserves table-game values for every prior. For $`1\le L\le N`$ and field size $`q\ge N`$, taking all sets of at most $`L`$ labels among $`N`$, the least column dimension satisfying the common-intersection criterion for every subfamily is $`\min(N,2L)`$ except for $`N=2L`$ with even $`L`$, when it is one less.

**Scope**  
The dimension lower bound concerns this column model only. Checking pairwise intersections misses the condition on arbitrary subfamilies. For fixed $`q`$ and $`L=1`$ the exact dimension is $`1+\lceil\log_q N\rceil`$. Over the four-element field five labels therefore need three coordinates. The restriction on coefficients at support size twice the list length assumes the full intersection criterion.

[Reading copy](entries/F24/F24.pdf) · [Page map](entries/F24/EVIDENCE.md) · [Review](entries/F24/REVIEW.md) · [Reproduction](entries/F24/REPRODUCE.md)

### [CRY-01-F25 · Linear question length for Hamming balls of fixed radius](entries/F25/README.md)

For all Hamming balls of fixed radius on $`m`$-bit words, normalized column games can preserve the exact value for every prior with question length $`\Theta(m)`$ per party at fixed answer length. At radius one, the minimum column dimension $`d`$ is four for $`m=2,3`$, and $`5\le d\le7`$ for $`m\ge4`$.

**Scope**  
The matrix may be chosen separately for each length. This is a nonuniform statement with constants depending on the radius. For $`m\ge4`$ at radius one the exact minimum is left undetermined. The minimum four counts coordinates over the extension field. The question bit length is the dimension times the extension degree.

[Reading copy](entries/F25/F25.pdf) · [Page map](entries/F25/EVIDENCE.md) · [Review](entries/F25/REVIEW.md) · [Reproduction](entries/F25/REPRODUCE.md)

## [Binarization, intrinsic information and processing channels](guide/K.md)

### [CRY-01-K01 · KTV Conjecture 7.5 for the four-letter source](entries/K01/README.md)

For the four-letter XOR source ($`q=2`$), for every $`x=8a\ge\sqrt2`$ and every one-letter binary rule $`b_j=\Pr(B=0\mid Y=j)`$, a stochastic channel chosen by Eve can make $`X`$ and $`B`$ conditionally independent. Her action on shared labels is either identity or constant, so at least one of the four shared transitions is zero.

**Scope**  
Candidate answer to Khesin, Tung and Vedula, Conjecture 7.5. The grid contains 625 binary rules at each of four rational parameter pairs. The analytic construction covers the exact boundary and all real parameters in the stated range.

[Reading copy](entries/K01/K01.pdf) · [Page map](entries/K01/EVIDENCE.md) · [Review](entries/K01/REVIEW.md) · [Reproduction](entries/K01/REPRODUCE.md)

### [CRY-01-K02 · Zero-mass rows in KTV Theorem 7.2](entries/K02/README.md)

Possible correction to the proof of Khesin, Tung and Vedula, Theorem 7.2. For $`m_{iw}=\Pr(X=i,W=w)`$ and $`\small q_{iw}=\Pr(X=i,B=0,W=w)`$ test $`m_{iw}q_{jw}=m_{jw}q_{iw}`$. A zero row needs no conditional probability.

**Scope**  
The two parameter conventions give distinct binary rules. Both admit erasure. The filtering theorem supplies the separate universal step. The proposed reading has no confirmed erratum from the original authors.

[Reading copy](entries/K02/K02.pdf) · [Page map](entries/K02/EVIDENCE.md) · [Review](entries/K02/REVIEW.md) · [Reproduction](entries/K02/REPRODUCE.md)

### [CRY-01-K03 · Three interpretations of KTV Conjecture 7.11](entries/K03/README.md)

On four-point coordinate lines of an array in dimension $`N\ge2`$, let $`P_L=I-\mathbf1 w^\top`$ on the line and zero elsewhere, with $`\sum w_i=1`$. Line projections are linearly independent. All line operations $`I+(d-1)P_L`$ can be generated by other lines using finite real compositions exactly when all four weights are nonzero. With positive weights, requiring every factor to preserve the probability cube obstructs nontrivial such generation.

**Scope**  
The third reading of Conjecture 7.11 requires each factor to preserve the probability cube. With positive weights a nonidentity stochastic step spreads some off-target point to at least three positions. Later steps cannot restore its point mass. This obstruction is compatible with real composition.

[Reading copy](entries/K03/K03.pdf) · [Page map](entries/K03/EVIDENCE.md) · [Review](entries/K03/REVIEW.md) · [Reproduction](entries/K03/REPRODUCE.md)

### [CRY-01-K04 · Fixed-blocklength version of KTV Conjecture 7.1](entries/K04/README.md)

For each fixed blocklength $`n`$ there is a finite computable real algebraic threshold $`x_n`$ sufficient for all pairs of stochastic binary rules on the four-letter source. The thresholds are nondecreasing.

**Scope**  
Conjecture 7.1 requires a single finite $`x`$ valid for all lengths. The remaining question is $`\sup_n x_n<\infty`$. A monotone sequence of finite numbers may diverge. Appendix H of Pauwels, Gisin and Renner concerns the relevant source.

[Reading copy](entries/K04/K04.pdf) · [Page map](entries/K04/EVIDENCE.md) · [Review](entries/K04/REVIEW.md) · [Reproduction](entries/K04/REPRODUCE.md)

### [CRY-01-K05 · A uniform necessary lower bound for randomized bits on both sides](entries/K05/README.md)

For the four-letter XOR source in the two-bit stochastic model the universal thresholds satisfy $`x_n>1.0434299577`$ for all $`n\ge1`$.

**Scope**  
The decimal $`1.0434299580`$ is a sufficient point for the specific rule, not an upper bound on the universal threshold. The proof supplies directed comparisons and separates the earlier same-rule transport estimate.

[Reading copy](entries/K05/K05.pdf) · [Page map](entries/K05/EVIDENCE.md) · [Review](entries/K05/REVIEW.md) · [Reproduction](entries/K05/REPRODUCE.md)

### [CRY-01-K06 · The one-copy threshold when one side keeps its entire letter](entries/K06/README.md)

For the four-letter XOR source with unrestricted stochastic processing by Eve, when one party retains its full letter, the exact universal threshold for a stochastic bit on the other side is $`x=\sqrt2`$. For a deterministic bit it is $`a=1/6`$. A deterministic three-output rule can keep intrinsic information positive at every finite noise level.

**Scope**  
Both thresholds retain the entire opposite letter. They need not equal the threshold when both parties output bits. Positive intrinsic information alone is insufficient for a positive secret-key rate.

[Reading copy](entries/K06/K06.pdf) · [Page map](entries/K06/EVIDENCE.md) · [Review](entries/K06/REVIEW.md) · [Reproduction](entries/K06/REPRODUCE.md)

### [CRY-01-K07 · Separating deterministic and randomized binarizations](entries/K07/README.md)

In the four-letter XOR source ($`q=2`$) the following property holds exactly when $`x\ge1`$. For every pair of deterministic one-letter binary rules, some Eve channel makes their outputs conditionally independent. For $`1\le x\le26/25`$ a stochastic one-letter pair and a deterministic 125-copy pair have strictly positive intrinsic information.

**Scope**  
The length 125 is sufficient. No minimum length or positive key rate is claimed. The local program verifies the integer inequalities, including the perturbation margin. For each fixed channel the perturbation bound averages over its outputs. A rare individual slice can have much larger error.

[Reading copy](entries/K07/K07.pdf) · [Page map](entries/K07/EVIDENCE.md) · [Review](entries/K07/REVIEW.md) · [Reproduction](entries/K07/REPRODUCE.md)

### [CRY-01-K08 · Eliminating private randomness across all blocklengths](entries/K08/README.md)

For any finite independent-copy source, vanishing intrinsic information after every deterministic bit pair at every blocklength is equivalent to the same property allowing independent local coins. The pair is fixed before the channel is chosen. A deterministic realization may increase the blocklength.

**Scope**  
The blocklength changes. The equivalence is consistent with strict separation at a given length.

[Reading copy](entries/K08/K08.pdf) · [Page map](entries/K08/EVIDENCE.md) · [Review](entries/K08/REVIEW.md) · [Reproduction](entries/K08/REPRODUCE.md)

### [CRY-01-K09 · Vanishing intrinsic information when one side is binary](entries/K09/README.md)

For a finite source $`(X,B,Z)`$ with $`|X|=m`$ and binary $`B`$, vanishing intrinsic information has a finite semidefinite feasibility test with block order at most $`\lfloor m/2\rfloor+1`$. For two binary terminals second-order cones suffice.

**Scope**  
The test decides vanishing. It does not evaluate an arbitrary positive infimum. A rational input may require irrational transition probabilities.

[Reading copy](entries/K09/K09.pdf) · [Page map](entries/K09/EVIDENCE.md) · [Review](entries/K09/REVIEW.md) · [Reproduction](entries/K09/REPRODUCE.md)

### [CRY-01-K10 · The 512 deterministic binary maps of a three-letter source](entries/K10/README.md)

For two copies of the three-letter source of Gisin and Wolf as presented by Khesin, Tung and Vedula in Section 6, all 512 deterministic binary rules on one side admit an exact erasing channel when the other party retains the full input.

**Scope**  
The calculation permits those deterministic two-copy maps. Taking convex combinations of rules with different channels need not give one channel for every stochastic rule.

[Reading copy](entries/K10/K10.pdf) · [Page map](entries/K10/EVIDENCE.md) · [Review](entries/K10/REVIEW.md) · [Reproduction](entries/K10/REPRODUCE.md)

### [CRY-01-K11 · Rejection sampling and tree elimination](entries/K11/README.md)

In the filtered four-letter XOR table give heavy matches mass $`c>0`$ and the two cross directions masses $`h,\ell`$. For one copy, every pair of filters with input-dependent rejection admits an erasing channel, chosen separately for that pair, exactly when $`h\ell\ge c`$. Under $`h\ell\ge c`$, at any length it suffices that one party's retained bit tensor admit a rooted tree of input positions for which every subtree unfolding has rank at most two. For the public discussion application we condition on the public transcript and use independent private random tapes. The separate entropy bound assumes the original symmetric source with $`x\ge\sqrt2`$.

**Scope**  
The complete local filtering manuscript covers rejection, both capacity constraints, tree elimination, transcript leakage and perturbations. Separate erasing channels for individual slices need not work jointly. The unrestricted high-noise two-way rate remains open. The equivalence concerns a single copy. Zero cross mass is ruled out before division. The tree condition at greater lengths is sufficient.

[Reading copy](entries/K11/K11.pdf) · [Page map](entries/K11/EVIDENCE.md) · [Review](entries/K11/REVIEW.md) · [Reproduction](entries/K11/REPRODUCE.md)

### [CRY-01-K12 · Classifying subspaces for a common processing channel](entries/K12/README.md)

For the four-letter source, let $`d\ne0`$ with $`\sum_i d_i=0`$. For the three-dimensional space of one-letter rules satisfying $`d\cdot f=0`$, a single Eve channel erases the family against the full other letter at some finite noise exactly when $`d_0d_1<0`$ or $`d_2d_3<0`$.

**Scope**  
A zero product does not count as a sign change. This is a common-channel test. Choosing a separate channel for each individual function weakens the task.

[Reading copy](entries/K12/K12.pdf) · [Page map](entries/K12/EVIDENCE.md) · [Review](entries/K12/REVIEW.md) · [Reproduction](entries/K12/REPRODUCE.md)

### [CRY-01-K13 · Piecewise thresholds for parallel difference rules](entries/K13/README.md)

Fix the four-letter XOR source ($`q=2`$). One channel must work for all one-letter rules satisfying $`f_3-f_2=B(f_1-f_0)`$, with the other party retaining its full letter. Put $`b=|B|`$. The least cross mass allowing this simultaneous erasure has four regimes with breakpoints $`b^2=2/7,8/21,8/9`$.

**Scope**  
At $`B=0`$ the answer is one. The breakpoints are squared slopes. The opposite party has its full observation, and the channel must work throughout the stated family.

[Reading copy](entries/K13/K13.pdf) · [Page map](entries/K13/EVIDENCE.md) · [Review](entries/K13/REVIEW.md) · [Reproduction](entries/K13/REPRODUCE.md)

### [CRY-01-K14 · Joint processing versus block products](entries/K14/README.md)

In the four-letter XOR model ($`q=2`$), for each $`n\ge26`$ there is a fixed pair of stochastic bit rules admitting erasure by a product of thirteen disjoint two-site channels with any remaining sites ignored for every $`x\ge1`$ but by no product of one-site channels for $`x>1`$. More generally, let $`t`$ be a positive integer with $`\lceil n/t\rceil\ge10t+8`$. A second construction admits joint erasure for $`x\ge1`$ and rules out every product over blocks of size at most $`t`$ for $`x>1`$.

**Scope**  
The product obstruction uses $`x>1`$. Joint processing in the examples works already for $`x\ge1`$. The length 26 is a sufficient construction length. The general estimate alone does not make it minimal. The obstruction uses the four-letter XOR source, positive integer block size and retained block outputs without further joint processing.

[Reading copy](entries/K14/K14.pdf) · [Page map](entries/K14/EVIDENCE.md) · [Review](entries/K14/REVIEW.md) · [Reproduction](entries/K14/REPRODUCE.md)

### [CRY-01-K15 · Parity posteriors under conditional independence of all classes](entries/K15/README.md)

Under posterior independence of the entire two class words, the admissible posterior laws of a parity and their confidence thresholds have a sharp description. For $`x>1`$ and $`k\ge2`$ selected sites, put $`\lambda=(x-1)/(x+1)`$. The optimal probability of certifying a prescribed parity sign is $`\lambda^k/(1+\lambda^k)`$ jointly and $`\lambda^k/(1+\lambda)`$ under sequential use of locally admissible channels without revisiting a site.

**Scope**  
Independence of complete class words implies independence of any specified pair of local functions of those classes. This implication does not extend to functions that use further letter information. The envelope here cannot upper bound general pair-dependent processing without that restriction.

[Reading copy](entries/K15/K15.pdf) · [Page map](entries/K15/EVIDENCE.md) · [Review](entries/K15/REVIEW.md) · [Reproduction](entries/K15/REPRODUCE.md)

### [CRY-01-K16 · Exact decorrelation by an appended parity block](entries/K16/README.md)

In the four-letter XOR source with $`x>1`$, fix prefix scores $`F,G`$ and append class parities. The minimum positive suffix length admitting erasure differs from the first length that passes the necessary test by at most a constant depending only on $`x`$. The test itself depends on $`F,G`$.

**Scope**  
The suffix changes the functions being binarized. Ignoring extra samples does not confer the same benefit.

[Reading copy](entries/K16/K16.pdf) · [Page map](entries/K16/EVIDENCE.md) · [Review](entries/K16/REVIEW.md) · [Reproduction](entries/K16/REPRODUCE.md)

### [CRY-01-K17 · Smooth duality, required degree and support](entries/K17/README.md)

For the four-letter source, let the normalized continuous positive weight be bounded uniformly away from zero and let the increasing homeomorphism and its inverse have uniformly bounded Lipschitz constants. A positive dual score requires $`\log_2 n\ge(x-1)^2/2`$ $`{}-O((\log x)^2)`$ as $`x`$ grows.

**Scope**  
This only constrains the specified regular dual class. Passing the necessary hidden-symbol test does not imply positive intrinsic information. Some passing examples admit exact erasure. The eight-label residual violates the finite-difference bound required in the four-letter model.

[Reading copy](entries/K17/K17.pdf) · [Page map](entries/K17/EVIDENCE.md) · [Review](entries/K17/REVIEW.md) · [Reproduction](entries/K17/REPRODUCE.md)

### [CRY-01-K18 · Approximation error with a common channel](entries/K18/README.md)

For the four-letter XOR source ($`q=2`$) with $`x\ge1`$, fix a channel before selecting the two binary rules. The minimax normalized conditional covariance lies between $`1/[6(x+1)]`$ and $`1/[2(x+1)]`$. The minimax conditional total variation from independence lies between $`1/[16(x+1)]`$ and $`1/[4(x+1)]`$. The bounds are uniform over blocklengths.

**Scope**  
The metrics measure approximate independence using a fixed processing. They are distinct from the rank-one decomposition loss $`C_n`$. A decaying upper bound at increasing noise does not give an exact zero at finite noise. The normalized covariance bounds apply to four letters and nonconstant rules. The denominator uses unconditional standard deviations.

[Reading copy](entries/K18/K18.pdf) · [Page map](entries/K18/EVIDENCE.md) · [Review](entries/K18/REVIEW.md) · [Reproduction](entries/K18/REPRODUCE.md)

### [CRY-01-K19 · Optimal constants for comparing posterior covariances](entries/K19/README.md)

On the four-letter source with $`x>1`$, under the specific randomized processing described in Section 1, the covariance matrix of the two raw conditional means and the raw joint moment dominates $`1+\kappa`$ times the covariance matrix of the two processed means and their product, in positive semidefinite order. The factor is sharp over all real scores and lengths. It equals $`x/(x-1)`$ for $`x\ge3`$.

**Scope**  
The comparison has a fixed direction between the posterior statistics defined in the proof. Taking absolute values changes the functional and can incur an exponential loss.

[Reading copy](entries/K19/K19.pdf) · [Page map](entries/K19/EVIDENCE.md) · [Review](entries/K19/REVIEW.md) · [Reproduction](entries/K19/REPRODUCE.md)

### [CRY-01-K20 · Scope of harmonic tests](entries/K20/README.md)

For the four-letter source with finite $`x\ge1`$, put $`H=\tfrac{(\mathbb E[F\mid Z]+\mathbb E[G\mid Z])^2}{4\mathbb E[FG\mid Z]}`$ for positive scores. At one site $`\mathbb E\log H\ge0`$. At any length the harmonic inequality $`\mathbb E H\ge1`$ holds when one score factors over sites and the other is arbitrary. The logarithmic inequality fails even for two product scores. Each strengthening $`\mathbb E H^p\ge1`$ with $`0<p<1`$ also has counterexamples.

**Scope**  
Counterexamples to a stronger test do not settle the harmonic inequality for arbitrary positive functions. The fractional exponent range excludes both endpoints. At $`x=1/2`$ and $`F=G=(1,1,2,2)`$ the shared and private labels give $`H=9/10`$ and $`9/8`$ with probabilities $`2/3`$ and $`1/3`$. Thus $`\mathbb E H=39/40<1`$, illustrating the importance of the parameter range.

[Reading copy](entries/K20/K20.pdf) · [Page map](entries/K20/EVIDENCE.md) · [Review](entries/K20/REVIEW.md) · [Reproduction](entries/K20/REPRODUCE.md)

### [CRY-01-K21 · One-copy constants for complex phase tests](entries/K21/README.md)

For one copy of the four-letter XOR source and arbitrary complex local functions $`U,V`$, the sharp factor comparing $`|\mathbb E[\overline U V]|`$ to $`\mathbb E|\mathbb E[UV\mid Z]|`$ is $`\max(1,\sqrt2/x)`$ for $`x>0`$.

**Scope**  
Erasing a specific pair of bits with probability scores $`F,G`$ implies the factor-one inequality for $`U=a+bF`$ and $`V=c+dG`$ with complex coefficients. At $`x=1`$ the choice $`U=V=(1,0,\mathrm i/\sqrt2,0)`$ has ratio $`\sqrt2`$, by cancellation on the shared labels. Its three noncollinear values preclude such an affine representation. The general sharp factor does not decide binary erasure. The multicopy result requires the stated restrictions on slices.

[Reading copy](entries/K21/K21.pdf) · [Page map](entries/K21/EVIDENCE.md) · [Review](entries/K21/REVIEW.md) · [Reproduction](entries/K21/REPRODUCE.md)

### [CRY-01-K22 · Agreement and leakage under complex phase tests](entries/K22/README.md)

For accepted transcripts define $`d`$ as the allowed mean absolute conditional bias of Alice's sign given transcript and Eve. Maximize $`R=2\Pr(\text{agreement})-1`$ over finite sources satisfying the phase test and finite protocols with positive-probability public acceptance. The source may vary in this envelope. For $`0<d\le1`$ the envelope is $`\small \min_{0<s<1}(s^2+d(1+s^2)^2/(4s))`$.

**Scope**  
The optimization permits public discussion and postselection. A particular fixed four-letter source need not attain the envelope. An extra secret fair sign shared in advance would give $`R=1`$ at $`d=0`$ even on a constant source.

[Reading copy](entries/K22/K22.pdf) · [Page map](entries/K22/EVIDENCE.md) · [Review](entries/K22/REVIEW.md) · [Reproduction](entries/K22/REPRODUCE.md)

### [CRY-01-K23 · Five posteriors for optimal agreement](entries/K23/README.md)

At each interior leakage budget $`0<d<1`$, the minimum number of distinct posterior laws needed to attain the maximal agreement probability under the phase test is five. The lower bound holds at almost every accepted transcript. Binary observations and no discussion suffice for attainment.

**Scope**  
Count distinct conditional laws of the two outputs at a fixed accepted transcript. Five is the minimum. The result does not classify every attaining source. At zero leakage independent fair outputs give one posterior and zero correlation. At unit leakage constant equal outputs give one posterior and perfect agreement.

[Reading copy](entries/K23/K23.pdf) · [Page map](entries/K23/EVIDENCE.md) · [Review](entries/K23/REVIEW.md) · [Reproduction](entries/K23/REPRODUCE.md)

### [CRY-01-K24 · One-copy loss for a fixed rank-one mixture](entries/K24/README.md)

Write $`\tau=x/\sqrt2>0`$. The one-copy optimization $`C_1`$ concerns the worst absolute real product-score loss of a fixed nonnegative rank-one decomposition. The three regimes use continuous cancellation tests, a slope mixture and a dual bound at large mass. In particular $`C_1\sim1/\tau`$ at zero and $`C_1-1\sim1/(4\tau^2)`$ at infinity.

**Scope**  
The large-mass all-parameter argument remains a research manuscript. A finite replay cannot establish that continuum claim. A fixed rank-one decomposition need not be realizable by processing Eve's labels.

[Reading copy](entries/K24/K24.pdf) · [Page map](entries/K24/EVIDENCE.md) · [Review](entries/K24/REVIEW.md) · [Reproduction](entries/K24/REPRODUCE.md)

### [CRY-01-K25 · Multicopy exponent and matching bounds for a fixed mixture](entries/K25/README.md)

For all $`n\ge1`$ and $`\tau=x/\sqrt2>0`$, $`C_n\ge(1+1/(4\tau^2))^{n/2}`$. Equality is claimed from $`\tau_0`$ to $`\exp(2)/2-\exp(-2)/8`$, where $`\sqrt{1+4\tau_0^2}\arctan(2\tau_0)=1`$. The slope mixture covers the final segment from $`\sqrt{153}/8`$ to the upper endpoint.

**Scope**  
The interval claim is separate from the global lower bound. The exact-score replay covers 6,889 ordered score pairs at each of nine masses (62,001 comparisons) and boundary tests. It cannot imply multiplicativity at arbitrary mass.

[Reading copy](entries/K25/K25.pdf) · [Page map](entries/K25/EVIDENCE.md) · [Review](entries/K25/REVIEW.md) · [Reproduction](entries/K25/REPRODUCE.md)

### [CRY-01-K26 · A strict advantage of three-copy mixtures over products](entries/K26/README.md)

For $`0<l\le147000/228391`$ put $`\tau=l/(1+\sqrt{1+l^2}\arctan l)`$. A three-copy mixture has $`C_3<C_1^3`$, giving strict savings for every $`n\ge3`$.

**Scope**  
This proof gives no two-copy strict inequality. It concerns the decomposition functional and leaves the all-blocklength binary source conjecture unresolved.

[Reading copy](entries/K26/K26.pdf) · [Page map](entries/K26/EVIDENCE.md) · [Review](entries/K26/REVIEW.md) · [Reproduction](entries/K26/REPRODUCE.md)

## [Boolean functions, secret sharing and prediction](guide/A.md)

### [CRY-01-A01 · Worst-case inner-product extraction with biased seeds in four regimes](entries/A01/README.md)

Let $`X\in\mathbb F_2^n`$ have $`H_{\min}(X)\ge2`$, where $`n\ge3`$ and $`t=2^{n-3}`$. Assume $`S\in\mathbb F_2^n\setminus\{0\}`$ is independent of $`X`$ and $`\max_s\Pr[S=s]\le c`$ with $`1/(8t-1)\le c\le1`$. Twice the largest total variation distance of $`(S,S\cdot X)`$ from $`(S,U_1)`$ is successively $`(3t-1)c`$, $`(1+(t-1)c)/2`$, $`(2t-1)c`$ and $`1`$. The transitions occur at the reciprocals of $`5t-1`$, $`3t-1`$ and $`2t-1`$, in that order. For $`t=1`$ the last transition is at the endpoint $`c=1`$.

**Scope**  
Independence is imposed throughout the optimization. A pointwise bound on the largest posterior atom implies the same bound on average guessing probability. The reverse need not hold. A distance bound proved under the pointwise hypothesis need not extend to the average constraint alone. The finite check enumerates all quadruples for three and four bits.

[Reading copy](entries/A01/A01.pdf) · [Page map](entries/A01/EVIDENCE.md) · [Review](entries/A01/REVIEW.md) · [Reproduction](entries/A01/REPRODUCE.md)

### [CRY-01-A02 · Classical and quantum gaps in three-bit privacy amplification](entries/A02/README.md)

For a uniform nonzero three-bit seed independent of the joint system of the source and its side information, set the guessing-probability budget to $`1/4`$. The largest distances from a fair inner-product bit with no, classical and quantum information are $`1/7`$, $`9/56`$ and $`1/(2\sqrt7)`$ respectively. A qubit suffices for the last value.

**Scope**  
The Walsh program checks the two classical statements. The independent quantum argument has separate hypotheses. The three numerical optima refer to this dimension and this entropy budget.

[Reading copy](entries/A02/A02.pdf) · [Page map](entries/A02/EVIDENCE.md) · [Review](entries/A02/REVIEW.md) · [Reproduction](entries/A02/REPRODUCE.md)

### [CRY-01-A03 · Four-party thresholds under weak privacy and binary classification](entries/A03/README.md)

In zero-error sharing of a bit with equality of unauthorized supports, the minimum possible largest share alphabet for threshold three out of four is four. Every threshold $`3\le t<n`$ requires at least one alphabet of size four or larger. Binary alphabets suffice exactly at $`t=1,n`$.

**Scope**  
Bogdanov and Chen, Theorem 1, give the four-symbol upper bound. Here the exclusion uses ordered supports without anonymity. Equal supports do not require equal probabilities. We claim no priority.

[Reading copy](entries/A03/A03.pdf) · [Page map](entries/A03/EVIDENCE.md) · [Review](entries/A03/REVIEW.md) · [Reproduction](entries/A03/REPRODUCE.md)

### [CRY-01-A04 · Erasure prediction curves for fair secrets on seven and eight bits](entries/A04/README.md)

Let $`f`$ be a balanced sign on independent fair bits. Independently of the input, reveal the bits independently with common probability $`p`$ and maximize $`\Phi=\mathbb E|\mathbb E[f\mid\text{view}]|`$. For $`0\le p\le1/2`$ and $`x=p/(1-p)`$ the optimum in each of dimensions seven and eight is the maximum over the corresponding coefficient vectors in Section 1 of the entry article, evaluated as $`\sum_k a_k x^k/[2^n(1+x)^n]`$. Prediction succeeds with probability $`(1+\Phi)/2`$.

**Scope**  
The nine coefficients of B can also be obtained directly from weights $`(9,8,7,6,6,5,4,4)`$. That calculation only establishes attainment. The sorting reduction and the exhaustive envelope checks establish the upper bound. Ivanisvili and Xie already gave a five-bit counterexample at $`p=0.40`$. This result uses a different dimension and an entire interval.

[Reading copy](entries/A04/A04.pdf) · [Page map](entries/A04/EVIDENCE.md) · [Review](entries/A04/REVIEW.md) · [Reproduction](entries/A04/REPRODUCE.md)

### [CRY-01-A05 · An infinite separation from odd functions and balanced halfspaces](entries/A05/README.md)

Retain each coordinate independently with probability $`p`$, independently of the input. For every sufficiently large multiple of four $`n`$, one balanced sign beats every odd sign in erasure prediction throughout $`0<p\le1/(n^5+1)`$. Odd signs include the balanced affine thresholds. Separately, eight is the least dimension admitting a strict separation for some $`p\in(0,1/2]`$.

**Scope**  
The small interval shrinks with dimension. The two-pair finite tests and the eight-bit exhaustive proof have different roles. Earlier majority counterexamples alone do not give separation from every odd function.

[Reading copy](entries/A05/A05.pdf) · [Page map](entries/A05/EVIDENCE.md) · [Review](entries/A05/REVIEW.md) · [Reproduction](entries/A05/REPRODUCE.md)

### [CRY-01-A06 · Optimal perturbation by one opposite-sign swap of majority](entries/A06/README.md)

Assume independent fair signs and an independent mask with permutation-invariant law, including independent retention with probability $`p`$. For odd $`n`$ exchange the labels of one positive and one negative input of majority. Flipping $`u,-u`$ with $`\sum u_i=1`$ maximizes the erasure prediction bias over this entire class simultaneously for every retention probability $`0\le p\le1`$.

**Scope**  
Gopi's boundary construction and the five-dimensional counterexample of Ivanisvili and Xie precede this comparison. It concerns exactly one exchange. It does not optimize arbitrary balanced truth tables. The finite program also compares small dimensions to a larger majority.

[Reading copy](entries/A06/A06.pdf) · [Page map](entries/A06/EVIDENCE.md) · [Review](entries/A06/REVIEW.md) · [Reproduction](entries/A06/REPRODUCE.md)

### [CRY-01-A07 · Critical perturbations of Gaussian stability for majority](entries/A07/README.md)

Let $`m`$ be majority on odd $`n`$ fair signs and write $`S_f(\rho)=\mathbb E f(X)f(Y)`$ for independent coordinate pairs of correlation $`\rho`$. Let $`R`$ be the smallest Hamming fraction of edits giving $`S_f(\rho)<2\arcsin(\rho)/\pi`$. For fixed $`0<\rho<1`$, the limits of $`nR`$ for unrestricted and monotone edits respectively are $`\rho/(4\pi\sqrt{1-\rho^2})`$ and $`\rho/(8\sqrt{1-\rho^2}\arcsin\rho)`$.

**Scope**  
The limiting statements are research claims. The local calculations test the spectrum, margins and constructions at finite dimensions. They cannot establish uniformity in a moving correlation or sharpness of the separate erasure radius.

[Reading copy](entries/A07/A07.pdf) · [Page map](entries/A07/EVIDENCE.md) · [Review](entries/A07/REVIEW.md) · [Reproduction](entries/A07/REPRODUCE.md)

### [CRY-01-A08 · A conditional spectral bound for affine threshold functions](entries/A08/README.md)

For independent coordinate retention with probability $`p`$, if every balanced sign in odd dimension obeys the revised Gaussian erasure bound for $`0<p<1/2`$, every affine threshold sign $`f`$ obeys $`W_0(f)+W_1(f)\ge 2/\pi`$. Here $`W_j`$ sums squared Walsh coefficients of degree $`j`$.

**Scope**  
The singleton weight alone does not determine the full erasure curve. The finite spectral comparison is restricted to the specified classes and cannot be used as a nine-variable optimum over all balanced signs. The executable examples check 20 affine lifts and 60 erasure comparisons. The implication is proved analytically and assumes the revised conjecture.

[Reading copy](entries/A08/A08.pdf) · [Page map](entries/A08/EVIDENCE.md) · [Review](entries/A08/REVIEW.md) · [Reproduction](entries/A08/REPRODUCE.md)

### [CRY-01-A09 · Biased-seed extraction with quantum side information of arbitrary dimension](entries/A09/README.md)

For an $`n`$-bit classical $`X`$ with $`n\ge2`$ and quantum side information $`E`$ of arbitrary finite dimension, assume unsmoothed $`H_{\min}(X\mid E)\ge n-1`$ and an independent public nonzero binary seed with law $`q`$. When the optimization ranges over all finite dimensions of $`E`$, the largest trace distance of the inner product from a fair bit given the seed and side system is $`\|q\|_2/2`$.

**Scope**  
Uniform seeds give $`1/(2\sqrt{2^n-1})`$. The three-bit instance is $`1/(2\sqrt7)`$. The entropy assumption varies with dimension. Fixed entropy two for an unassisted source defines a different optimization. The upper bound holds in every finite dimension. Its optimum allows the dimension to vary and need not be attained in a prescribed dimension.

[Reading copy](entries/A09/A09.pdf) · [Page map](entries/A09/EVIDENCE.md) · [Review](entries/A09/REVIEW.md) · [Reproduction](entries/A09/REPRODUCE.md)

### [CRY-01-A10 · The constant-field conjecture in the secret-sharing appendix](entries/A10/README.md)

We reprove a consequence of Proposition 6.1 of Adams and Hyde. Let $`q`$ be prime, $`d\ge1`$ divide $`q-1`$, and $`T`$ be transcendental over $`\mathbb F_q`$. For every monic $`f\in\mathbb F_q[X]`$ of degree $`d`$, the splitting field of $`f(X)-T`$ over $`\mathbb F_q(T)`$ has constant field $`\mathbb F_q`$.

**Scope**  
This deduction uses Adams and Hyde, Proposition 6.1, and Micheli, Propositions 3.1 and 3.3. The weighted bound applies to sufficiently large primes at fixed degree. We claim no priority.

[Reading copy](entries/A10/A10.pdf) · [Page map](entries/A10/EVIDENCE.md) · [Review](entries/A10/REVIEW.md) · [Reproduction](entries/A10/REPRODUCE.md)

## [Secret-key rates, source models and quantum side information](guide/R.md)

### [CRY-01-R01 · One-way key thresholds for four-letter and Latin-square sources](entries/R01/README.md)

For the Latin-square source the one-way rate in either direction is positive exactly at $`x<1/3`$. Simulation of the legitimate marginal channel from Eve's marginal channel is possible exactly at $`x\ge1/2`$. For four letters $`x=8a`$, giving $`1/24`$ and $`1/16`$.

**Scope**  
For four letters the interval $`1/24\le a<\sqrt2/8`$ has zero one-way rate but positive two-way rate using the external two-symbol witness in Appendix H of Pauwels, Gisin and Renner. Simulation requires more noise than vanishing one-way rate.

[Reading copy](entries/R01/R01.pdf) · [Page map](entries/R01/EVIDENCE.md) · [Review](entries/R01/REVIEW.md) · [Reproduction](entries/R01/REPRODUCE.md)

### [CRY-01-R02 · Closed form for intrinsic information of Latin-square sources](entries/R02/README.md)

For order $`q`$ put $`t=x/(1+x)`$. Intrinsic information in bits equals $`(1-t)\log_2(q)/2+f(t)`$, where $`f(t)=1-h_2(t)`$ for $`t\le1/2`$ and zero thereafter.

**Scope**  
For four letters at $`x\ge1`$ the answer is $`1/[2(1+x)]`$. This is a key-rate upper bound. Its strict positivity cannot decide distillability.

[Reading copy](entries/R02/R02.pdf) · [Page map](entries/R02/EVIDENCE.md) · [Review](entries/R02/REVIEW.md) · [Reproduction](entries/R02/REPRODUCE.md)

### [CRY-01-R03 · A covariance criterion for positive two-way key rates](entries/R03/README.md)

A finite memoryless classical source has positive two-way rate exactly when some finite power has a positive-mass rectangle and local signs $`h,k`$ with $`\small 4\operatorname{Cov}(h,k)>\operatorname{Var}(\mathbb E[h+k\mid Z])`$ after conditioning. Allowing nonnegative acceptance weights and real scores gives the same existence test.

**Scope**  
The blocklength is existential. A finite negative search cannot decide zero rate in general. For a fixed rational rectangle the real-score test is a rational symmetric-matrix sign test.

[Reading copy](entries/R03/R03.pdf) · [Page map](entries/R03/EVIDENCE.md) · [Review](entries/R03/REVIEW.md) · [Reproduction](entries/R03/REPRODUCE.md)

### [CRY-01-R04 · Reducing the high-noise zero-rate question to a uniform 14-cell source](entries/R04/README.md)

Write $`S_q(x)`$ for the unrestricted two-way rate. For $`0\le x\le y`$, $`(1+y)S_q(y)\le(1+x)S_q(x)`$. In the four-letter model zero rate for every $`x\ge\sqrt2`$ is equivalent to zero rate on a single uniform fourteen-cell source.

**Scope**  
The reduction preserves the quantifier over all finite blocklengths. Monotonicity gives an initial interval of positivity. It does not by itself decide membership at a boundary or the uniform source's rate.

[Reading copy](entries/R04/R04.pdf) · [Page map](entries/R04/EVIDENCE.md) · [Review](entries/R04/REVIEW.md) · [Reproduction](entries/R04/REPRODUCE.md)

### [CRY-01-R05 · Minimum size of a positive-rate witness at high noise](entries/R05/README.md)

For the uniform fourteen-cell critical source consider a witness with disjoint deterministic lists on one side and nonnegative filters on the other. We exclude such witnesses at one and two copies, and at arbitrary length when the two lists on the specified side contain at most five words in total.

**Scope**  
Both deterministic sides of a prospective witness must use at least six words and at least three copies under these exclusions. Neither a three-copy witness nor the same five-word exclusion for every weighted presentation follows. The case enumeration is included with its orbit data and verification code.

[Reading copy](entries/R05/R05.pdf) · [Page map](entries/R05/EVIDENCE.md) · [Review](entries/R05/REVIEW.md) · [Reproduction](entries/R05/REPRODUCE.md)

### [CRY-01-R06 · Further exclusions using codewords, weights and small supports](entries/R06/README.md)

For the four-letter source and a one-copy binary filter with disjoint deterministic lists on one side and arbitrary nonnegative weights on the other, the critical cross weight is $`x=\sqrt2`$. Additional restricted tests concern small codebooks, three-copy linear cosets and identical equally weighted six-word sets on both sides at lengths two and three.

**Scope**  
The enumeration excludes positive quadratic directions at the tested rectangles with equal weights on a common set of six words. Nonpositive curvature there leaves finite-amplitude overlapping witnesses undecided. Unequal weights, different supports and unbounded codebooks remain outside that enumeration. No unrestricted zero-rate inference follows.

[Reading copy](entries/R06/R06.pdf) · [Page map](entries/R06/EVIDENCE.md) · [Review](entries/R06/REVIEW.md) · [Reproduction](entries/R06/REPRODUCE.md)

### [CRY-01-R07 · Computability of the critical noise for a fixed number of words](entries/R07/README.md)

For the four-letter XOR source and nonnegative local filter weights, fix $`m\ge2`$ and bound the number of distinct words used on a specified side across its two logical filters by $`m`$. The restricted positivity set is $`[0,\xi_m)`$, with a computable threshold, real algebraic when finite. In particular $`\xi_2=\xi_3=\sqrt2`$.

**Scope**  
The finite reduction is needed before elimination. The unrestricted endpoint is $`\sup_m\xi_m`$, since any finite witness uses finitely many words. Computability or algebraicity of the supremum does not follow.

[Reading copy](entries/R07/R07.pdf) · [Page map](entries/R07/EVIDENCE.md) · [Review](entries/R07/REVIEW.md) · [Reproduction](entries/R07/REPRODUCE.md)

### [CRY-01-R08 · Information revealed by a public interactive transcript](entries/R08/README.md)

Merge the two light symbols of one party to form $`U=u(X)`$ and retain both heavy labels. Among protocols with $`I(X^n;F\mid U^n)=o(n)`$ for public transcript $`F`$, the four-letter rate is positive exactly at $`a<1/8`$.

**Scope**  
The complete letters may be reused at extraction. The restriction applies to public discussion. The interval $`1/8\le a<\sqrt2/8`$ admits an unrestricted positive-rate witness.

[Reading copy](entries/R08/R08.pdf) · [Page map](entries/R08/EVIDENCE.md) · [Review](entries/R08/REVIEW.md) · [Reproduction](entries/R08/REPRODUCE.md)

### [CRY-01-R09 · Two-way simulation for partitions and finite group quotients](entries/R09/README.md)

For class-preserving local partitions of a Latin-square source the intrinsic information is $`f(t)+(1-t)C/2`$, with $`t=x/(1+x)`$ and $`f(t)=1-h_2(t)`$ up to one half and zero above it. Here $`C`$ is the lower convex envelope at the uniform label law of the sum of the light- and heavy-block mutual informations as functions of the posterior label law.

**Scope**  
The convex optimization applies to arbitrary class-preserving partitions. The stronger equivalence of secret-key rates uses the group structure. It leaves the quotient's numerical two-way rate to be determined.

[Reading copy](entries/R09/R09.pdf) · [Page map](entries/R09/EVIDENCE.md) · [Review](entries/R09/REVIEW.md) · [Reproduction](entries/R09/REPRODUCE.md)

### [CRY-01-R10 · Coherent quantum lifts of four-letter sources and local dimension reduction](entries/R10/README.md)

For the specified coherent lift of the four-letter distribution, write $`v=x/\sqrt2`$. The state is entangled for every finite $`v\ge0`$ and has positive partial transpose exactly when $`v\ge1`$. For $`v\ge1`$, projecting either party onto the orthogonal complement of any complex line contained entirely in one class yields a separable operator.

**Scope**  
The projection removes one complex line lying entirely within either class on one side. Lines mixing the two classes are outside the result. The quantum statement gives no classical zero-key conclusion. Both matching vectors have squared norm three. The mixture uses their unnormalized outer products.

[Reading copy](entries/R10/R10.pdf) · [Page map](entries/R10/EVIDENCE.md) · [Review](entries/R10/REVIEW.md) · [Reproduction](entries/R10/REPRODUCE.md)

### [CRY-01-R11 · A pairwise criterion for multiletter sources with quantum side information](entries/R11/README.md)

Let $`P`$ be a finite joint law with $`P_{ii}>0`$ for every $`i`$. Suppose Eve receives pure correct states with Gram matrix $`G`$ and distinct orthogonal error flags also orthogonal to the correct states. Assume the probability matrix can be symmetrized by positive diagonal scaling and phases of the correct vectors can be chosen so that $`G_{ij}=\prod_{S:\,|S\cap\{i,j\}|=1}c_S`$ for distinct $`i,j`$, with one factor $`c_S\in(0,1]`$ per cut. An empty product is one. Positive rate is equivalent to a pair with $`|G_{ij}|^2>\sqrt{P_{ij}P_{ji}/(P_{ii}P_{jj})}`$.

**Scope**  
The stated structural hypotheses suffice for the converse. We assume positive diagonal masses for the tested letters and do not claim necessity of each condition. The external zero-rate criterion and its application here have distinct scopes. An arbitrary Gram matrix need not have a cut representation.

[Reading copy](entries/R11/R11.pdf) · [Page map](entries/R11/EVIDENCE.md) · [Review](entries/R11/REVIEW.md) · [Reproduction](entries/R11/REPRODUCE.md)

### [CRY-01-R12 · A directed-cycle criterion for asymmetric flags](entries/R12/README.md)

On matches Eve sees one common flag and on errors the ordered pair. With positive diagonal masses $`d_i`$, absence of a directed cycle with $`\prod P_{ij}<\prod d_i`$ characterizes zero intrinsic information and separability of the corresponding coherent state. A violating cycle of length two or three suffices for positive key.

**Scope**  
On at most three symbols the short cycles exhaust simple cycles. On four cyclic labels take weights $`1,1/2,4,4`$ by displacement. All short tests pass and the forward four-cycle has product $`1/16`$. The longer-cycle positive-key question is left open. The equivalence uses one common matching flag and distinct ordered error flags. Other disclosures need a separate analysis.

[Reading copy](entries/R12/R12.pdf) · [Page map](entries/R12/EVIDENCE.md) · [Review](entries/R12/REVIEW.md) · [Reproduction](entries/R12/REPRODUCE.md)

### [CRY-01-R13 · Critical zero-rate certificates and a five-symbol obstruction](entries/R13/README.md)

For a pairwise critical source with positive diagonal and mutually orthogonal error flags perpendicular to the span of all matching states, the auxiliary zero-rate certificate exists exactly when the nonzero-overlap components are cliques, their directed triangle products balance, and nonnegative subset weights satisfy the singleton, pair and triple moment equations in each component. Four-letter restrictions may all pass even when the full five-letter source fails.

**Scope**  
The five-letter source and every positive finite tensor power of it fail this certificate test. Each four-letter restriction has a certificate, which also tensors on that restriction. It does not establish positive distillable key for the five-letter example. The error flags must be mutually orthogonal and perpendicular to every matching state. Pairwise orthogonality alone leaves the model underspecified.

[Reading copy](entries/R13/R13.pdf) · [Page map](entries/R13/EVIDENCE.md) · [Review](entries/R13/REVIEW.md) · [Reproduction](entries/R13/REPRODUCE.md)

## [Local state discrimination and simultaneous guesses](guide/L.md)

### [CRY-01-L01 · Binary local simultaneous state discrimination for any number of players](entries/L01/README.md)

For any finite number of players with finite classical questions and any joint prior including a hidden bit, the maximum probability that everyone guesses that bit is the same with classical, entangled and nonsignalling resources independent of the source.

**Scope**  
Candidate answer to the arbitrary-player question in Section 1.2 of the cited work. For each fixed answer the players' threshold intervals are nested. The two unanimous outcomes are disjoint. The argument requires one common binary target and classical questions.

[Reading copy](entries/L01/L01.pdf) · [Page map](entries/L01/EVIDENCE.md) · [Review](entries/L01/REVIEW.md) · [Reproduction](entries/L01/REPRODUCE.md)

### [CRY-01-L02 · Optimal certificates and robustness for binary simultaneous guessing](entries/L02/README.md)

For finite classical questions and one common binary label, an optimal simultaneous guessing strategy and a matching upper certificate can be obtained by a weighted bipartite cut.

**Scope**  
The local marginal perturbation problem uses its own linear constraints, with averaging over orbits of joint linear-program variables when the constraints and prior are invariant. General multi-label conflict graphs need not be bipartite.

[Reading copy](entries/L02/L02.pdf) · [Page map](entries/L02/EVIDENCE.md) · [Review](entries/L02/REVIEW.md) · [Reproduction](entries/L02/REPRODUCE.md)

### [CRY-01-L03 · Simultaneous parity guessing for arbitrary player and copy counts](entries/L03/README.md)

Let $`S_i`$ be independent fair bits and player $`j`$ see $`S_i+N_{ji}`$ modulo two. Put $`N_i=(N_{ji})_j`$ and take all sums over $`\mathbb F_2`$. The entire noise array is independent of the secrets but may be correlated. For the single target $`\sum_i S_i`$ the optimum is $`\max(1/2,\|\mathcal L(\sum_i N_i)\|_\infty)`$.

**Scope**  
For two players with independent flips of probability $`1/10`$, use $`\max(1/2,(1+(4/5)^n)^2/4)`$. The first exact half is at four copies. Guessing every individual bit is a different payoff.

[Reading copy](entries/L03/L03.pdf) · [Page map](entries/L03/EVIDENCE.md) · [Review](entries/L03/REVIEW.md) · [Reproduction](entries/L03/REPRODUCE.md)

### [CRY-01-L04 · Finite cutoffs under general classical noise](entries/L04/README.md)

For a finite observation alphabet, use vertices $`(j,x)`$ indexed by player $`j`$ and local observation $`x`$. Join vertices appearing together in each positive-probability tuple. Let $`C`$ be the common component and $`S`$ the hidden sign. For at least two players assume each local observation in each component permits both signs. For all sufficiently large $`n`$ with independent and identically distributed copies, the common parity success is $`(1+(\mathbb E|\mathbb E[S\mid C]|)^n)/2`$.

**Scope**  
Under the stated support assumptions the eventual success equals one half exactly when $`\mathbb E[S\mid C]=0`$ almost surely. Indeed $`\mathbb E|\mathbb E[S\mid C]|`$ vanishes exactly then. If both players observe the same fair bit independent of the fair target, there are two components and the success is one half for every length. Deterministic components can instead be handled by conditioning on their locations.

[Reading copy](entries/L04/L04.pdf) · [Page map](entries/L04/EVIDENCE.md) · [Review](entries/L04/REVIEW.md) · [Reproduction](entries/L04/REPRODUCE.md)

### [CRY-01-L05 · Finite cutoffs for noncommuting or entangled quantum inputs](entries/L05/README.md)

For two players receiving independent copies of a fair binary source with conditional joint states positive definite on the entire finite local tensor product, collective local measurements and independent shared entanglement eventually give simultaneous parity success exactly $`1/2`$. Write $`\lambda`$ for the smaller joint minimum eigenvalue. It suffices that $`(1-\lambda/4)^n\le\sqrt2-1`$.

**Scope**  
Full-rank marginals alone do not imply the required joint support. The constant strategy uses the fair prior and only one parity bit.

[Reading copy](entries/L05/L05.pdf) · [Page map](entries/L05/EVIDENCE.md) · [Review](entries/L05/REVIEW.md) · [Reproduction](entries/L05/REPRODUCE.md)

## [Hidden ports and finite verification games](guide/H.md)

### [CRY-01-H01 · Optimal finite interaction for families of hidden anomaly sets](entries/H01/README.md)

A positive instance forces all ports in one member of a finite nonempty family of nonempty sets to return one. The null ports are independent with success probabilities $`0<q_i<1`$. With one prover, perfect completeness and exact honest full-view simulation, the minimum worst-case null acceptance at $`v`$ queries is the maximum of the survival game values over the maximal members. A simulator with an exponential tail attains this value. The infimum over protocols with finite deterministic simulation caps is the same. The cap may grow as the target accuracy increases.

**Scope**  
Timing, port identities and private queries are hidden unless explicitly communicated. The infimum ranges over all finite caps, which may increase with the required accuracy. Several maximal members can still permit attainment. For $`\{1,2\}`$ and $`\{1,3\}`$ at common $`q`$, querying port one $`v`$ times and accepting only all ones gives a constant honest view and null acceptance $`q^v`$. This is optimal by the likelihood of the all-ones path, and simulation needs no calls. The bounded-simulation infimum ranges over all finite caps. A single prescribed cap can give a different value.

[Reading copy](entries/H01/H01.pdf) · [Page map](entries/H01/EVIDENCE.md) · [Review](entries/H01/REVIEW.md) · [Reproduction](entries/H01/REPRODUCE.md)

### [CRY-01-H02 · Exact asymptotics and computable constants for hidden chains](entries/H02/README.md)

For a fixed finite nonempty family of nonempty forced-one sets and fixed independent background probabilities $`0<q_i<1`$, the hidden-chain survival optimum has the asymptotic form $`C v^D\rho^v(1+o(1))`$. The base is $`\rho=\max_S\min_{i\in S}q_i`$. Among 368 specified three-port games, mixtures of stationary policies attain the optimum leading coefficient in 367. In the exceptional game a change on the final query suffices.

**Scope**  
The rational-coefficient and finite-computability conclusions concern rational backgrounds in this model. A finite description at each fixed prior does not give one finite payoff matrix valid simultaneously for all priors. C061 covers 236 of the 368 specified three-port games. A separate calculation here covers all 368, including the other 132. No classification over all background parameters follows.

[Reading copy](entries/H02/H02.pdf) · [Page map](entries/H02/EVIDENCE.md) · [Review](entries/H02/REVIEW.md) · [Reproduction](entries/H02/REPRODUCE.md)

### [CRY-01-H03 · Hit counts and fractional covers of hidden sets](entries/H03/README.md)

For a common background probability $`0\le q<1`$ and $`0<s<1`$, let $`t(s)`$ be the least null audit budget such that each fixed member is missed with probability at most $`s`$. With isolated holders, shared coins and exact simulation the minimum sum $`N`$ of the two caps for error at most $`s`$ satisfies $`t(s)\le N\le2(t(s)+1)`$ and has order $`\tau_f/(1-q)`$ at fixed error. Here $`\tau_f`$ is minimum fractional hitting weight.

**Scope**  
The cap formula concerns a single informed prover. One prover knows the entire member and sees only ordered messages, with the calls and their timing private. For $`0<q<1`$ and $`\tau\ge2`$, the minimum simulator cap achieving some worst-case null acceptance strictly below one is $`\lceil\tau/2\rceil`$. At $`\tau=1`$ it is zero. For two singleton alternatives with $`q=1/2`$, simulator cap one forces worst-case null acceptance at least $`1/2`$. Splitting the simulator law according to its query and applying weighted Cauchy--Schwarz yields this bound in the supporting paper. For a separate comparison, take three singleton alternatives at background probability one half. Strict soundness requires a simulator cap of two calls in the informed model. Isolation allows a simulator cap of one with worst null acceptance eleven twelfths. The budget is the minimum sum of caps at specified error. The separate strict comparison uses three singleton alternatives and counts simulator calls.

[Reading copy](entries/H03/H03.pdf) · [Page map](entries/H03/EVIDENCE.md) · [Review](entries/H03/REVIEW.md) · [Reproduction](entries/H03/REPRODUCE.md)

### [CRY-01-H04 · Adaptive lists for one hidden anomaly position](entries/H04/README.md)

For $`1\le d\le m`$ and $`0<q<1`$, one port among $`m`$ always answers one. All other ports answer independent Bernoulli $`q`$ bits. With at most $`T`$ adaptive queries and a list of size $`d`$, the maximum prior hit probability is $`\sum_{j=1}^m\pi_{(j)}\Pr(Z\ge j-d)`$, with descending prior masses and $`Z`$ binomial with parameters $`T,1-q`$.

**Scope**  
For a message reporting the sole exceptional index, the optimal simulation distance is one minus the value at $`d=1`$. This equality concerns that first message. Additional messages can carry further distinguishing information.

[Reading copy](entries/H04/H04.pdf) · [Page map](entries/H04/EVIDENCE.md) · [Review](entries/H04/REVIEW.md) · [Reproduction](entries/H04/REPRODUCE.md)

### [CRY-01-H05 · Exact simulation of full views from finite statistical experiments](entries/H05/README.md)

Consider exact sequential simulation of target laws $`P_i`$ from independent draws of one of finitely many finite-alphabet laws $`Q_i`$. Equal input laws must have equal targets. Merge them first. For targets on a standard Borel space, only ordered pairs with input support inclusion enter the absolute continuity, relative entropy and likelihood moment tests for almost sure, integrable and exponentially integrable stopping times. The last test asks for some positive exponential moment, with no prescribed rate. A deterministic cap also requires uniform domination and a nonzero common submeasure for each observable letter.

**Scope**  
The four resource classes are ordered. The constructive proof assumes free independent randomness and arbitrary output kernels. Identical supports alone do not guarantee a deterministic cap.

[Reading copy](entries/H05/H05.pdf) · [Page map](entries/H05/EVIDENCE.md) · [Review](entries/H05/REVIEW.md) · [Reproduction](entries/H05/REPRODUCE.md)

### [CRY-01-H06 · Layered sets, local balance and adaptive recursion](entries/H06/README.md)

For a forced-one family ordered by inclusion, assume all minimal members are on level one and every cover joins consecutive levels. Assume that members at the same level have equal size. With a common port parameter, local balance then permits an exact scalar survival recursion. This covers a single maximal member with regular layers and extends to a prefix-dependent recursion for asymmetric families. The one-step retention probability from level $`j`$ to a random child is $`n_{j-1}/n_j`$ for an individual port, where $`n_j`$ is the common member size.

**Scope**  
Local balance suffices for the displayed formula. Without it, a different scalar recursion can still exist. For a five-port root with children $`\{1,2\}`$, $`\{1,3\}`$ and $`\{4,5\}`$ the retention probabilities at ports one and four sum to one and cannot both equal $`2/5`$. Uniformly choosing between these two ports nevertheless gives survival probability $`1/2`$ conditional on a zero at the root, as proved in the accompanying chain analysis. The scalar balance hypothesis includes equal cardinalities within each level. Equal port marginals alone do not give this condition.

[Reading copy](entries/H06/H06.pdf) · [Page map](entries/H06/EVIDENCE.md) · [Review](entries/H06/REVIEW.md) · [Reproduction](entries/H06/REPRODUCE.md)
