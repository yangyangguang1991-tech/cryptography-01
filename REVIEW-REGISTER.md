# Scope and proof record

[Entry guide](README.md) · [Exact examples](EXAMPLES.json) · [Full mathematical notes](CHECKS.md) · [Computation register](AUDIT.md) · [Prior work](PRIOR-WORK.md)

Each of the 118 entries has a specific test of the argument or its boundary conditions. The paper links give the complete texts, and the source notes locate individual proof steps. These are AI-assisted editorial checks. They do not establish historical priority or replace independent peer review.

## Q · Quantum guessing, encryption and moment bounds

### [CRY-01-Q01 · A physical counterexample to the universal anticommuting encryption bound](entries/Q01/README.md)

The constant score alone crosses the benchmark strictly only above 256 keys. Combining the finite witnesses with Botteron's Theorem 4.1 gives $`77\le K_*\le179`$. This comparison is specific to the cited version.

A score of $`17/32`$ ties at 256 and first wins at 257. The smaller starting point combines separate constructions for 179, 180–181, 182 and the remaining counts. It is a sufficient starting point.

A direct sum puts the two receiver menus into one reflection family. The constant score ties the benchmark at 256 keys. The finite corrections and other resources cover different intervals, so coverage from 179 does not establish minimality.

[Paper](entries/Q01/Q01.pdf) · [Proof locations](entries/Q01/REVIEW.md) · [References](entries/Q01/REFERENCES.md) · [Execution details](entries/Q01/CHECKS.json)

### [CRY-01-Q02 · Unrestricted physical success probabilities for finitely many keys](entries/Q02/README.md)

In the noiseless case squaring the nonnegative sides gives $`(K-2)^2\le4K`$, whose largest integral solution is seven. The separate certificates in this entry stop at 70. Botteron's degree-five argument continues through 76.

The noiseless comparison with Conway covers keys 2 through 7. The larger range is supported by the attached finite identities. Failure of one relaxation at 71 gives no physical strategy.

Conway's noiseless sign test covers two through seven keys. Its failure at eight is a boundary of that argument. For the fourth level, integer square roots at 49 and 64 require a non-strict equality branch. A gap in the relaxation does not give a physical strategy.

[Paper](entries/Q02/Q02.pdf) · [Proof locations](entries/Q02/REVIEW.md) · [References](entries/Q02/REFERENCES.md) · [Execution details](entries/Q02/CHECKS.json)

### [CRY-01-Q03 · Exact thresholds for moment relaxations at levels two through four](entries/Q03/README.md)

The exact comparison at 17 distinguishes strict error from rounded agreement. A feasible functional beyond a cutoff excludes a certificate of that length. Physical equality can still hold by a longer certificate.

The 100-key tail extension uses raw100.json with score 0.55414. The spectral separation uses a distinct witness of score 0.55414587. Both cases require a separate feasibility check.

The extension starts from the local tail table at 100 keys and another table at 177. Aligning words before comparing the 100-key inputs distinguishes 3,098 of 3,099 rational coordinates. The larger spectral score is irrelevant to feasibility of these particular extensions.

[Paper](entries/Q03/Q03.pdf) · [Proof locations](entries/Q03/REVIEW.md) · [References](entries/Q03/REFERENCES.md) · [Execution details](entries/Q03/CHECKS.json)

### [CRY-01-Q04 · Structure of optimal strategies and robust recovery](entries/Q04/README.md)

The estimates for a general Choi state and for the stated isometry use different powers of the deficit. Converting either estimate into a worst-input norm would require additional control.

The two reserve directions have different dimensions, 23 and 61. S019 checks both at every count with the stronger subtraction restricted to 70. D003 and D004 concern the separate identities.

A receiver word must be reversed when transferred through the other party. Positive completion and filtering restore the reference marginal after projection. The distance estimate is for the normalized Choi state, with the pure-target exponent handled separately.

[Paper](entries/Q04/Q04.pdf) · [Proof locations](entries/Q04/REVIEW.md) · [References](entries/Q04/REFERENCES.md) · [Execution details](entries/Q04/CHECKS.json)

### [CRY-01-Q05 · Limiting values in general dimension and finite priors](entries/Q05/README.md)

A posterior bound requires a fair bit and the prescribed conditional state at each supported flag and key. The splitter receives only that ciphertext and flag. The strict limiting estimate $`0.5437938734`$ from Botteron improves the local $`0.543857349`$ limit estimate. The independent finite bound keeps its intercept $`0.543858479`$.

For a flag known before splitting, the plaintext must be fair at each supported key and flag. Given key, plaintext and flag, the conditional ciphertext must equal the prescribed state with no extra correlated input. The five-key construction reaches one under fairness alone.

A conditional ciphertext can disclose information even when the averaged state and the conditional signs pass their tests. Conditioning on a flag must preserve the specified state for every supported key and sign. The sharper asymptotic constant applies to a uniform prior.

[Paper](entries/Q05/Q05.pdf) · [Proof locations](entries/Q05/REVIEW.md) · [References](entries/Q05/REFERENCES.md) · [Execution details](entries/Q05/CHECKS.json)

### [CRY-01-Q06 · Infinite-key limits of the second and third relaxations](entries/Q06/README.md)

The displayed outward enclosures have widths $`5.85\cdot10^{-10}`$ and $`3.29\cdot10^{-13}`$. These bound limiting relaxations at two fixed levels. Interchanging level and key limits would require a separate uniform argument.

Check both directions of the limiting comparison. Taking a feasible subsequential limit is insufficient for the reverse implication.

First hold the level fixed. A subsequence gives limiting blocks, while inclusion and exclusion by shared labels recover finite Gram matrices in the other direction. Outward rounding is needed at both ends of each interval. The physical limit remains a separate question.

[Paper](entries/Q06/Q06.pdf) · [Proof locations](entries/Q06/REVIEW.md) · [References](entries/Q06/REFERENCES.md) · [Execution details](entries/Q06/CHECKS.json)

### [CRY-01-Q07 · Exclusion and modification of a fixed resource at 179 keys](entries/Q07/README.md)

The 40,000 comparisons concern the excluded state. The other integer score belongs to a different construction and supplies an attainable lower bound. The two checks have separate inputs.

The old-state exclusion uses the independent coefficient grid with 40,000 comparisons. The new-state score uses a different input and a separate integer comparison with the benchmark.

The 40,000 integer comparisons cover the old resource on the indicated box. The extremal Bernstein index is $`(4,4,2,3)`$. For the replacement resource the sign of the mixed term determines the direction of rounding. Its moment calculation needs its own certificate.

[Paper](entries/Q07/Q07.pdf) · [Proof locations](entries/Q07/REVIEW.md) · [References](entries/Q07/REFERENCES.md) · [Execution details](entries/Q07/CHECKS.json)

### [CRY-01-Q08 · Separating formal moments from physical values at 100 keys](entries/Q08/README.md)

Twelve partition tails in two parities account for the 24 vertex sectors. Replacing slot 11 by slot 10 leaves the ranks and dimension total unchanged but loses the negative sector of shape $`(2,1)`$. The coverage test rejects that copy before the positivity calculation.

The finite moment and physical estimates are one-sided. The strict numerical gap follows after subtraction on a common integer scale.

The archive contains 53 blocks for 52 inequivalent tests, including an extra block of order 29. The separation needs the spectral point at score 0.55414587. The tail point at 0.55414 cannot be substituted into that comparison.

[Paper](entries/Q08/Q08.pdf) · [Proof locations](entries/Q08/REVIEW.md) · [References](entries/Q08/REFERENCES.md) · [Execution details](entries/Q08/CHECKS.json)

### [CRY-01-Q09 · Arbitrary-rank Clifford directions on one side](entries/Q09/README.md)

The block decomposition must work simultaneously for every key. In the weighted version the active keys in a block have equal weights. An approximation by full-rank blocks can give only a supremum without a compactness argument.

Constant responses attain the bound on a chosen referee eigenstate. For a fair input they are constant within each sector of the copied measurement record.

The same decomposition must serve all measurements within a block. Rank-one covariance gives commuting measurements. If directions must span, coalescing them can certify a supremum without attainment. The weighted argument retains equal weights on nonscalar labels in each block.

[Paper](entries/Q09/Q09.pdf) · [Proof locations](entries/Q09/REVIEW.md) · [References](entries/Q09/REFERENCES.md) · [Execution details](entries/Q09/CHECKS.json)

### [CRY-01-Q10 · Asymptotically optimal bounds with a dimension constraint on one side](entries/Q10/README.md)

Every readable flag contributes to the dimension budget. Vanishing optimal advantage does not require each strategy to have zero signed bias.

With total dimension one there is no input-dependent record. The optimal joint success is $`1/2`$ and the bias is zero. For eventual dimension at least two the copied sign supplies the lower bound. The free-state game has a different scalar case.

A scalar receiver in the fair game has success one half. The asymptotic comparison requires dimension at least two eventually, even along subsequences. The relative error combines a chain-rule term and a dimension term.

[Paper](entries/Q10/Q10.pdf) · [Proof locations](entries/Q10/REVIEW.md) · [References](entries/Q10/REFERENCES.md) · [Execution details](entries/Q10/CHECKS.json)

### [CRY-01-Q11 · Schmidt number, fixed local dimensions and a three-dimensional receiver](entries/Q11/README.md)

Both local systems in the qutrit comparison have dimension at most three. The large-key estimate uses $`15\le2\sqrt K`$ from 57 onwards. The finite certificates cover the remaining key counts.

The bipartition groups both receivers together. The realified support used in the norm argument has twice the complex dimension.

The overlap budget $`3d/2`$ is weaker at dimension one, equal to the preceding budget at two and stronger above two. Realification doubles the rank. The bound for a pair of three-dimensional spaces also uses separate certificates below 57 keys.

[Paper](entries/Q11/Q11.pdf) · [Proof locations](entries/Q11/REVIEW.md) · [References](entries/Q11/REFERENCES.md) · [Execution details](entries/Q11/CHECKS.json)

### [CRY-01-Q12 · Finite optimization for arbitrary sign graphs on one side](entries/Q12/README.md)

The graph records one receiver's signs. Sorting Clifford monomials bounds the algebra dimension by $`2^K`$, and the decomposition at the other receiver uses one common marginal. Zero-weight labels can be discarded.

The extra Clifford factors cancel the commutation sign across parties and restore the prescribed signs within the restricted menu. Routing the block label requires unrestricted output space.

Two added sign systems cancel their commutation phases. Purifying a single state realizes the decompositions simultaneously, and broadcasting the block label uses unrestricted output dimension. Within-part weights remain equal even for a graph with one part.

[Paper](entries/Q12/Q12.pdf) · [Proof locations](entries/Q12/REVIEW.md) · [References](entries/Q12/REFERENCES.md) · [Execution details](entries/Q12/CHECKS.json)

### [CRY-01-Q13 · Local bipartite graphs, grouping and tree constructions](entries/Q13/README.md)

Bipartiteness is required separately on each open neighborhood. A two-coloring of the entire graph is a stronger assumption. The finite graph examples illustrate the neighborhood argument.

A color class consists of commuting receiver reflections. After tensoring with the corresponding referee generators the terms anticommute. The empty graph suffices for attainment over the class.

The receiver reflections commute inside a color class. Only after multiplying by the referee generators do the summands anticommute. Isolated vertices require their own squared weights. The empty graph witnesses attainment over the graph class.

[Paper](entries/Q13/Q13.pdf) · [Proof locations](entries/Q13/REVIEW.md) · [References](entries/Q13/REFERENCES.md) · [Execution details](entries/Q13/CHECKS.json)

### [CRY-01-Q14 · Nonuniform keys and collision parameters](entries/Q14/README.md)

At a supported flag the sign is conditionally uniform and the ciphertext law is unchanged given the key and sign. No other correlated input is supplied. Failure of the posterior criterion gives a relaxation gap only.

Conditional fairness, the original conditional ciphertext and absence of additional correlated inputs justify averaging the finite-prior upper bound. Test the first-level equality condition separately for each supported posterior.

