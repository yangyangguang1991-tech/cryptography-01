# Q12 / Mathematical review

Finite optimization for arbitrary sign graphs on one side

[Statement](Q12.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The graph records one receiver's signs. Sorting Clifford monomials bounds the algebra dimension by $`2^K`$, and the decomposition at the other receiver uses one common marginal. Zero-weight labels can be discarded.

Reordering a word in the signed menu costs only scalar signs. Each generator then occurs at most once, giving at most $`2^K`$ ordered monomials. The purification must be common to all questions. Reduction to second-order cones uses the separate multipartite and within-part prior assumptions.

The block decomposition can use a single purification. In a single part the empty sign word coincides with its negative and contributes only once.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [144 · Fixed signs and an exact cone program](papers/signed-menus/main.pdf)

[TeX source](papers/signed-menus/main.tex)

[Lines 81 to 91](papers/signed-menus/main.tex#L81-L91)  
The twisted multiplication is associative by bilinearity. Applying the regular matrices to the identity vector proves faithfulness. A single purification realizes all decompositions of the marginal.

[Lines 93 to 104](papers/signed-menus/main.tex#L93-L104)  
Central products fix the signs within a part. The averaged generator has coefficient $`1/\sqrt{n_h}`$ relative to the normalized reflection. Conjugations generate all joint-sign flips, ensuring equal block ranks in the attaining representation. The trace norm in each complementary block reduces to a rank-one product. At a singleton part the zero off-diagonal causes no division.

## [124 · Clifford monogamy with a qubit receiver and bounds in arbitrary Clifford rank](papers/qubit-receiver/main.pdf)

[TeX source](papers/qubit-receiver/main.tex)

[Lines 74 to 107](papers/qubit-receiver/main.tex#L74-L107)  
Inactive signs give a field anticommuting with all active terms. The Cauchy cost is the number of active labels.

[Lines 111 to 157](papers/qubit-receiver/main.tex#L111-L157)  
Check the projected trial before squaring and keep the ordered anticommutator.

[Lines 159 to 226](papers/qubit-receiver/main.tex#L159-L226)  
The three-direction maximum occurs at equal weights or one large coordinate with two small ones. Both endpoint estimates are strict.

[Lines 228 to 277](papers/qubit-receiver/main.tex#L228-L277)  
Inverting the commutant Laplacian requires the traceless block.

[Lines 310 to 418](papers/qubit-receiver/main.tex#L310-L418)  
The Cayley inverse acts on the compressed range. The scalar reduction uses simultaneous spectra only for X and A, after bounding the error operators. The scalar intervals meet at one third.

## Boundary of the claim

The graph signs are part of the input to this reduction. The special multipartite formula uses uniformity inside parts. This supplies no finite-dimensional algorithm for unrestricted pairs of menus.

## Scope of the verification

The extra Clifford factors cancel the commutation sign across parties and restore the prescribed signs within the restricted menu. Routing the block label requires unrestricted output space.

## Model and boundary checks

Two added sign systems cancel their commutation phases. Purifying a single state realizes the decompositions simultaneously, and broadcasting the block label uses unrestricted output dimension. Within-part weights remain equal even for a graph with one part.

## Additional checks

Sorting products of reflections produces at most $`2^K`$ signed basis choices up to scalar. In each finite matrix block, a common purification realizes all decompositions of the marginal by question. The extra within-part symmetry is required for the cone reduction.

### [qubit-receiver](papers/qubit-receiver/main.tex)

Checked the off-diagonal commutator cancellation and the factor two for complex Clifford coefficients. Odd equatorial menus must start at three. A singleton would have rank-one directional covariance and could not give the two equal nonzero eigenvalues.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C167 | weighted | Routine | Pass | [Replay](repro/receipts/weighted/verify-local-graph.py.txt) |
| C168 | weighted | Routine | Pass | [Replay](repro/receipts/weighted/verify-weighted-axes.py.txt) |
| C169 | weighted | Routine | Pass | [Replay](repro/receipts/weighted/verify-weighted-graph.py.txt) |
| C170 | cones | Routine | Pass | [Replay](repro/receipts/cones/cones.py.txt) |
| C171 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/qubit-receiver.cjs.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