Conditioning can destroy the equality criterion. Give one key half the mass and distribute the rest equally over 257 keys. The full sum is at most $`3/2`$, while the tail posterior alone gives $`257/(1+\sqrt{257})>2`$.

[Paper](entries/Q14/Q14.pdf) · [Proof locations](entries/Q14/REVIEW.md) · [References](entries/Q14/REFERENCES.md) · [Execution details](entries/Q14/CHECKS.json)

### [CRY-01-Q15 · Signed prediction regions for a single receiver](entries/Q15/README.md)

At Schmidt-number budget two a free marginal permits a single qubit. Fixing the marginal can require a flag. The four-generator obstruction does not apply to three Pauli tests. The phase average gives the further necessary bound $`3r/2`$.

A single plane suffices for a free referee. Mixing a full plane decomposition restores the uniform marginal at fixed Schmidt number. A qubit alone cannot realize the four-generator example with three perfect biases.

Mixing the two chiral sectors restores the maximally mixed reference marginal. In the four-generator example with three unit biases, eight independent monomials obstruct a single-qubit implementation. Removing the plane label would change the construction.

[Paper](entries/Q15/Q15.pdf) · [Proof locations](entries/Q15/REVIEW.md) · [References](entries/Q15/REFERENCES.md) · [Execution details](entries/Q15/CHECKS.json)

### [CRY-01-Q16 · Bessel inequalities and graph relaxations for two qubits](entries/Q16/README.md)

The maximum physical sum is three. The fully mixed state can give zero. Measuring the normalized sum before distribution and copying its classical sign into two output qubits attains the fair-ciphertext benchmark. The reduced graph figure $`81/25`$ is an upper certificate.

The physical sum, the graph bound with an equality construction and the second graph estimate answer separate optimization questions.

A primal and a dual matrix of ranks 27 and 18 with zero pairing certify the 45-vertex value. A feasible improvement of the reduced graph bound prevents inferring optimality of the rounded value. The correlation sum and the overlap bound have different normalizations.

[Paper](entries/Q16/Q16.pdf) · [Proof locations](entries/Q16/REVIEW.md) · [References](entries/Q16/REFERENCES.md) · [Execution details](entries/Q16/CHECKS.json)

### [CRY-01-Q17 · Partial transpose and entanglement needed for violations](entries/Q17/README.md)

The fourth-power vector inequality is independent of the prior. Uniformity enters in passing to the joint-score expression. The three-qubit example has negative partial transposes on both marginal cuts at a key count where no advantage is possible.

The weighted input bound is $`2rd+2d_2`$. In the dimension argument Jensen's coefficient is below one at seven. The remaining small key counts require finite estimates.

Partial transposition reverses one receiver product and cancels the mixed terms. Either positive-partial-transpose marginal suffices because each individual success effect bounds joint success from above. The entanglement estimate allows correlations between copies.

[Paper](entries/Q17/Q17.pdf) · [Proof locations](entries/Q17/REVIEW.md) · [References](entries/Q17/REFERENCES.md) · [Execution details](entries/Q17/CHECKS.json)

### [CRY-01-Q18 · Exact scope of the quadratic comparison](entries/Q18/README.md)

The adjacent-layer squared norm is $`(K-s)(s+1)`$. A sign change of the comparison term between ten and twelve keys invalidates the intermediate estimate. A physical score requires an independent calculation.

The contraction replacement error must be deducted before declaring strictness. The available numerical margin dominates the stated loss.

A constant answer on one side witnesses the converse for the square comparison. A negative remainder for the conjugate family diagnoses that comparison alone. The physical score must be evaluated separately.

[Paper](entries/Q18/Q18.pdf) · [Proof locations](entries/Q18/REVIEW.md) · [References](entries/Q18/REFERENCES.md) · [Execution details](entries/Q18/CHECKS.json)

### [CRY-01-Q19 · Several receivers and the nonsignalling relaxation](entries/Q19/README.md)

The joint law is constructed on every question tuple. Matching the necessary subset inequalities in this assemblage model gives no local quantum implementation. The single-receiver characterization in the shared paper is for budget two.

The largest-coordinate constraint uses different receivers. Repeated questions in the attaining strategy must have consistent outputs.

On deleting a repeated question only one sign remains consistent. On deleting a unique question the two opposite signs cancel. The argument for dropping a classical label changes if the referee marginal is required to be maximally mixed.

[Paper](entries/Q19/Q19.pdf) · [Proof locations](entries/Q19/REVIEW.md) · [References](entries/Q19/REFERENCES.md) · [Execution details](entries/Q19/CHECKS.json)

### [CRY-01-Q20 · Finite groups, alternating groups and matrix cubes](entries/Q20/README.md)

Uniform counting on the binary cube gives independent bits. Equal mass on $`00`$ and $`11`$ correlates them. The product identity at odd length holds pointwise under either weighting.

The finite group may depend on the tested word length. The approximation argument gives a supremum over such choices.

Fix dimension before approximating by permutations. The exterior-square map intertwines the total winning operator. Compression need not preserve products. For odd key counts the auxiliary zero-weight key permits sector sign changes without imposing independence on the original signs.

[Paper](entries/Q20/Q20.pdf) · [Proof locations](entries/Q20/REVIEW.md) · [References](entries/Q20/REFERENCES.md) · [Execution details](entries/Q20/CHECKS.json)

### [CRY-01-Q21 · Odd-polynomial duality with one receiver fixed](entries/Q21/README.md)

Bob's fixed constant positive answers for the two Pauli tests give joint value $`1/2`$ for a maximally mixed referee, versus $`(1+1/\sqrt2)/2`$ for a free referee. The odd-polynomial dual gives twice the free-marginal optimum.

Separate compressions lose the off-subspace term $`PA(I-P)BP`$. A swap on two basis vectors already demonstrates the defect.

For a singular marginal, add a positive scalar multiple of the identity and then pass to the limit. Compressing letters before multiplying would omit paths that leave and return to the support. The recovery statement needs the stated signature and multiplicity assumptions.

[Paper](entries/Q21/Q21.pdf) · [Proof locations](entries/Q21/REVIEW.md) · [References](entries/Q21/REFERENCES.md) · [Execution details](entries/Q21/CHECKS.json)

### [CRY-01-Q22 · Commuting limits, tail algebras and degree-six constraints](entries/Q22/README.md)

Averaging the 68-key bound of Botteron over all subsets excludes the specified coherent score for every larger key count. The four-coordinate approximation obstruction uses its own estimate starting at 523.

The coherent score and the four projected moments refer to different vectors. The two restored central signs give different scores for identical moments. For the uniform physical game the separate [transfer bound in CRY-01-Q23](https://github.com/yangyangguang1991-tech/cryptography-01/blob/main/entries/Q23/papers/transfer-moments/main.pdf) already rules out that score throughout the stated range.

The smallest integer certified by the displayed monotone error estimate is 523. This is a statement about the four projected moments. Restoring opposite central signs can change the score while preserving all four data.

[Paper](entries/Q22/Q22.pdf) · [Proof locations](entries/Q22/REVIEW.md) · [References](entries/Q22/REFERENCES.md) · [Execution details](entries/Q22/CHECKS.json)

### [CRY-01-Q23 · Local changes, transfer between subgames and disagreement bounds](entries/Q23/README.md)

Substitution of Botteron's 76-key result into the subset inequality gives a bound below $`5/9`$ from 110 keys. The 65,536-key calculation is an independent certificate about the power of the truncated method.

The mixed variation survives the two unilateral tests. The parity encoding uses a common key and a uniform sign string at fixed product. S020 verifies the endpoint improvement with rational arithmetic.

The label expansion tests 176 coefficients per certificate. The 4,096-key example passes the linear constraints but has a negative fourth-order square. In the odd case equal labels must still carry signs sampled under the specified product constraint.

[Paper](entries/Q23/Q23.pdf) · [Proof locations](entries/Q23/REVIEW.md) · [References](entries/Q23/REFERENCES.md) · [Execution details](entries/Q23/CHECKS.json)

### [CRY-01-Q24 · Minimum operator Schmidt rank for Bell-sign guessing with independent sources](entries/Q24/README.md)

The full reflection and the coherent flip block have different reshaped ranks. Twice the numerator exceeds the denominator in each displayed score. The first witness has full ranks $`(4,4)`$ and the second has flip ranks $`(4,3)`$.

The coherent flip construction permits either ordering of ranks three and four. A restriction to two rank-three blocks excludes both minimal cases.

Hermiticity yields simultaneous diagonalization of the reverse controls on each connected component. General unitary flip blocks need the separate transpose argument. Adding unused blocks changes rank while leaving the input support untouched.

[Paper](entries/Q24/Q24.pdf) · [Proof locations](entries/Q24/REVIEW.md) · [References](entries/Q24/REFERENCES.md) · [Execution details](entries/Q24/CHECKS.json)

### [CRY-01-Q25 · A partial-transpose criterion for assisted Bell guessing](entries/Q25/README.md)

The probability of a successful trigger divided by the trigger probability is $`(10/1764)/(19/1764)=10/19`$. The cut for source separability is $`RA:FB`$. A complete decision rule also specifies what happens without a trigger.

The helper test applies outcome by outcome to the partial transpose. The largest negative part is taken after the rank-two comparison.

A rank restriction must be tested on a joint effect. Two effects passing separately can give the joint value $`-1/882`$. The conditional success $`10/19`$ divides by the trigger probability and cannot be used as the unconditional value.

[Paper](entries/Q25/Q25.pdf) · [Proof locations](entries/Q25/REVIEW.md) · [References](entries/Q25/REFERENCES.md) · [Execution details](entries/Q25/CHECKS.json)

### [CRY-01-Q26 · Finite classical memory for Haar-distributed keys](entries/Q26/README.md)

With four dimensions and two outputs, two equal ranks give $`1/5`$ bias. With four outputs the bias is $`3/8`$. The rounding argument permits a new orthogonal measurement and keeps the total rank fixed.

The rank list has exactly $`L`$ nonnegative integers summing to $`d`$. Padding with zeros is allowed. For a single outcome the bias is zero by tracelessness.

Round ranks jointly to preserve the sum of their traces. The determinant density includes the square of the Vandermonde factor. A single classical outcome has zero bias. Rank-one saturation concerns the classical output budget.

[Paper](entries/Q26/Q26.pdf) · [Proof locations](entries/Q26/REVIEW.md) · [References](entries/Q26/REFERENCES.md) · [Execution details](entries/Q26/CHECKS.json)

### [CRY-01-Q27 · Design measurements and balanced bits](entries/Q27/README.md)

The sign is fair at every supported key. Only the classical measurement result is retained for the later guesses. Equality of the moment bound restricts positive-prior keys and positive-weight outcomes.

A traceless involution has second design moment $`1/(d+1)`$ on pure states. A higher moment needs an additional hypothesis.

Equality in the second-moment argument requires constant absolute expectation on the positive-weight support for each supported key. A design attaining one designated bit need not attain all the requested coordinates at once.

[Paper](entries/Q27/Q27.pdf) · [Proof locations](entries/Q27/REVIEW.md) · [References](entries/Q27/REFERENCES.md) · [Execution details](entries/Q27/CHECKS.json)

### [CRY-01-Q28 · Optimality of 17/32 for a fixed pair of complementary sources](entries/Q28/README.md)

Polar decomposition places the two absolute values on opposite corners. The products within each algebra retain their order. The rigidity conclusion keeps the source fixed and excludes additional shared assistance.

Shared auxiliary entanglement must be independent of the encoded labels and must enter the off-diagonal terms consistently.

An ancillary state need not define a trace. Only operators from commuting algebras may be reordered. The two cross terms exchange their row and column weights on taking adjoints. The rigidity statement uses the unassisted model.

[Paper](entries/Q28/Q28.pdf) · [Proof locations](entries/Q28/REVIEW.md) · [References](entries/Q28/REFERENCES.md) · [Execution details](entries/Q28/CHECKS.json)

### [CRY-01-Q29 · Two parity representations and bounded-degree Majorana products](entries/Q29/README.md)

The two embeddings preserve the ordered products needed for scoring. Inserting the auxiliary vertex for odd lengths corrects the commutation sign. The embeddings need not be inverse unitary operators.

Two distinct indices contribute a sign on exchange. An index in the intersection does not. The parity of the count controls the commutation relation.

Padding odd words with one common vertex restores the required intersection parity. The reverse isometry must retain the sign from exchanging the controls. Tracelessness is imposed at each positive-weight key.

[Paper](entries/Q29/Q29.pdf) · [Proof locations](entries/Q29/REVIEW.md) · [References](entries/Q29/REFERENCES.md) · [Execution details](entries/Q29/CHECKS.json)

### [CRY-01-Q30 · Error tolerance for repeated anticommuting measurements](entries/Q30/README.md)

For distinct anticommuting questions the sandwich identity yields a factor of one half. The generating function uses nonnegative tilt. At the all-win threshold no independence of the win indicators is required.

The ideal projective measurements use independent questions independent of the initial state. The errors counted are incorrect guesses. The exponential expansion does not assume independent wins.

Equal questions give a factor at most one and opposite signs can make it zero. Nonnegative exponential coefficients permit dependent successes. The endpoint follows by a limit. The error model concerns answers with ideal measurements.

[Paper](entries/Q30/Q30.pdf) · [Proof locations](entries/Q30/REVIEW.md) · [References](entries/Q30/REFERENCES.md) · [Execution details](entries/Q30/CHECKS.json)

### [CRY-01-Q31 · Sparse matrices between Boolean layers and Johnson graphs](entries/Q31/README.md)

The inverse entropy function on its lower branch is convex. Concavity enters only after composition with the spectral profile. Deletions and insertions have fixed counts in the limiting argument.

Fix a pair of sets before counting ordered deletions and insertions. The additional admissible paths contribute nonnegative mass.

A long path controls the factor lost in the cube spectral estimate. The block construction approaches each entropy budget from below. At zero entropy the limiting normalized statement gives no finite-size guarantee for a table exceeding the budget.

[Paper](entries/Q31/Q31.pdf) · [Proof locations](entries/Q31/REVIEW.md) · [References](entries/Q31/REFERENCES.md) · [Execution details](entries/Q31/CHECKS.json)

### [CRY-01-Q32 · Direct Clifford encoding and storage for coherent branches](entries/Q32/README.md)

The spinor calculation uses full rank. A finite gain can vanish for particular parameters. The construction for 179 keys has its own witness and is separate from this estimate.

The two rotation tables have 900 and 1,212 rows and come from the collective and cubic constructions, respectively. The storage frontier fixes the representation and decoder.

The perfect spin correlation holds before distribution. Pull the joint effect back through the channel for the final comparison. The balanced construction is below the benchmark at 254 and above it at 255. A flip test alone does not supply the 179-key result.

[Paper](entries/Q32/Q32.pdf) · [Proof locations](entries/Q32/REVIEW.md) · [References](entries/Q32/REFERENCES.md) · [Execution details](entries/Q32/CHECKS.json)

### [CRY-01-Q33 · Rational reflections on the original ciphertext](entries/Q33/README.md)

The sign of the refined comparison changes between 217 and 218. This is a cutoff for the displayed refinement. Botteron's range begins at 205 and the separate finite witnesses here begin at 179.

The large-key comparison crosses between 217 and 218. Its monotonicity on that branch does not identify the first violation among all strategies.

Cross terms between distinct leaves vanish by contraction on an untouched leaf. The integer comparison changes sign between 217 and 218. This finite correction and the constant-score comparison have different crossing points.

[Paper](entries/Q33/Q33.pdf) · [Proof locations](entries/Q33/REVIEW.md) · [References](entries/Q33/REFERENCES.md) · [Execution details](entries/Q33/CHECKS.json)

## F · Distribution testing, zero knowledge and communication

### [CRY-01-F01 · One-round statistical zero knowledge for farness of arbitrary distributions](entries/F01/README.md)

Uniform port selection gives success $`(1+\mathrm{TV})/2`$ for optimal source identification. In the simulation, a private exchange of the two ports has to preserve the joint law of the source label and the sample. The guarantee is for the specified verifier.

In the unswapped protocol the local simulator uses its specified role. A private random permutation, one role bit per link and consistent routing of oracle names give the common-simulator variant.

Condition on the private swap to transfer completeness and soundness. Each local view sees the symmetric mixture. The verifier simulation must still reproduce the swap bit and the physical sample ports.

[Paper](entries/F01/F01.pdf) · [Proof locations](entries/F01/REVIEW.md) · [References](entries/F01/REFERENCES.md) · [Execution details](entries/F01/CHECKS.json)

### [CRY-01-F02 · Separate sample budgets for a malicious verifier and a simulator](entries/F02/README.md)

Fix the deviating verifier before choosing its simulator. The simulator then works uniformly on the far inputs. The construction uses exact sampling and cumulative mass access and counts calls separately from time and randomness.

One simulator per deviating verifier covers all far pairs. Fresh comparison samples are independent of the emulated tapes. At the disjoint endpoint the same positive lower bound on the maximum of the two normalized costs holds at each size, even if the larger term alternates.

Even sizes can use a bounded verifier and linear simulation, while odd sizes use square-root budgets on both sides. This explains the pointwise maximum in the disjoint positive-threshold case. Row domination has a factor $`1+k/N`$ for each independently selected row.

[Paper](entries/F02/F02.pdf) · [Proof locations](entries/F02/REVIEW.md) · [References](entries/F02/REFERENCES.md) · [Execution details](entries/F02/CHECKS.json)

### [CRY-01-F03 · Sample regimes for malicious verifiers with comparable budgets](entries/F03/README.md)

Minimizing the larger of two budgets allows the numerical caps to differ. The endpoint of disjoint supports is handled separately. The individual-prover simulation in the shared proof knows the observed role.

The optimum minimizes $`B=\max\{M,S\}`$ over feasible pairs. Only the verifier cap $`M`$ restricts deviations. Under exact simulation, $`S=M`$ forces an ordinary test with $`2M`$ samples. Corollary 3.3 of Canonne, Jain, Kamath and Li then gives an obstruction for sufficiently small fixed positive thresholds.

An artificial tape specifies a deviation, so its simulator may vary with the tape. It must work uniformly over far pairs. The exact-case argument takes degrees in free mass coordinates only after eliminating the final mass of each law. The ignored record consumes the entire equal budget.

[Paper](entries/F03/F03.pdf) · [Proof locations](entries/F03/REVIEW.md) · [References](entries/F03/REFERENCES.md) · [Execution details](entries/F03/CHECKS.json)

### [CRY-01-F04 · Communication near optimal honest-verifier privacy](entries/F04/README.md)

The boundary randomization determines whether one sample can be removed. The criterion uses a neighborhood of the limiting objective, so reaching a supremum at an isolated point would be insufficient.

Strict feasibility and the finite inequalities control the interior threshold. Pair-dependent honest tables require vanishing errors for both full local tapes with bounded opposite sampling.

Two independent verifier tapes force every centered coordinate to occur again on the other tape. At a randomized interior boundary, cancel the highest-degree coefficient and then check that the next coefficient remains nonzero.

[Paper](entries/F04/F04.pdf) · [Proof locations](entries/F04/REVIEW.md) · [References](entries/F04/REFERENCES.md) · [Execution details](entries/F04/CHECKS.json)

### [CRY-01-F05 · Finite-communication feasibility and obstructions to equality](entries/F05/README.md)

Choose the size-constrained binomial optimum with power $`c_*>c`$. Scaling by $`c/c_*<\rho<1`$ leaves positive slack in both size and power. The hidden-tree construction spends exactly the prescribed total number of samples.

Choose a finite tree separately at each alphabet size and keep the local rules fixed across pairs. A table selected for the pair can achieve the binary boundary in the one-draw example.

The same finite response tables must work across inputs. The derivative argument at a binary law tests perturbations toward a third symbol. Choosing a new table for each pair would invalidate the communication comparison.

[Paper](entries/F05/F05.pdf) · [Proof locations](entries/F05/REVIEW.md) · [References](entries/F05/REFERENCES.md) · [Execution details](entries/F05/CHECKS.json)

### [CRY-01-F06 · Best simulation error at a finite sample budget](entries/F06/README.md)

The simulator vector precedes the supremum over laws. Only the allocation is chosen afterwards. The two finite programs enclose an infimum subject to strict binomial feasibility.

The feasibility repair uses strict slack. The finite program illustrates the limiting argument without implementing an arbitrary-accuracy solver.

The reversal distribution is fixed before optimizing the reliability tables. Rounding upward preserves the far mean and merging near types decreases the mean absolute deviation. The strict slack absorbs finite-grid errors.

[Paper](entries/F06/F06.pdf) · [Proof locations](entries/F06/REVIEW.md) · [References](entries/F06/REFERENCES.md) · [Execution details](entries/F06/CHECKS.json)

### [CRY-01-F07 · Joint costs of near-zero privacy error and correctness](entries/F07/README.md)

The cost is the larger worst-case sample cap. The correctness error stays below a fixed constant less than one half. Perfect simulation sets the logarithmic cost to infinity. Flat inputs are uniform on unknown supports.

For two uniform supports the overlap in the training argument is measured relative to the larger support. The general perfect-simulation bound also uses the reference-table reduction and the stated interior thresholds.

The amplification argument for small leakage and the decision lower bound cover complementary ranges. For flat laws of unequal support size the overlap fraction uses the larger support as denominator. A testing subroutine alone supplies no privacy guarantee.

[Paper](entries/F07/F07.pdf) · [Proof locations](entries/F07/REVIEW.md) · [References](entries/F07/REFERENCES.md) · [Execution details](entries/F07/CHECKS.json)

### [CRY-01-F08 · Fixed verifier budgets and large-budget limits](entries/F08/README.md)

For a random block of input masses the likelihood derivative is first used on a truncated path. Integration precedes removal of the truncation. The simulator error floor depends on the fixed verifier budget.

The small-error threshold depends on the verifier budget. A fixed-budget lower bound permits a different regime when both budgets grow.

Truncate the reported counts before integration by parts. Pass the two nonnegative counts separately to the limit. The linear lower bound assumes a fixed verifier cap. The exact construction requires a sufficiently large constant cap.

[Paper](entries/F08/F08.pdf) · [Proof locations](entries/F08/REVIEW.md) · [References](entries/F08/REFERENCES.md) · [Execution details](entries/F08/CHECKS.json)

### [CRY-01-F09 · Communication overhead from both complete random tapes](entries/F09/README.md)

The fixed-schedule lower bounds apply separately to the two links. For variable length the sum of the two losses must be strictly below the gap. The local binary trees have no auxiliary timing signal.

The simulator must cover all far pairs and retain the shared tape. When timing varies, both local errors enter the available separation.

In the variable-length comparison both table replacement losses must fit inside the same gap. The replay of the opposite table on the original path uses the shared tape. Removing that resource changes the argument.

[Paper](entries/F09/F09.pdf) · [Proof locations](entries/F09/REVIEW.md) · [References](entries/F09/REFERENCES.md) · [Execution details](entries/F09/CHECKS.json)

### [CRY-01-F10 · Multiple rounds, feedback and prior entanglement](entries/F10/README.md)

Truncating Schmidt rank costs at most the square root of the discarded weight. The finite-rank conclusion uses the remaining acceptance gap. Taking a single group in the grouped argument gives a distinct specialization.

The directional loss depends on rank. Pair-dependent tables can encode one address, so a converse that counts two requires its locality hypotheses.

The address count uses a fixed schedule and response rules common to all inputs. A bounded Schmidt rank changes the link costs by a constant. The grouped inequality with denominator involving the trial count excludes the one-trial case.

[Paper](entries/F10/F10.pdf) · [Proof locations](entries/F10/REVIEW.md) · [References](entries/F10/REFERENCES.md) · [Execution details](entries/F10/CHECKS.json)

### [CRY-01-F11 · How many samples can short communication exploit?](entries/F11/README.md)

Probability-valued Bernstein coefficients constrain the fixed-sample experiment. At the disjoint endpoint the support test is exact. The number of records and their bit encoding have different costs.

Keep distinct addresses with at most $`J-1`$ heavy hits. Both acceptance and rejection need nonnegative elevated coefficients. The bit count includes visible routing, framing and stopping.

Elevate both the acceptance and rejection curves to control their coefficient sums. In translating a record count to bit cost, routing, message boundaries and termination choices must all be charged.

[Paper](entries/F11/F11.pdf) · [Proof locations](entries/F11/REVIEW.md) · [References](entries/F11/REFERENCES.md) · [Execution details](entries/F11/CHECKS.json)

### [CRY-01-F12 · Constant-round protocols for arbitrary tolerance and error](entries/F12/README.md)

Fix the observed prover before simulation. Swapping full-support input laws and observed roles preserves the local input but changes who receives a binding challenge. Finite port samples alone cannot identify the role perfectly.

On symmetric binary inputs the per-draw comparison is invariant under adaptive source choice. The full privacy conclusions require the complete construction. Individual privacy is given for each specified role. An unlabelled common simulator is outside this claim.

Use divergence in the far-to-near direction. At the disjoint endpoint the near law still has full support. For simulations without explicit roles, public origin labels and sample names have to be generated jointly.

[Paper](entries/F12/F12.pdf) · [Proof locations](entries/F12/REVIEW.md) · [References](entries/F12/REFERENCES.md) · [Execution details](entries/F12/CHECKS.json)

### [CRY-01-F13 · A general transformation for malicious-verifier perfect zero knowledge](entries/F13/README.md)

The additional sample cap is per port. The simulator also reproduces the deviating verifier's actual queries. The finite-tree construction uses exact sampling and mass comparisons and gives no polynomial running-time guarantee.

Finite enumeration, effective approximation of the game values and exact local sampling are required for the bounded classical compilation. Delayed openings preserve the relevant joint distributions.

For a fixed secret, a quadratic with two uniform masks gives two uniform evaluations because the determinant is the product of the two nonzero points and their difference. Revealing the secret and the two evaluations fixes the polynomial. The first request identifies possible overlaps only.

[Paper](entries/F13/F13.pdf) · [Proof locations](entries/F13/REVIEW.md) · [References](entries/F13/REFERENCES.md) · [Execution details](entries/F13/CHECKS.json)

### [CRY-01-F14 · Commitments, private comparisons and two-stage quantum soundness](entries/F14/README.md)

Soundness allows reliability reports chosen after seeing all samples. For the positive threshold use the optimum-error argument. At zero use the zero-distance paper. The general variational characterization has separate hypotheses.

Both question strings, both replies and the hash seed enter the communication count. The construction has its own soundness model. Individual privacy is given for each specified role. An unlabelled common simulator is outside this claim.

The count is per port. The hidden origin selects the names actually used. The high-frequency bound must include the first comparison message for the key-length cancellation, and the low-frequency estimate applies along a fixed path.

[Paper](entries/F14/F14.pdf) · [Proof locations](entries/F14/REVIEW.md) · [References](entries/F14/REFERENCES.md) · [Execution details](entries/F14/CHECKS.json)

### [CRY-01-F15 · Cheating beyond entanglement and hidden positions](entries/F15/README.md)

The second-order rate gap has the sign of $`v^2-a`$. The staged example shows why a particular reduction can fail. Joint answers, nonsignalling strategies and commuting measurements impose different constraints.

For each prescribed error choose a budget, then keep it fixed as the alphabet grows. The converse also pays for repairing both nonsignalling marginals after the projection steps.

Choose the budget after fixing the target error. For a single trial at thresholds zero and one half, the largest far-to-near likelihood ratio is $`3/2`$. A near acceptance cap of $`1/8`$ therefore permits power at most $`3/16`$ in that trial experiment.

[Paper](entries/F15/F15.pdf) · [Proof locations](entries/F15/REVIEW.md) · [References](entries/F15/REFERENCES.md) · [Execution details](entries/F15/CHECKS.json)

### [CRY-01-F16 · Lower degree of the test does not imply fewer samples](entries/F16/README.md)

Conditioning on the padded number of successes fixes the Bernstein coefficients uniquely. The negative middle coefficient at two trials rules out that budget. The three-trial construction accepts the two constant strings.

The middle quadratic Bernstein coefficient is negative. Three trials suffice by checking unanimity. The complementary example is due to Wästlund.

Pad early stopping before conditioning on the head count. The cubic event of all equal outcomes has middle coefficient $`-1/2`$ at degree two. Exact sufficiency presumes access to the specified randomization probabilities. Bounded fair bits alone implement dyadic choices.

[Paper](entries/F16/F16.pdf) · [Proof locations](entries/F16/REVIEW.md) · [References](entries/F16/REFERENCES.md) · [Execution details](entries/F16/CHECKS.json)

### [CRY-01-F17 · Single-prover parallel repetition and arbitrary rewards](entries/F17/README.md)

The exclusive-or values use three equally likely marks. The interval comparison is uniform over independent tests. Convexity assumes arbitrary private mixing by the prover, or closure over finite fair-coin budgets.

Independent tapes give a rectangular conditional law at a fixed public history. A nonmonotone payoff may distinguish coordinated and separate responses.

Conditioning on the source and prover tapes gives a product of constraints on verifier tapes. This permits successive affine optimization. Arbitrary randomization and the closure of bounded fair-bit strategies should be distinguished from exact bounded implementation.

[Paper](entries/F17/F17.pdf) · [Proof locations](entries/F17/REVIEW.md) · [References](entries/F17/REFERENCES.md) · [Execution details](entries/F17/CHECKS.json)

### [CRY-01-F18 · Exponential advantage of joint answers and the critical window](entries/F18/README.md)

The transition describes a maximum over acceptance sets of fixed cardinality. The disjoint-pair example can fall below it. The finite dual-word sum bounds failure from above and has minimum nonzero weight 51.

The critical window concerns a maximum at fixed cardinality. Pairwise equality on disjoint coordinates gives $`(7/9)^r`$ at $`m=6r`$ and $`\alpha=1/3`$ even below the threshold.

The projection bound maximizes over acceptance sets of the given size. The critical-window statement does not give a uniform lower bound for every set. Pairwise equality constraints on disjoint pairs illustrate this distinction.

[Paper](entries/F18/F18.pdf) · [Proof locations](entries/F18/REVIEW.md) · [References](entries/F18/REFERENCES.md) · [Execution details](entries/F18/CHECKS.json)

### [CRY-01-F19 · Threshold tails for independent finite-field challenges](entries/F19/README.md)

Character support counting bounds the probability of success on a specified subset of independent coordinates. The exponential moment uses nonnegative coefficients. It supplies a tail bound rather than an exact optimal score.

Independent field and bit strings are assigned to different players using local classical or quantum responses. Unrestricted nonsignalling responses can win every coordinate. Reusing a single bit also invalidates the independent challenge analysis.

Every subset of successes has an exponential upper bound. Expanding the exponential moment uses nonnegative coefficients and needs no independence between wins. Opposite uniform answer masks would instead give perfect nonsignalling success.

[Paper](entries/F19/F19.pdf) · [Proof locations](entries/F19/REVIEW.md) · [References](entries/F19/REFERENCES.md) · [Execution details](entries/F19/CHECKS.json)

### [CRY-01-F20 · Optimal risk for a fixed comparison prior](entries/F20/README.md)

The two hypotheses have equal prior and hidden signs persist across queries. At the disjoint endpoint the port supports are disjoint conditional on the signs. The observation laws under the hypotheses can still overlap.

Normalize the sign by the queried port before comparing path likelihoods. Independent fresh signs are used at each step.

A bin uses one persistent hidden sign. Resampling it on each visit would erase the distinction between the two laws. At the disjoint endpoint compute the common support through occupancy, without extending the interior logarithmic estimate.

[Paper](entries/F20/F20.pdf) · [Proof locations](entries/F20/REVIEW.md) · [References](entries/F20/REFERENCES.md) · [Execution details](entries/F20/CHECKS.json)

### [CRY-01-F21 · Additional communication in one-round farness verification](entries/F21/README.md)

The count test must leave room for the approximation error before fixing the draw count and increasing the alphabet. At one draw the available power gap is at most $`(e-a)/2`$.

The choice-tree analysis counts rectangles and their second moments. The sample budget enters the exponent of the overhead. Individual privacy is given for each specified role. An unlabelled common simulator is outside this claim.

Reveal masks in ancestor order to keep each leaf a rectangle. Its weight is taken under the independent question law. On the second normalized replacement the adjoint reverses the order. All three error terms retain the count-test dependence.

[Paper](entries/F21/F21.pdf) · [Proof locations](entries/F21/REVIEW.md) · [References](entries/F21/REFERENCES.md) · [Execution details](entries/F21/CHECKS.json)

### [CRY-01-F22 · Additional communication in two-stage farness verification](entries/F22/README.md)

The comparison uses two stages with fixed sample parameters. The cost of the intermediate table can be exponential in the sample count. The PDF links give the two related arguments.

The second stage uses conditional independence of the hidden set after the first stage. The table has exponentially many labels in the budget. Individual privacy is given for each specified role. An unlabelled common simulator is outside this claim.

Compare bucket numbers strictly. Repeated encodings of a coordinate share a target mask but use fresh encoding coins. Commit to the first answers before exposing the next table. The table overhead is constant only in a fixed sample regime.

[Paper](entries/F22/F22.pdf) · [Proof locations](entries/F22/REVIEW.md) · [References](entries/F22/REFERENCES.md) · [Execution details](entries/F22/CHECKS.json)

### [CRY-01-F23 · Private simultaneous comparison with perfect transcript privacy](entries/F23/README.md)

The first unequal bit supplies a pivot. The equality case is separate. Conditioning on the height data leaves the required masking bits independent under the shared secret tape convention.

Exact privacy and decoding reliability are distinct requirements. The random masks are exposed only through the prescribed triangular transformation.

Padding gives a first differing position even on equal words. Independence is required across depths. The triangular pivot after divergence is fresh on each relevant path, so independence between all nodes at one depth is unnecessary.

[Paper](entries/F23/F23.pdf) · [Proof locations](entries/F23/REVIEW.md) · [References](entries/F23/REFERENCES.md) · [Execution details](entries/F23/CHECKS.json)

### [CRY-01-F24 · An affine criterion for preserving table-game values under all priors](entries/F24/README.md)

The condition applies to every eligible subfamily. In the boundary dependence case exchanging single columns forces equality of the coefficients. The lower bound has the specified column model as its domain.

The Vandermonde construction needs at least $`N`$ field elements. At fixed $`q`$ and $`L=1`$, distinct normalized columns give $`1+\lceil\log_q N\rceil`$, including three at $`q=4,N=5`$.

The trace pairing tests membership in an affine span for each nontrivial character. The sparse-set proof keeps the exceptional even case. The three-bit construction belongs only to the radius-one specialization.

[Paper](entries/F24/F24.pdf) · [Proof locations](entries/F24/REVIEW.md) · [References](entries/F24/REFERENCES.md) · [Execution details](entries/F24/CHECKS.json)

### [CRY-01-F25 · Linear question length for Hamming balls of fixed radius](entries/F25/README.md)

Intersections of binary balls agree with the affine test in the stated construction. For radius one in dimension three the 255 nonempty families give a small exhaustive check. The asymptotic estimate holds at fixed radius.

The four-dimensional construction at length three is verified on all 255 nonempty subfamilies. At greater lengths the construction selects matrices separately for each length.

The short-witness argument includes radius zero and short lengths. For a three-bit ball check all nonempty subfamilies of the eight equations. Binary elimination transports the ranks to characteristic two. At larger lengths the radius-one bounds still leave a gap.

[Paper](entries/F25/F25.pdf) · [Proof locations](entries/F25/REVIEW.md) · [References](entries/F25/REFERENCES.md) · [Execution details](entries/F25/CHECKS.json)

## K · Binarization, intrinsic information and processing channels

### [CRY-01-K01 · KTV Conjecture 7.5 for the four-letter source](entries/K01/README.md)

At $`x=\sqrt2`$ the interval for the parameter $`t`$ collapses. Individual cells may retain unused capacity. The channel depends on the chosen rule and the argument uses the one-letter reading of Conjecture 7.5.

Each of four rational parameter pairs is tested on a five-point grid of 625 rules. At the exact boundary $`x=\sqrt2`$ the interval for $`t`$ collapses to one point. The proof treats that boundary. When both differences vanish all tie fractions work.

At $`x=t=\sqrt2`$ the analytic interval collapses to a singleton. The ordinary grid contains 625 binary rules at each of four rational parameter pairs. Those numerical experiments do not use the irrational endpoint.

[Paper](entries/K01/K01.pdf) · [Proof locations](entries/K01/REVIEW.md) · [References](entries/K01/REFERENCES.md) · [Execution details](entries/K01/CHECKS.json)

### [CRY-01-K02 · Zero-mass rows in KTV Theorem 7.2](entries/K02/README.md)

Repetition and complementarity alone allow the exceptional choice $`\alpha=\beta=1/2`$. The additional zero-transition requirement rules it out. The proposed interpretation of the two tables remains conditional.

Scale the cross mass together with the heavy entry. Both parameter readings at the same source allow zero rows. The two examples address the proposed witness. Only the general construction handles the quantifier over all rules.

Literal repetition of the two heavy cells together with complementarity forces $`\alpha=\beta=1/2`$. This exceptional choice conflicts with the additional zero-transition requirement. Reading the formula with the two parameter conventions gives different rules. The universal filtering result comes from the separate all-rule construction. The editorial interpretation is provisional.

[Paper](entries/K02/K02.pdf) · [Proof locations](entries/K02/REVIEW.md) · [References](entries/K02/REFERENCES.md) · [Execution details](entries/K02/CHECKS.json)

### [CRY-01-K03 · Three interpretations of KTV Conjecture 7.11](entries/K03/README.md)

Linear span and finite real composition answer different questions. Keeping every factor inside the probability cube adds a further constraint. The operator results do not discharge an unstated vector-existence premise.

The matrix-algebra calculation allows signed intermediate transformations. Positivity and preservation of the probability cube restrict support growth differently.

With a zero weight, choose a target line for which the remaining moves act diagonally. Otherwise the deleted bases still span the deviation space and its dual. An algebraic factorization need not give a path inside the probability cube.

[Paper](entries/K03/K03.pdf) · [Proof locations](entries/K03/REVIEW.md) · [References](entries/K03/REFERENCES.md) · [Execution details](entries/K03/CHECKS.json)

### [CRY-01-K04 · Fixed-blocklength version of KTV Conjecture 7.1](entries/K04/README.md)

The scale extraction argument takes subsequences at a fixed length before bounding the output alphabet. A threshold obtained for that length gives no common bound for all lengths.

The construction and the elimination argument are finite at each length. Their constants provide no single threshold uniform in length.

Descent of a divergent subword uses a vanishing factor on the opposite side. No uniform separation between levels is needed. Compression to finitely many outputs preserves the endpoint for a fixed length. It supplies no common bound on lengths.

[Paper](entries/K04/K04.pdf) · [Proof locations](entries/K04/REVIEW.md) · [References](entries/K04/REFERENCES.md) · [Execution details](entries/K04/CHECKS.json)

### [CRY-01-K05 · A uniform necessary lower bound for randomized bits on both sides](entries/K05/README.md)

The certificate has 18 rays and 153 unordered pairs. Strict feasibility at the endpoint and the direction of the two rational comparisons matter for the lower bound. Padding transfers this particular witness.

Only the negative mixed terms require strict discriminant comparisons. The finite ray enumeration gives the reported bounds for the specified cone.

The ray comparison uses all 153 unordered pairs of the 18 rays, including the negative cross terms. Ignoring extra coordinates carries the lower bound to every length. The upper calculation retains its specified block size.

[Paper](entries/K05/K05.pdf) · [Proof locations](entries/K05/REVIEW.md) · [References](entries/K05/REFERENCES.md) · [Execution details](entries/K05/CHECKS.json)

### [CRY-01-K06 · The one-copy threshold when one side keeps its entire letter](entries/K06/README.md)

A full opposite letter and a binary rule impose different conditions. In the slope comparison $`5/3`$ lies strictly between $`\sqrt2`$ and $`1+1/\sqrt2`$. The three-output example has its own alphabet restriction.

The row weights change under merging. A statement about a multi-output rule need not give the corresponding two-bit result.

Halving the heavy row leads to capacities $`x`$ and $`x/2`$. The two endpoint regimes use different assignments. In the three-valued obstruction the opposite side still retains its full alphabet and compactness ensures attainment.

[Paper](entries/K06/K06.pdf) · [Proof locations](entries/K06/REVIEW.md) · [References](entries/K06/REFERENCES.md) · [Execution details](entries/K06/CHECKS.json)

### [CRY-01-K07 · Separating deterministic and randomized binarizations](entries/K07/README.md)

The quantifiers are universal over deterministic one-letter pairs, then existential over channels. The four cross types are indexed independently of the two shared polynomials. Each cross type occurs twice.

The indicator test first requires $`x\ge1`$. The perturbed correlation example certifies its stated length without proving minimality or a positive key rate.

Each nonzero character uses 32 columns. Subtract the three variation losses after taking the worst endpoint. The remaining covariance slack certifies a sufficient blocklength of 125, without excluding shorter blocks.

[Paper](entries/K07/K07.pdf) · [Proof locations](entries/K07/REVIEW.md) · [References](entries/K07/REFERENCES.md) · [Execution details](entries/K07/CHECKS.json)

### [CRY-01-K08 · Eliminating private randomness across all blocklengths](entries/K08/README.md)

At a fixed auxiliary record a nonzero Fourier character can have conditional mean of magnitude one. Its average absolute conditional mean is $`(x/(1+x))^{32}`$. Permitting an increase of blocklength is essential.

Independent extra blocks on the two sides are needed for the variance bound. The resulting change of blocklength matters when comparing deterministic rules.

When Eve determines one side, keeping the record suffices. Otherwise use disjoint auxiliary blocks for the two tables. The construction changes the length from $`n`$ to $`n+2m`$, so the equivalence ranges over all lengths.

[Paper](entries/K08/K08.pdf) · [Proof locations](entries/K08/REVIEW.md) · [References](entries/K08/REFERENCES.md) · [Execution details](entries/K08/CHECKS.json)

### [CRY-01-K09 · Vanishing intrinsic information when one side is binary](entries/K09/README.md)

The moment representation uses a finite support reduction before the Hankel constraints. A floating-point approximation alone cannot decide whether an exact boundary determinant vanishes.

Support reduction and the interval moment cone require separate treatment at rank drops. Algebraic posterior values need not be rational.

Kernel extreme rays use at most one more label than the number of constraints. Include rank drops, isolated roots and interval endpoints. Rational inputs can force irrational posteriors, making a numerical tolerance insufficient for exact decisions.

[Paper](entries/K09/K09.pdf) · [Proof locations](entries/K09/REVIEW.md) · [References](entries/K09/REFERENCES.md) · [Execution details](entries/K09/CHECKS.json)

### [CRY-01-K10 · The 512 deterministic binary maps of a three-letter source](entries/K10/README.md)

Transporting the tables requires separate permutations of inputs and output complements. The 22 integer representatives generate 512 distinct tables. Each resulting channel is normalized column by column.

The cyclic, exchange and complement symmetries expand 22 recorded representatives to 512 rules. Each representative may require its own processing channel.

The source is the relabelled and transposed specialization at parameter four of Example 3 of Gisin and Wolf. The 512 maps are deterministic. Random local rules and protocols that allow rejection would require separate arguments.

[Paper](entries/K10/K10.pdf) · [Proof locations](entries/K10/REVIEW.md) · [References](entries/K10/REFERENCES.md) · [Execution details](entries/K10/CHECKS.json)

### [CRY-01-K11 · Rejection sampling and tree elimination](entries/K11/README.md)

The channel is chosen after the filters. Public transcripts couple the discussion but the independent private tapes still yield local factors at a fixed transcript. The tree rank hypothesis is sufficient at greater lengths.

At least one shared-label action works for each admissible filter. The action depends on the filter. The many-copy result assumes the specified rank bounds on every subtree unfolding.

A zero acceptance row is obtained by compactness. The leaf elimination acts on one side of the remaining expansion. Splitting and merging depend on the filter, so the construction does not prescribe a universal channel.

[Paper](entries/K11/K11.pdf) · [Proof locations](entries/K11/REVIEW.md) · [References](entries/K11/REFERENCES.md) · [Execution details](entries/K11/CHECKS.json)

### [CRY-01-K12 · Classifying subspaces for a common processing channel](entries/K12/README.md)

Simultaneous removal is checked on a basis containing the constant function. The branch with both heavy components zero avoids division by a vanishing component and keeps the same channel throughout.

Separate zero products from coefficients of opposite signs. When averaging out other coordinates, independence of the remaining labels is needed.

The opposite-sign case tests the differences between normalized rows against a common normal. With like signs the two coordinate equations have different roles. Treat both heavy coefficients zero and exactly one zero separately.

[Paper](entries/K12/K12.pdf) · [Proof locations](entries/K12/REVIEW.md) · [References](entries/K12/REFERENCES.md) · [Execution details](entries/K12/CHECKS.json)

### [CRY-01-K13 · Piecewise thresholds for parallel difference rules](entries/K13/README.md)

One common channel works across the constrained four-coordinate family with a full letter on the other side. The three breakpoints are values of the squared absolute slope. At zero slope the threshold is one.

The convex envelope uses a common tangent at two distinct points. Check the mirrored capacity constraints and the zero-budget case separately.

The convex envelope meets the two branches tangentially at $`4/5`$ and $`4/3`$. The zero slope case uses a reciprocal mean directly and gives $`x=1`$. A cost lower bound alone would not give the mirrored row assignment.

[Paper](entries/K13/K13.pdf) · [Proof locations](entries/K13/REVIEW.md) · [References](entries/K13/REFERENCES.md) · [Execution details](entries/K13/CHECKS.json)

### [CRY-01-K14 · Joint processing versus block products](entries/K14/README.md)

Thirteen two-coordinate channels cover the first 26 sites. Remaining sites can be ignored. This suffices for every larger length, including odd lengths, without any claim of minimality.

The rank obstruction uses a finite union of minor charts. A result for bounded block size cannot be reduced to one fixed block decomposition without proof.

For 13 coordinate pairs the rank bound 4,096 exceeds 2,601 parameters. Omitting an odd last coordinate is allowed. The exclusion requires $`x>1`$ and retention of the entire block output. Further joint processing changes that model.

[Paper](entries/K14/K14.pdf) · [Proof locations](entries/K14/REVIEW.md) · [References](entries/K14/REFERENCES.md) · [Execution details](entries/K14/CHECKS.json)

### [CRY-01-K15 · Parity posteriors under conditional independence of all classes](entries/K15/README.md)

The two-point record satisfies the stated first two moments by direct substitution. The endpoint comparison concerns the specified strategies and leaves open optimization over a wider sequential class.

Posterior independence is imposed on the two complete class words. The strict comparison requires $`x>1`$ and at least two selected coordinates.

Posterior independence of the words must be combined with coordinatewise swap symmetry before factoring across positions. The sequential argument uses a single visit per coordinate and no later access to its original hidden label.

[Paper](entries/K15/K15.pdf) · [Proof locations](entries/K15/REVIEW.md) · [References](entries/K15/REFERENCES.md) · [Execution details](entries/K15/CHECKS.json)

### [CRY-01-K16 · Exact decorrelation by an appended parity block](entries/K16/README.md)

The prefix scores are fixed before comparing the necessary suffix test with the optimum. A constant record handles zero joint moment. Changing a sign reduces the remaining case to positive moment.

The signed terms align on the active coordinates. The suffix of the construction changes the rule, so it cannot certify the unmodified function.

The strict and closed tails have different roles in assigning the threshold atom. After the private mass is removed, both sign capacities still exceed one quarter. The extra length depends on the given parameter.

[Paper](entries/K16/K16.pdf) · [Proof locations](entries/K16/REVIEW.md) · [References](entries/K16/REFERENCES.md) · [Execution details](entries/K16/CHECKS.json)

### [CRY-01-K17 · Smooth duality, required degree and support](entries/K17/README.md)

The recursion delay is logarithmic in the shifted parameter. Summing the resulting harmonic loss gives a squared-log error. The recursion alone supplies no matching operational witness.

The four-letter model has ten raw Eve labels. The eight-label example violates the finite-difference estimate at full exposure by the factor $`128/\rho^{3/2}`$. The label counts alone give no obstruction.

Continuity gives a minimum on the compact interval. A weight equal to one except for a downward jump at the midpoint can leave the infimum unattained. The separate eight-label obstruction follows from a residual comparison, independently of this regularity issue.

[Paper](entries/K17/K17.pdf) · [Proof locations](entries/K17/REVIEW.md) · [References](entries/K17/REFERENCES.md) · [Execution details](entries/K17/CHECKS.json)

### [CRY-01-K18 · Approximation error with a common channel](entries/K18/README.md)

A single channel is chosen before the two scoring functions. Unconditional variances normalize the covariance. For binary outputs total variation from independence is twice the absolute conditional covariance at a fixed record.

The processing channel is fixed before the functions are selected. Reversing the quantifiers would change the matrix optimization.

The covariance expansion omits the empty coordinate set. Normalize with unconditional variances. A constant function is allowed in the unnormalized expression but would give a zero denominator in the normalized ratio.

[Paper](entries/K18/K18.pdf) · [Proof locations](entries/K18/REVIEW.md) · [References](entries/K18/REFERENCES.md) · [Execution details](entries/K18/CHECKS.json)

### [CRY-01-K19 · Optimal constants for comparing posterior covariances](entries/K19/README.md)

The third statistic changes from a conditional joint moment to a product of conditional means. The positive semidefinite comparison is for the specified processing. At $`x=3`$ the two regimes have common factor $`3/2`$.

Only the designated random processing has the asserted domination. At $`x=3`$ the formulas meet at $`3/2`$. One may not replace the processing by the identity.

The single-term and multi-term remainders have different bounds. At $`x=3`$ the small root and reciprocal branch both equal one half. The limiting construction establishes the optimal constant without asserting attainment for each parameter.

[Paper](entries/K19/K19.pdf) · [Proof locations](entries/K19/REVIEW.md) · [References](entries/K19/REFERENCES.md) · [Execution details](entries/K19/CHECKS.json)

### [CRY-01-K20 · Scope of harmonic tests](entries/K20/README.md)

Only the logarithms of the two lower bounds cancel. The actual factors can have product $`25/21`$. The open comparison concerns the expectation of the harmonic quantity for arbitrary positive scores without a product assumption.

The positive one-site statement requires $`x\ge1`$. Below this range the example at $`x=1/2`$ already has first moment $`39/40`$. Counterexamples to fractional powers leave the general harmonic question open.

Only the optimized dual side needs a block product. The logarithmic comparison and the fractional-power argument use different examples. The endpoint value at one half checks the parameter restriction. The optimized one-sided functional can be strictly supermultiplicative. The remaining question is whether $`\mathbb E[H]\ge 1`$ holds for every $`x\ge 1`$ and every block length when both scores are strictly positive and neither has to factor.

[Paper](entries/K20/K20.pdf) · [Proof locations](entries/K20/REVIEW.md) · [References](entries/K20/REFERENCES.md) · [Execution details](entries/K20/CHECKS.json)

### [CRY-01-K21 · One-copy constants for complex phase tests](entries/K21/README.md)

Conjugation occurs on one side of the numerator only. The complex-valued test can annihilate the shared term. The dimension reduction here applies to one letter.

Erasure implies a phase condition on complex affine scores of the specific two bits. Three noncollinear values saturate the unrestricted factor at $`x=1`$. The many-copy result needs the slice assumptions.

Cancellation of the two shared sums leaves three noncollinear scores, precluding a complex affine image of a single real probability. The many-copy comparison keeps the slice conditions at all but at most one site, also after the required sign change.

[Paper](entries/K21/K21.pdf) · [Proof locations](entries/K21/REVIEW.md) · [References](entries/K21/REFERENCES.md) · [Execution details](entries/K21/CHECKS.json)

### [CRY-01-K22 · Agreement and leakage under complex phase tests](entries/K22/README.md)

Acceptance is public and has positive probability. All conditional biases use the same accepted law, with independent private coins. The upper envelope optimizes over sources as well as finite protocols.

Both private tapes and the public coins are independent of the source, with independent private coins across parties. Without this convention a shared secret bit would trivialize the tradeoff. The bias budget is twice the variation leakage.

Factor the transcript probabilities after fixing public randomness. The parameter is twice total variation. At unit budget the minimizing scalar is $`\sqrt2-1`$, while the zero endpoint requires a limit. Attainment varies the source as well as the protocol.

[Paper](entries/K22/K22.pdf) · [Proof locations](entries/K22/REVIEW.md) · [References](entries/K22/REFERENCES.md) · [Execution details](entries/K22/CHECKS.json)

### [CRY-01-K23 · Five posteriors for optimal agreement](entries/K23/README.md)

The sign of the second variation is used at interior posteriors after combining duplicates. The argument excludes simultaneous occurrence of the two indicated types only under the record hypotheses.

Count posterior laws at a fixed accepted transcript and at an interior budget. An endpoint may require just one law. The proof assumes independent private coins and no additional hidden common seed.

Use the two conditional means and their joint product moment to parameterize a binary posterior. In the second type only the first mean is fixed at zero. When there is no central law the real second variation rules out one posterior of each sign in this type.

[Paper](entries/K23/K23.pdf) · [Proof locations](entries/K23/REVIEW.md) · [References](entries/K23/REFERENCES.md) · [Execution details](entries/K23/CHECKS.json)

### [CRY-01-K24 · One-copy loss for a fixed rank-one mixture](entries/K24/README.md)

The mass parameter after diagonal rescaling is $`\tau=x/\sqrt2`$. The end formulas agree at the common endpoint. The continuous measure and the dual bound serve opposite sides of the comparison.

The local cancellation inequality and the large-mass dual agree at the junction. A convex mixture of posterior laws need not be implementable by processing the actual labels.

The auxiliary slope in the large-mass construction is distinct from the source parameter. Substituting the latter would already violate the heavy-row budget at the midpoint. Both transposed allocations must use the auxiliary slope.

[Paper](entries/K24/K24.pdf) · [Proof locations](entries/K24/REVIEW.md) · [References](entries/K24/REFERENCES.md) · [Execution details](entries/K24/CHECKS.json)

### [CRY-01-K25 · Multicopy exponent and matching bounds for a fixed mixture](entries/K25/README.md)

The slope-mixture proof supplies the part of the equality interval above $`\sqrt{153}/8`$. The zero-denominator constraints must hold before averaging the slices and tensorizing the bound.

The zero-budget test gives constancy on designated slices before the product comparison. The replay covers 6,889 ordered score pairs at nine masses, giving 62,001 comparisons. The interval endpoints also require analytic bounds.

First deduce constancy on the light slices. Direct multiplication of inequalities with signed coefficients is unjustified. The finite comparison covers the ordered square of 83 score vectors separately at each of nine masses.

[Paper](entries/K25/K25.pdf) · [Proof locations](entries/K25/REVIEW.md) · [References](entries/K25/REFERENCES.md) · [Execution details](entries/K25/CHECKS.json)

### [CRY-01-K26 · A strict advantage of three-copy mixtures over products](entries/K26/README.md)

Measures may have continuous support. The explicit strict saving at three copies extends by concatenation to every greater length. It leaves the two-copy question untouched.

The interval certificate covers its stated 58 intervals. Failure of a particular bound beyond this grid supplies no counterexample to the underlying inequality.

The positive lower margin belongs to an integral upper certificate on 58 intervals. Failure of that estimate at the next mesh point does not prove the opposite inequality or a two-copy gain.

[Paper](entries/K26/K26.pdf) · [Proof locations](entries/K26/REVIEW.md) · [References](entries/K26/REFERENCES.md) · [Execution details](entries/K26/CHECKS.json)

## A · Boolean functions, secret sharing and prediction

### [CRY-01-A01 · Worst-case inner-product extraction with biased seeds in four regimes](entries/A01/README.md)

At three bits the entropy numbers can coincide with a quantum side-information example. The side-information models differ. The classical argument separates affine planes from affinely independent four-point supports.

The pointwise min-entropy constraint implies its average analogue. A bound derived only for that smaller class need not hold for every source satisfying the average constraint.

The four-point sets in dimensions three through five have two bias spectra. Test the upper envelope at reciprocal capacity breakpoints and between them. The tabulated expression is twice the distance. A pointwise posterior bound is stronger than an average guessing bound.

[Paper](entries/A01/A01.pdf) · [Proof locations](entries/A01/REVIEW.md) · [References](entries/A01/REFERENCES.md) · [Execution details](entries/A01/CHECKS.json)

### [CRY-01-A02 · Classical and quantum gaps in three-bit privacy amplification](entries/A02/README.md)

Cardinality is fixed before comparing singleton weights. The classical budget is an average. The quantum examples use normalized Bloch vectors, with the dimension restriction counted separately.

The classical Walsh and one-qubit optimizations have different feasible sets. The attaining quantum measurement needs both positivity and normalization of all effects.

Seed independence is joint with the source and all side information. With classical information the three-point set and its complement occur with their natural weights. The seven qubit biases have equal squared magnitudes. A one-dimensional side system gives the unassisted value.

[Paper](entries/A02/A02.pdf) · [Proof locations](entries/A02/REVIEW.md) · [References](entries/A02/REFERENCES.md) · [Execution details](entries/A02/CHECKS.json)

### [CRY-01-A03 · Four-party thresholds under weak privacy and binary classification](entries/A03/README.md)

Conditioning on the common view precedes the reduction to four participants. The ordered-support search and the clause-tree certificate use different normalizations. The anonymous-model attribution is retained.

The four-symbol upper bound is prior work. For the lower bound use ordered supports, two branches at each split and all projection clauses. The malformed-data controls test rejection as well as acceptance.

The lower bound needs the full ternary impossibility tree and the upper bound needs the four-symbol interpolation. Fixing the first shares leaves the four surviving players with the required lower threshold. The anonymous lower bound of Bogdanov and Chen has a separate domain.

[Paper](entries/A03/A03.pdf) · [Proof locations](entries/A03/REVIEW.md) · [References](entries/A03/REFERENCES.md) · [Execution details](entries/A03/CHECKS.json)

### [CRY-01-A04 · Erasure prediction curves for fair secrets on seven and eight bits](entries/A04/README.md)

The Bernstein comparison can use a different dominating row on each leaf of the certified subdivision. A single truth table establishes only attainment. Coverage uses both the sorting reduction and the exhaustive profile counts.

Independent revelation, also independent of the input, is essential. A single coin deciding between full and zero revelation gives bias $`p`$ for every balanced sign. The separate attainment calculation for the second row does not replace exhaustive optimality.

An attaining truth table provides one row. Optimality also requires coverage of every profile, including 293 at dimension seven and 56,257 at dimension eight. The majority comparisons quantify over the whole probability interval.

[Paper](entries/A04/A04.pdf) · [Proof locations](entries/A04/REVIEW.md) · [References](entries/A04/REFERENCES.md) · [Execution details](entries/A04/CHECKS.json)

### [CRY-01-A05 · An infinite separation from odd functions and balanced halfspaces](entries/A05/README.md)

A large-dimension statement along multiples of four gives no eight-bit cutoff. The finite checker tests the odd-family envelope on both intervals before accepting its enumeration.

The finite strict comparison at the indicated rational point and the large-dimension exchange estimate use different arguments.

In the variable $`x=p/(1-p)`$ the profile difference is proportional to $`x^2(1-6x^2+2x^4)`$. It changes sign before $`p=1/2`$. Revealing all coordinates together or none would instead give the same score for every balanced function.

[Paper](entries/A05/A05.pdf) · [Proof locations](entries/A05/REVIEW.md) · [References](entries/A05/REFERENCES.md) · [Execution details](entries/A05/CHECKS.json)

### [CRY-01-A06 · Optimal perturbation by one opposite-sign swap of majority](entries/A06/README.md)

Exactly one exchange is made under a permutation-invariant mask independent of the input. When the endpoints lie in the same face their contributions cancel. Repeated exchanges would need control of the changed function.

Uniform marginal reveal probabilities alone do not give the symmetry used in the last step. The mask is independent of the signs and invariant under coordinate permutations.

An edit toward the boundary can be compared separately on each mask. Identifying all boundary points subsequently requires permutation symmetry. The later stability identity makes the stronger assumption of independent coordinate retention.

[Paper](entries/A06/A06.pdf) · [Proof locations](entries/A06/REVIEW.md) · [References](entries/A06/REFERENCES.md) · [Execution details](entries/A06/CHECKS.json)

### [CRY-01-A07 · Critical perturbations of Gaussian stability for majority](entries/A07/README.md)

The odd-level spectral formula and the fixed-correlation asymptotics have different quantifiers. The floating-correlation estimate uses the natural logarithm. Endpoints must be handled before taking a ratio.

The moving-correlation estimates involve a different limit from the fixed-correlation calculation. The erasure result provides a guaranteed radius.

For majority of three, revealing exactly one uniformly chosen coordinate gives bias one half. The marginal retention probability is one third, yet the independent-erasure estimate cannot be applied to this mask law. The fixed and varying correlation limits are separate.

[Paper](entries/A07/A07.pdf) · [Proof locations](entries/A07/REVIEW.md) · [References](entries/A07/REFERENCES.md) · [Execution details](entries/A07/CHECKS.json)

### [CRY-01-A08 · A conditional spectral bound for affine threshold functions](entries/A08/README.md)

The erasure premise is Kamath, Kumar and Manurangsi's revised conjecture. Fang and Wang supply the homogenization. The target is the dimension-free constant in O'Donnell's Conjecture 5.3. The argument does not establish fixed-dimensional extremality.

The conditional implication assumes independent retention and the stated Gaussian erasure conjecture. The supplementary program tests twenty lifts and sixty exact erasure comparisons. These finite checks leave the premise open.

For three-bit majority, a mask exposing exactly one random coordinate gives bias $`1/2`$. Independent retention with the same marginal gives $`10/27`$. The conditional Fourier implication uses the latter model, which the finite lift checks cannot establish universally.

[Paper](entries/A08/A08.pdf) · [Proof locations](entries/A08/REVIEW.md) · [References](entries/A08/REFERENCES.md) · [Execution details](entries/A08/CHECKS.json)

### [CRY-01-A09 · Biased-seed extraction with quantum side information of arbitrary dimension](entries/A09/README.md)

Matrix Parseval is applied on the support with a weighted norm. The dimension may vary in the optimization even though each realization has finite dimension. A fixed entropy number does not specify the side-information model.

Compute on the support of the average state and deduct the zero-frequency term. The anticommuting construction certifies an achievable dimension.

The whitening step subtracts the constant coefficient before applying Cauchy–Schwarz. Allow zero seed weights, keep the joint independence assumption and use unsmoothed entropy. The stated side dimension is a sufficient realization.

[Paper](entries/A09/A09.pdf) · [Proof locations](entries/A09/REVIEW.md) · [References](entries/A09/REFERENCES.md) · [Execution details](entries/A09/CHECKS.json)

### [CRY-01-A10 · The constant-field conjecture in the secret-sharing appendix](entries/A10/README.md)

Simple roots after the substitution allow a local Laurent-series expansion. The resulting embedding gives no bound of degree $`d`$ for the global splitting field. The finite-field estimate is an independent reproof with the prior result identified.

The geometric input follows from Adams and Hyde, Proposition 6.1. Retain the tame-characteristic condition and the restriction on repeated-root shifts. The derivation is independent.

The counting statement holds for fixed degree and sufficiently large field under the stated divisibility and leading coefficient assumptions. Over the field of five elements the fourth degree example shows why divisibility alone cannot give the asymptotic conclusion.

[Paper](entries/A10/A10.pdf) · [Proof locations](entries/A10/REVIEW.md) · [References](entries/A10/REFERENCES.md) · [Execution details](entries/A10/CHECKS.json)

## R · Secret-key rates, source models and quantum side information

### [CRY-01-R01 · One-way key thresholds for four-letter and Latin-square sources](entries/R01/README.md)

The one-way positivity threshold $`x=1/3`$ corresponds to $`t=1/4`$. Marginal channel simulation starts at $`x=1/2`$. In the four-letter normalization divide these two values of $`x`$ by eight.

Verify the endpoint quadratic form before interpolating. The interpolation uses an independent flag available to Eve.

The weak auxiliary construction gives an achievable second-order coefficient. Distinguish the strict one-way positivity region below one third from the channel simulation regime starting at one half.

[Paper](entries/R01/R01.pdf) · [Proof locations](entries/R01/REVIEW.md) · [References](entries/R01/REFERENCES.md) · [Execution details](entries/R01/CHECKS.json)

### [CRY-01-R02 · Closed form for intrinsic information of Latin-square sources](entries/R02/README.md)

Below unit cross weight the optimal construction can erase the flags without making the classes independent. Pooling a fraction $`1/x`$ of each cross label yields independent classes in the pooled slice for $`x\ge1`$.

The two within-class entropy terms cancel. At zero parameter the stated merging weight is one. Positivity of intrinsic information alone gives no positive-rate conclusion.

The posterior class table can be asymmetric. A binary symmetric entropy identity would omit a correction term. The zero-cross case follows by continuity. A positive intrinsic-information bound alone does not imply a positive key rate.

[Paper](entries/R02/R02.pdf) · [Proof locations](entries/R02/REVIEW.md) · [References](entries/R02/REFERENCES.md) · [Execution details](entries/R02/CHECKS.json)

### [CRY-01-R03 · A covariance criterion for positive two-way key rates](entries/R03/README.md)

If the crossed ratio vanishes, strict overlap gives a nonempty common support. Already one paired block has a positive sum of pointwise minima. The general tilted-law estimate also permits zero variance.

This is a covariance formulation of the rectangle criterion of Gohari, Günlü and Kramer. The reverse implication can increase the blocklength.

The reverse tilt starts with a strict overlap inequality. Pairing the two orders centers the tilted log ratio. If its variance is zero the concentration step is immediate, but the strict inequality is still required.

[Paper](entries/R03/R03.pdf) · [Proof locations](entries/R03/REVIEW.md) · [References](entries/R03/REFERENCES.md) · [Execution details](entries/R03/CHECKS.json)

### [CRY-01-R04 · Reducing the high-noise zero-rate question to a uniform 14-cell source](entries/R04/README.md)

Public mixing transfers a lower-noise construction with coefficient $`(1+x)/(1+y)`$. The threshold normalization gives equal cell weights after filtering. This transfer alone does not decide the critical point.

Public simulation implies that positive rate at $`y`$ gives positive rate at $`x`$ when $`x\le y`$. The reverse implication can fail. The two local filters separately prove equivalence of positivity between the critical four-letter source and the uniform fourteen-cell source.

At order one, parameter zero gives a shared private bit and parameter one gives independent observations. This rules out a converse to the noise monotonicity implication. At the four-letter critical point, both local retention filters are needed for equivalence.

[Paper](entries/R04/R04.pdf) · [Proof locations](entries/R04/REVIEW.md) · [References](entries/R04/REFERENCES.md) · [Execution details](entries/R04/CHECKS.json)

### [CRY-01-R05 · Minimum size of a positive-rate witness at high noise](entries/R05/README.md)

The coordinate deletion step and the orbit count have different roles. The column inequalities still have to hold on every representative. The restriction to deterministic processing on the specified side is essential.

Disjoint deterministic lists are required on the designated side. The one- and two-copy exclusions and the arbitrary-length five-word exclusion apply to the uniform fourteen-cell presentation.

Coordinate deletion may merge two different words. In the remaining four-word case the integer mass bound forces unit active entries if the tables overlap. The orbit count does not cover arbitrary long tables with real weights.

[Paper](entries/R05/R05.pdf) · [Proof locations](entries/R05/REVIEW.md) · [References](entries/R05/REFERENCES.md) · [Execution details](entries/R05/CHECKS.json)

### [CRY-01-R06 · Further exclusions using codewords, weights and small supports](entries/R06/README.md)

The swap symmetry splits the curvature test into a sum and a difference sector. Orbit counting reduces the workload but the required semidefinite comparisons must still be checked in the stated model.

Two- and three-copy common supports of six equally weighted words have no positive quadratic direction in the test. The conclusion does not extend by continuity to every finite-amplitude overlap model.

The single-copy strict witness stops at the square-root threshold. A common six-word support with equal weights tests curvature under a restricted perturbation. It leaves finite-amplitude overlapping filters open.

[Paper](entries/R06/R06.pdf) · [Proof locations](entries/R06/REVIEW.md) · [References](entries/R06/REFERENCES.md) · [Execution details](entries/R06/CHECKS.json)

### [CRY-01-R07 · Computability of the critical noise for a fixed number of words](entries/R07/README.md)

The square root variable is nonnegative. The missing-letter deletion argument starts only at $`\sqrt2`$. A separate single-coordinate witness handles lower noise, including support sizes two and three.

Below $`\sqrt 2`$ a one-coordinate test already separates the laws. Only at or above this threshold does the deletion argument bound length by $`S(m,4)`$. This distinction matters when $`m=2`$ or $`3`$.

At support size two and parameter one a light and a heavy letter with the same label give a strict one-coordinate witness, although the partition count is zero. The separate low-noise branch is therefore necessary.

[Paper](entries/R07/R07.pdf) · [Proof locations](entries/R07/REVIEW.md) · [References](entries/R07/REFERENCES.md) · [Execution details](entries/R07/CHECKS.json)

### [CRY-01-R08 · Information revealed by a public interactive transcript](entries/R08/README.md)

The transcript bound uses the factorization at a fixed message prefix under the coarse conditioning. Coarsening each party separately preserves the needed independence. The endpoint $`a=1/8`$ corresponds to $`x=1`$.

The fixed public history leaves a rectangular event conditional on the auxiliary word. The message-by-message argument assumes the stated leakage restriction.

Fix the public prefix before applying the rectangle decomposition. The conditional information budget is charged to the specified speaker during discussion. The original local observations remain available for extraction.

[Paper](entries/R08/R08.pdf) · [Proof locations](entries/R08/REVIEW.md) · [References](entries/R08/REFERENCES.md) · [Execution details](entries/R08/CHECKS.json)

### [CRY-01-R09 · Two-way simulation for partitions and finite group quotients](entries/R09/README.md)

The supporting hyperplane reduces the posterior mixture to at most the label count. In the reverse group simulation the public index is already determined by the degraded record.

The two-way simulation uses normality and recovery of the public randomness. The intrinsic-information identity has a broader partition hypothesis.

The lower convex envelope at the uniform label law uses at most one posterior per dimension plus one. Bidirectional simulation additionally needs normality and recovery of the public offset from the degraded record.

[Paper](entries/R09/R09.pdf) · [Proof locations](entries/R09/REVIEW.md) · [References](entries/R09/REFERENCES.md) · [Execution details](entries/R09/CHECKS.json)

### [CRY-01-R10 · Coherent quantum lifts of four-letter sources and local dimension reduction](entries/R10/README.md)

Keep the norms of the three-coordinate vectors when forming the outer products. A normalization change would alter the spectrum. The state comparison alone yields no unrestricted classical key-rate conclusion.

The trace-one mixture has weights $`(x+\sqrt2)/2`$ and $`(x-\sqrt2)/2`$ before division by $`1+x`$. At $`x=2`$ a heavy diagonal entry is $`1/12`$. Projection separability assumes that the removed line lies within one class.

Averaging the four projectors in each sign branch gives the half factors in the weights. At parameter two the heavy diagonal is $`1/12`$. Excluding within-class lines leaves cross-class lines outside that argument.

[Paper](entries/R10/R10.pdf) · [Proof locations](entries/R10/REVIEW.md) · [References](entries/R10/REFERENCES.md) · [Execution details](entries/R10/CHECKS.json)

### [CRY-01-R11 · A pairwise criterion for multiletter sources with quantum side information](entries/R11/README.md)

All cut factors are strictly positive and at most one. A cut separates either zero or two pairs in a triple. Conditional on acceptance, $`r^m`$ is the error odds and $`r^m/(1+r^m)`$ is the probability.

The criterion assumes diagonal symmetrizability and a binary-cut product representation. C223 tests a separate obstruction. It does not verify the general criterion.

At unit overlap the overlap factor remains constant. Pairwise criticality also leaves directed cycle obstructions possible. Rescaling the three-symbol example cannot repair the imbalance between products in opposite directions.

[Paper](entries/R11/R11.pdf) · [Proof locations](entries/R11/REVIEW.md) · [References](entries/R11/REFERENCES.md) · [Execution details](entries/R11/CHECKS.json)

### [CRY-01-R12 · A directed-cycle criterion for asymmetric flags](entries/R12/README.md)

First check zero error cells on two-cycles before taking logarithms. The potential argument handles all cycles for the stated equivalence. Positive key from a violation is asserted for lengths two and three.

The criterion requires a common diagonal flag and an ordered flag on each error. Only the stated short violating cycles yield the positive-rate conclusion here.

Treat zero edges before taking ratios. Summing all rank-one slices with Hölder's inequality permits splitting the diagonal mass. The four-cycle obstruction alone excludes separability and zero intrinsic information, leaving distillability undecided.

[Paper](entries/R12/R12.pdf) · [Proof locations](entries/R12/REVIEW.md) · [References](entries/R12/REFERENCES.md) · [Execution details](entries/R12/CHECKS.json)

### [CRY-01-R13 · Critical zero-rate certificates and a five-symbol obstruction](entries/R13/README.md)

A binary cut restricts to either a constant partition of a triple or a split of type one plus two. The squared overlap competes with the crossed ratio. The conditional error probability includes the acceptance denominator.

Mishra and Senthilkumar give the arithmetic-mean estimate in Eq. (S20). Applying Cauchy–Schwarz to the component sum in Eq. (S21) gives the geometric mean. Lemma S5 addresses a critical three-symbol case. The five-letter obstruction persists under tensor powers of the full source and leaves key positivity undecided.

With unit diagonal weights and directed masses two and one half, the arithmetic and geometric means are $`5/4`$ and one. This distinguishes the intermediate pair estimates. The five-letter obstruction concerns powers of the full source. Each four-letter restriction retains its own tensor certificate.

[Paper](entries/R13/R13.pdf) · [Proof locations](entries/R13/REVIEW.md) · [References](entries/R13/REFERENCES.md) · [Execution details](entries/R13/CHECKS.json)

## L · Local state discrimination and simultaneous guesses

### [CRY-01-L01 · Binary local simultaneous state discrimination for any number of players](entries/L01/README.md)

A common threshold simultaneously attains the two feasible unanimous masses. Averaging and then fixing the threshold uses one common binary target with resources independent of the input.

A common uniform threshold attains both binary marginal extrema. Fixing it uses the specified prior. There is no general quantum-input conclusion.

A shared random threshold simultaneously reaches the two all-agree inequalities pointwise. Fixing the threshold preserves the prior-weighted guarantee. The reduction assumes a common binary target and the stated independence of resources.

[Paper](entries/L01/L01.pdf) · [Proof locations](entries/L01/REVIEW.md) · [References](entries/L01/REFERENCES.md) · [Execution details](entries/L01/CHECKS.json)

### [CRY-01-L02 · Optimal certificates and robustness for binary simultaneous guessing](entries/L02/README.md)

The invariant perturbation problem allows averaging joint linear-program variables. Simultaneous input symmetry need not allow either party to discard its own local letter. This distinction leaves the exact nonsignalling orbit argument intact.

Only a minimum cut is guaranteed to avoid an internal arc of capacity two. Cutting the source arcs costs at most one. The perturbation estimate controls individual marginals.

Cutting source arcs costs at most one, while an internal arc costs two. Arbitrary finite cuts can include an internal arc. The capacity comparison is valid for minimum cuts. Symmetry reductions act on joint variables.

[Paper](entries/L02/L02.pdf) · [Proof locations](entries/L02/REVIEW.md) · [References](entries/L02/REFERENCES.md) · [Execution details](entries/L02/CHECKS.json)

### [CRY-01-L03 · Simultaneous parity guessing for arbitrary player and copy counts](entries/L03/README.md)

The even-parity action has two local orbits. After reduction, constant outputs and shifted parity outputs require separate checks. The conclusion uses the specified noise symmetry and independence assumptions.

The parity formula permits correlated noise. The finite cutoff derived from the support dimension uses independent identically distributed columns.

Even translations reduce each response to the local parity. Correlated noise is allowed in the finite formula. The support-dimension cutoff concerns independent, identically distributed columns.

[Paper](entries/L03/L03.pdf) · [Proof locations](entries/L03/REVIEW.md) · [References](entries/L03/REFERENCES.md) · [Execution details](entries/L03/CHECKS.json)

### [CRY-01-L04 · Finite cutoffs under general classical noise](entries/L04/README.md)

Independent and identically distributed copies yield a binomial number of nondeterministic components. The mixture can give positive weight to lengths below the eventual cutoff. Conditioning on locations preserves this residual term.

Under the stated local support assumptions, eventual success is one half exactly when the target has zero conditional mean given the common component. A disconnected observation graph can satisfy this condition.

If the players see complementary fair bits, player labels give two components. A target agreeing with the first bit with probability three quarters gives six-copy success $`65/128`$. Merging identically named vertices would erase this advantage.

[Paper](entries/L04/L04.pdf) · [Proof locations](entries/L04/REVIEW.md) · [References](entries/L04/REFERENCES.md) · [Execution details](entries/L04/CHECKS.json)

### [CRY-01-L05 · Finite cutoffs for noncommuting or entangled quantum inputs](entries/L05/README.md)

The coefficient lower bound is $`49/64-1/64-1/4=1/2`$. The inverse construction also needs the partial-trace normalization. The noncommuting example and the entangled example test distinct properties.

The local preparation equations require positivity as well as correct traces. Full rank of each marginal alone does not ensure the hypotheses.

Full-rank marginal states do not imply a full-rank joint state. A common noise bit can preserve an advantage at every finite length. The four-copy threshold uses both the explicit simulation and lower bounds at smaller lengths.

[Paper](entries/L05/L05.pdf) · [Proof locations](entries/L05/REVIEW.md) · [References](entries/L05/REFERENCES.md) · [Execution details](entries/L05/CHECKS.json)

## H · Hidden ports and finite verification games

### [CRY-01-H01 · Optimal finite interaction for families of hidden anomaly sets](entries/H01/README.md)

Outside the forced set the background law is unchanged. Ordered messages reveal no call times. Termination is required against deviations. An infimum over finite caps need not be attained at a prescribed cap.

A hard cap guarantees the infimum. Announcing a maximal member first may require a common branch in that protocol. The shared-port example attains the value with no simulator queries despite two incomparable maxima.

Fix public history before splicing private tapes. When two singleton alternatives demand disjoint perfect views, every bounded simulator still has a common all-ones branch. The optimum in this hard-cap model may therefore be an infimum.

[Paper](entries/H01/H01.pdf) · [Proof locations](entries/H01/REVIEW.md) · [References](entries/H01/REFERENCES.md) · [Execution details](entries/H01/CHECKS.json)

### [CRY-01-H02 · Exact asymptotics and computable constants for hidden chains](entries/H02/README.md)

No mixture of stationary policies attains the optimum in the exceptional game. Changing the final decision suffices. Under the explicit root repetition restriction the new lower coefficient exceeds the unrestricted value by $`32/35445`$.

C061 covers 236 games. S025 verifies all 368, including the other 132. Mixtures of stationary policies suffice in 367. In the exceptional game a final change lowers the leading coefficient from $`704/501`$ to $`352/255`$. The enumeration uses only two specified rate vectors.

The leading term for each fixed prior need not be continuous at the boundary. Optimize its continuous extension. In the exceptional three-port game no mixture of stationary policies attains the optimum. Changing only the final decision suffices to reduce the coefficient from $`704/501`$ to $`352/255`$.

[Paper](entries/H02/H02.pdf) · [Proof locations](entries/H02/REVIEW.md) · [References](entries/H02/REFERENCES.md) · [Execution details](entries/H02/CHECKS.json)

### [CRY-01-H03 · Hit counts and fractional covers of hidden sets](entries/H03/README.md)

The comparison with two singleton alternatives and the separate one with three use different families. The strict comparison uses simulator caps. The general fixed-error estimate counts the sum of both budgets.

For one informed prover the cap guarantees some error strictly below one. With two singleton alternatives, $`q=1/2`$ and simulator cap one, weighted Cauchy–Schwarz gives worst-case null acceptance at least $`1/2`$. Three isolated holders have a different information structure.

Weight the simulator's all-ones paths separately by the queried port. Their square-root overlap is at least the square root of the background probability. The null lower bound uses the common simulator and perfect completeness for both alternatives.

[Paper](entries/H03/H03.pdf) · [Proof locations](entries/H03/REVIEW.md) · [References](entries/H03/REFERENCES.md) · [Execution details](entries/H03/CHECKS.json)

### [CRY-01-H04 · Adaptive lists for one hidden anomaly position](entries/H04/README.md)

The list objective uses a known prior and one exceptional location. Extending first-message equality to full simulation requires the correct-branch submeasure to be dominated by the target law.

The rank update telescopes under the maximizing query rule. The distance identity concerns the prescribed first message.

The dynamic program uses unnormalized surviving masses. It remains valid at zero priors and ties. A point-target total variation calculation fixes only the first message. The remaining fields require conditional simulation.

[Paper](entries/H04/H04.pdf) · [Proof locations](entries/H04/REVIEW.md) · [References](entries/H04/REFERENCES.md) · [Execution details](entries/H04/CHECKS.json)

### [CRY-01-H05 · Exact simulation of full views from finite statistical experiments](entries/H05/README.md)

Equal sampling laws are merged first. A positive exponential moment of the stopping time is an existence condition. The uniform cap test also uses a common submeasure for every observable symbol.

Apply the pairwise conditions only when $`A_i\subseteq A_j`$, from $`i`$ to $`j`$. Disjoint point masses admit copying. A hard cap also requires common output submeasures for the observable letters.

Pairwise support intersections may coexist with an empty total intersection. For targets uniform on each two-element subset of a three-element set, a letter possible under all inputs has no common nonzero submeasure. The hard cap then fails.

[Paper](entries/H05/H05.pdf) · [Proof locations](entries/H05/REVIEW.md) · [References](entries/H05/REFERENCES.md) · [Execution details](entries/H05/CHECKS.json)

### [CRY-01-H06 · Layered sets, local balance and adaptive recursion](entries/H06/README.md)

Minimal sets start on the first level and covers skip no levels. Equal sizes within each level convert local balance into a retention probability. Without balance the prefix of the chain can matter.

Local balance suffices for the size-based recursion. For children of a five-port root a different query distribution and matching prior yield coefficient $`1/2`$ even though uniform retention $`2/5`$ is impossible.

In the five-port example the hit probability, survival after a zero and optimal survival are different quantities. The layer recursion also assumes that covers do not skip levels and that all elements of a given level have equal set size.

[Paper](entries/H06/H06.pdf) · [Proof locations](entries/H06/REVIEW.md) · [References](entries/H06/REFERENCES.md) · [Execution details](entries/H06/CHECKS.json)
