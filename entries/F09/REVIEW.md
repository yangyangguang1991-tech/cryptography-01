# F09 / Mathematical review

Communication overhead from both complete random tapes

[Statement](F09.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The fixed-schedule lower bounds apply separately to the two links. For variable length the sum of the two losses must be strictly below the gap. The local binary trees have no auxiliary timing signal.

Minimality of $`J`$ gives a strictly positive previous-degree gap. Changing the opposite-port law uses the testing power of the entire simulated view, including shared coins. For variable lengths the sum of the two losses must fit in the one gap. Two separate strict inequalities do not imply this.

The fixed schedule has separate replacement budgets. A variable-length total must charge their sum to one gap.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [125 · The cost of simulating a prover's random tape in interactive verification of statistical distance](papers/random-tapes/main.pdf)

[TeX source](papers/random-tapes/main.tex)

[Lines 65 to 107](papers/random-tapes/main.tex#L65-L107)  
Shared and private coins in the simulated view allow replay of fixed tables. The testing gap must exceed the error charge for each fixed-schedule estimate. In the variable-length sum it must exceed both charges together.

[Lines 109 to 157](papers/random-tapes/main.tex#L109-L157)  
Redraw opposite heights conditionally. The tilt reverses the odds only at sampled interior addresses. Concavity averages the testing errors and a first deviation witnesses inconsistency of the old transcript.

[Lines 159 to 206](papers/random-tapes/main.tex#L159-L206)  
After fixing tapes and seeds, use the rectangle entropy estimate to remove light addresses and sum branches before normalization.

[Lines 209 to 227](papers/random-tapes/main.tex#L209-L227)  
Omitting a shared pad or private posterior coins permits the shorter examples with pair-specific strategies.

## [165 · One round of farness verification costs two addresses per effective sample below disjointness](papers/two-addresses/main.pdf)

[TeX source](papers/two-addresses/main.tex)

[Lines 64 to 91](papers/two-addresses/main.tex#L64-L91)  
Truncate overflow at the disjoint endpoint for honest-path budgets.

[Lines 93 to 121](papers/two-addresses/main.tex#L93-L121)  
Drop the commuting effects first. The non-hit rows are disjoint and at least twice the moment index divided by one plus the sample count must hit.

[Lines 123 to 150](papers/two-addresses/main.tex#L123-L150)  
Freeze separate local strategies on normalized inputs. Estimate the endpoint loss before conditioning.

[Lines 151 to 179](papers/two-addresses/main.tex#L151-L179)  
The shorter question leaves at most total budget minus twice its length for replies. Sum geometrically and average the errors with the question weights. Distinct light factors center.

[Lines 180 to 188](papers/two-addresses/main.tex#L180-L188)  
Elevate the combined acceptance and rejection curves before compactness.

## [081 · Communication and feedback in interactive farness verification with prior entanglement](papers/interaction/main.pdf)

[TeX source](papers/interaction/main.tex)

[Lines 65 to 98](papers/interaction/main.tex#L65-L98)  
For each fixed tape, causal question trees cover the possible paths. Add both directional inequalities to the universal question bounds for degree one below the threshold and absorb the logarithm of excess reply length.

[Lines 100 to 123](papers/interaction/main.tex#L100-L123)  
A full transcript gives a posterior factorization. Entropy tails control address hits. The Bernstein normalization holds in the sum.

[Lines 125 to 171](papers/interaction/main.tex#L125-L171)  
Distinct cumulant blocks can share indices. Ordered row registers keep the assignments. One side fixes an index for the norm gain without permuting operators on that side.

[Lines 173 to 192](papers/interaction/main.tex#L173-L192)  
Weight heights before removing endpoints and conditioning to cancel interior signs.

[Lines 194 to 248](papers/interaction/main.tex#L194-L248)  
Regularize by the inverse advice count only after conditioning on the existence of a tree giving that transcript. Drop the opposite effect before integrating light bits.

[Lines 250 to 272](papers/interaction/main.tex#L250-L272)  
Two tapes must overlap at all marked addresses. Marginal weights sum to one. Bounded constant and affine polynomials suffice only for testing degrees one and two.

## [052 · Sharp two-link bounds with unrestricted feedback via tests of reduced polynomial degree](papers/feedback/main.pdf)

[TeX source](papers/feedback/main.tex)

[Lines 64 to 118](papers/feedback/main.tex#L64-L118)  
Invert the exterior coordinates of hypergeometric elevation on each side of the split. Splitting in half gives strict slack on the interior. The convolution signs determine the support inequalities.

[Lines 121 to 141](papers/feedback/main.tex#L121-L141)  
With one extra trial the alternating sum cancels the two interior terms and leaves positive even offsets. The derivative can switch only from positive to negative, which reduces the minimum to the endpoints.

[Lines 145 to 176](papers/feedback/main.tex#L145-L176)  
The high Bernstein constraints and ordinary degree bound must hold on the same displaced curves. The diagonal limit preserves both. The reciprocal cubic gives strictness at degree three.

## [071 · An interactive communication lower bound by conditioning on groups of sample addresses](papers/grouped-samples/main.pdf)

[TeX source](papers/grouped-samples/main.tex)

[Lines 63 to 104](papers/grouped-samples/main.tex#L63-L104)  
Charge the question bound once when adding links.

[Lines 106 to 132](papers/grouped-samples/main.tex#L106-L132)  
With at least twice the group size minus one active indices, one party fixes a whole group. Keep the cumulant partition ordered.

[Lines 133 to 171](papers/grouped-samples/main.tex#L133-L171)  
Complete Vandermonde windows kill the alternating term. A cut window uses its last even offset.

[Lines 173 to 215](papers/grouped-samples/main.tex#L173-L215)  
Partition each tape event before conditioning on the actual answer. The removed masses have a geometric bound.

[Lines 217 to 276](papers/grouped-samples/main.tex#L217-L276)  
Split source choices and signs before bounding absolute coefficient errors. Diffuse nodes use restricted moments. At terminal nodes both tapes match at the fixed slots and all marked addresses.

[Lines 278 to 289](papers/grouped-samples/main.tex#L278-L289)  
Account for absolute discarded mass separately to retain positivity.

[Lines 291 to 355](papers/grouped-samples/main.tex#L291-L355)  
On one more point than the number of zero moments, the Vandermonde kernel has dimension one. The sign condition is equivalent to odd gaps. Rechecked the degree-five example with six samples and parameters 0.6, 0.9, 0.072 and 0.5.

[Lines 359 to 428](papers/grouped-samples/main.tex#L359-L428)  
The appendix takes the moment on the parent node. Sum spectral weights by depth and absorb the logarithmic cost in the second inequality.

## [064 · Simultaneous proofs of distribution farness using fixed Hamming layers](papers/fixed-layers/main.pdf)

[TeX source](papers/fixed-layers/main.tex)

[Lines 67 to 109](papers/fixed-layers/main.tex#L67-L109)  
Given the observed letters, posterior independence and monotonicity justify coordinatewise comparison. Rounding loses at most twice the accuracy per draw.

[Lines 111 to 172](papers/fixed-layers/main.tex#L111-L172)  
The hidden offsets for the two decoded addresses are independent. The simulator retains the verifier tape and draws the comparison messages uniformly. Only the coupling argument conditions on correct fingerprints.

[Lines 174 to 235](papers/fixed-layers/main.tex#L174-L235)  
Complementary character representatives cause no extra moment below the cutoff. Drop rare selectors with their actual marginal mass.

[Lines 237 to 286](papers/fixed-layers/main.tex#L237-L286)  
The relative entropy of two time blocks averages to at most twice the selector surprise divided by the number of times. This supplies the second factor of selector mass.

[Lines 288 to 299](papers/fixed-layers/main.tex#L288-L299)  
The strict inequality in the thinning optimization supplies approximation slack.

Further derivation in this text  
[Line 303](papers/fixed-layers/main.tex#L303)

## [020 · Private index selection with one common label and a bound on higher Fourier degrees](papers/common-label/main.pdf)

[TeX source](papers/common-label/main.tex)

[Lines 62 to 93](papers/common-label/main.tex#L62-L93)  
Side-specific padding creates no extra common key. Separate shifts make the matched positions uniform. Only that shared pair has correlated masks.

[Lines 96 to 129](papers/common-label/main.tex#L96-L129)  
The selector is nonnegative with mass at most one even at zero intersection. Equality matrices have unit factorization norm.

[Lines 131 to 157](papers/common-label/main.tex#L131-L157)  
The two hidden signs force two odd blocks. Small degrees use the recurrence, high degrees a split-pair cancellation.

[Lines 159 to 199](papers/common-label/main.tex#L159-L199)  
In the ordered moment expansion any isolated edge annihilates the term. Counting repeated endpoints allows summing over rare selectors without assuming a trace. The degree-two contraction is a separate step.

Further derivation in this text  
[Line 63](papers/common-label/main.tex#L63)

## [123 · One simultaneous round for private farness verification with commuting-operator soundness](papers/quantum-soundness/main.pdf)

[TeX source](papers/quantum-soundness/main.tex)

[Lines 68 to 132](papers/quantum-soundness/main.tex#L68-L132)  
The upper bound is for commuting measurements with signed layer kernels. The index weights need a product decomposition with bounded total cost.

[Lines 134 to 162](papers/quantum-soundness/main.tex#L134-L162)  
The closest contraction exists by weak compactness. Vary it with defect square root D. Project onto the cyclic space using its commutant projection to isolate the residual. The finite alphabet bounds normalized effects on the support.

[Lines 164 to 191](papers/quantum-soundness/main.tex#L164-L191)  
In the ordered moment a centered pair disjoint from every other pair averages to zero by independence. A single endpoint of multiplicity one need not suffice. Spectral calculus is used separately for the moment inequality.

[Lines 195 to 244](papers/quantum-soundness/main.tex#L195-L244)  
The two adjoint orders play different roles. The good column sum is bounded by one and the rough row sum by the dimension factor. Replace opposite factors in that order before commuting them.

[Lines 246 to 315](papers/quantum-soundness/main.tex#L246-L315)  
Conditional on the verifier coins the hidden uniform string still masks the selector. Exactly one pair of slots coincides, so the remaining slots disclose no extra bit.

[Lines 318 to 346](papers/quantum-soundness/main.tex#L318-L346)  
The common kernel contracts variation and the two cell perturbations cost at most twice the sample count times the diameter. The converse requires a single simulator per alphabet and a uniform error criterion.

Further derivation in this text  
[Line 319](papers/quantum-soundness/main.tex#L319) · [Line 342](papers/quantum-soundness/main.tex#L342)

## [143 · How many samples can a short transcript use? A converse for farness verification](papers/short-transcripts/main.pdf)

[TeX source](papers/short-transcripts/main.tex)

[Lines 66 to 102](papers/short-transcripts/main.tex#L66-L102)  
Freeze the strategy at the far endpoint. Each oracle choice precedes its symbol, so the product is a likelihood even under adaptation. Acceptance and rejection sum coefficientwise to one.

[Lines 104 to 133](papers/short-transcripts/main.tex#L104-L133)  
At a fixed transcript the tape and signs are independent. Dropping conditioning coordinates decreases average divergence. Optimizing the exponential times the degree power gives the stated heavy-hit factor.

[Lines 135 to 162](papers/short-transcripts/main.tex#L135-L162)  
On distinct addresses light factors integrate to one. Lagrange interpolation controls normalization error and clipping. The indicated exponent balances the replacement and hit terms.

[Lines 164 to 207](papers/short-transcripts/main.tex#L164-L207)  
Perturb the promises except at exact equality, check both hidden-mass normalizers and integrate the true adaptive likelihood.

[Lines 209 to 233](papers/short-transcripts/main.tex#L209-L233)  
Use the posterior before restricting to the shorter side. Charge the weighted endpoint loss before conditioning. Add both decision polynomials and send the alphabet size to infinity before increasing the height cap.

[Lines 234 to 281](papers/short-transcripts/main.tex#L234-L281)  
At disjointness the all-correct event is the full power support at the far endpoint. A fair role swap keeps the local mixture unchanged. The geometric approximation and tape errors fit the claimed decreasing budget. At fixed sample count the logarithm of the selector cost is little-oh of the logarithm of the bucket range.

## [102 · Exact optimal simulation error at finite sample budgets for positive near thresholds](papers/optimum-error/main.pdf)

[TeX source](papers/optimum-error/main.tex)

[Lines 60 to 104](papers/optimum-error/main.tex#L60-L104)  
Positive masses give the strict inequality at c. Substitution in the supporting affine line yields the identity relating the target loss, intercept and slope.

[Lines 106 to 125](papers/optimum-error/main.tex#L106-L125)  
Rounding the marker fraction down increases the required residual bias. This gives a valid reweighting even with no markers.

[Lines 127 to 165](papers/optimum-error/main.tex#L127-L165)  
With randomized support an unseen name has a substantial chance of being unsupported. A reversed marker is detected with its marker probability. Distinct adaptive reports still expose a sample without replacement. The test statistic stays in the unit interval using the bound of one half on the intercept.

[Lines 169 to 184](papers/optimum-error/main.tex#L169-L184)  
Concentration fixes the limiting split fraction and the slope decays exponentially. Strict slack is used for the upper approximation.

## [095 · Masked origin guesses and the loss of one polynomial degree](papers/masked-origin/main.pdf)

[TeX source](papers/masked-origin/main.tex)

[Lines 64 to 83](papers/masked-origin/main.tex#L64-L83)  
Multiaffinity reduces the comparison of product posteriors to Boolean vertices. Thinning the optimal guesses establishes monotonicity.

[Lines 85 to 129](papers/masked-origin/main.tex#L85-L129)  
The alternating coefficient eliminates both split terms. The derivative of the left ratio has at most one sign change. Perturb an even offset and preserve strict vertex inequalities below the plateau.

[Lines 131 to 194](papers/masked-origin/main.tex#L131-L194)  
Even products of nonnegative biases prove optimality for the odd block. Coupling even and odd totals reduces exterior slopes to pairs. The derivative of the ratio at the top level has no interior strict maximum.

[Lines 196 to 244](papers/masked-origin/main.tex#L196-L244)  
Separate key collisions from the prescribed matched positions. With the hidden seed averaged, each transcript kernel has zero top Walsh coefficient. The uniform marginal survives the layer approximation.

[Lines 246 to 284](papers/masked-origin/main.tex#L246-L284)  
Condition on one set of masses before centering. On retained tapes every monomial misses a distinct interior site. The resulting degree loss need not survive conditioning on a transcript.

## [174 · A variational formula and certified linear programs for optimal finite-sample zero-knowledge error](papers/variational-formula/main.pdf)

[TeX source](papers/variational-formula/main.tex)

[Lines 64 to 121](papers/variational-formula/main.tex#L64-L121)  
A single reversal law is chosen before any finite reliability distribution. The acceptance table can then depend on that law of types.

[Lines 132 to 171](papers/variational-formula/main.tex#L132-L171)  
The hidden subset size makes both the collision probability and the chance of guessing an unseen supported name vanish. On distinct reports the hidden orientations have the posterior given by sampling without replacement. Take one converging subsequence for the reversal law before passing to a further subsequence for a specified type distribution.

[Lines 173 to 219](papers/variational-formula/main.tex#L173-L219)  
Conditional Jensen gives safety for every frozen assignment. The masked selection takes place before the samples are revealed.

[Lines 223 to 248](papers/variational-formula/main.tex#L223-L248)  
Rounding reliabilities upward preserves the mean constraint. Coarsening a removed type preserves the near constraint. Loss lies in the unit interval, so a variation perturbation is charged once. A fraction equal to the violation divided by slack plus violation restores both inequalities.

## [145 · Optimal simulation error for statistical zero knowledge in distribution farness verification](papers/simulation-exponents/main.pdf)

[TeX source](papers/simulation-exponents/main.tex)

[Lines 67 to 130](papers/simulation-exponents/main.tex#L67-L130)  
Conditional on the latent signs the success bits have the binomial law even with adaptive source choices. Distinct simulator indices keep the posterior factored. The centered diagnostic has range length one. Its monotonicity and a likelihood-ratio split give the dual lower bound.

[Lines 132 to 156](papers/simulation-exponents/main.tex#L132-L156)  
Dyadic errors are superexponential and thinning leaves inverse-square completeness slack.

[Lines 157 to 181](papers/simulation-exponents/main.tex#L157-L181)  
The cutoff location is accurate to a bounded number of atoms. The preceding atom controls rejection at either split endpoint. The slope estimate controls relative error and the logarithmic derivative controls the uniform version.

[Lines 183 to 203](papers/simulation-exponents/main.tex#L183-L203)  
Take a strictly smaller exponent in the converse before passing to the limit. Balance costs a polynomial factor.

[Lines 204 to 209](papers/simulation-exponents/main.tex#L204-L209)  
The disjoint endpoint follows from the near probability of the all-success string.

## [115 · Polynomial communication for private verification of distribution farness with entangled soundness](papers/polynomial-table/main.pdf)

[TeX source](papers/polynomial-table/main.tex)

[Lines 64 to 108](papers/polynomial-table/main.tex#L64-L108)  
Each independent origin is drawn fairly. A coordinatewise mode maximizes the upper-tail event. The loss from tied bins splits between tiny and positive probabilities. Exactly one genuine key collision exists before the uniform shift, and the comparison pad hides its outcome.

[Lines 110 to 146](papers/polynomial-table/main.tex#L110-L146)  
The commutator reads exactly the score coordinate. The masked prefix determines all interior masks. A missing position leaves one independent pad.

[Lines 148 to 171](papers/polynomial-table/main.tex#L148-L171)  
First key replies are uniform. On the second side the unused key is independent even given the tape, and each hash is surjective.

[Lines 174 to 229](papers/polynomial-table/main.tex#L174-L229)  
Normalize on the support before using Parseval. The systematic prefix identifies a unique frequency and the first nonzero coordinate yields independent fresh tail bits.

[Lines 231 to 252](papers/polynomial-table/main.tex#L231-L252)  
A path coefficient may be negative. Replacing its complement by uniform masks bounds the total negative mass by the reciprocal token count times the path count.

## [023 · Commuting-operator soundness and a separation for two-exchange farness verification](papers/commuting-soundness/main.pdf)

[TeX source](papers/commuting-soundness/main.tex)

[Lines 67 to 92](papers/commuting-soundness/main.tex#L67-L92)  
Sequential effects must sum to the same first marginal for all later questions. Averaging unobserved ciphertexts then gives the constant coefficient and the path identities as operator equalities.

[Lines 95 to 121](papers/commuting-soundness/main.tex#L95-L121)  
Apply Parseval to vectors in the common Hilbert space. Each local transcript multiplicity is counted once in the two factors. Substitution of the key length cancels the leading terms.

[Lines 122 to 133](papers/commuting-soundness/main.tex#L122-L133)  
Commutation makes the one-path replacement positive, bounding the negative mass.

[Lines 135 to 146](papers/commuting-soundness/main.tex#L135-L146)  
Translating both pads at the first position is a bijection preserving path frequencies. The decoder translates too, hence the last marginal is uniform. The winning ball has strictly fewer than half the paths.

## Boundary of the claim

The statement permits separately selected classical strategies. Removing shared tape from the simulated view permits a roughly single-address construction. One link alone does not establish the sum.

## Scope of the verification

The simulator must cover all far pairs and retain the shared tape. When timing varies, both local errors enter the available separation.

## Model and boundary checks

In the variable-length comparison both table replacement losses must fit inside the same gap. The replay of the opposite table on the original path uses the shared tape. Removing that resource changes the argument.

## Additional checks

The simulated view includes shared randomness. The opposite-port change of law costs the binomial power term in addition to the simulation error. For variable lengths both such losses must fit into the same residual gap.

### [fixed-layers](papers/fixed-layers/main.tex)

The address encoding gives $`2^r\le 2(l+1)`$. For fixed $`m`$ the product $`2^{mr}`$ is polynomial in the bit length $`l`$ of a bucket index. Finite tapes separately approximate uniform sampling on the original layers. The private tape and the independent pad choices are included in the simulated distribution.

### [common-label](papers/common-label/main.tex)

In a product of centered pairs, an isolated pair averages to zero with the order of the other operators unchanged. The surviving products on twice the moment index in pairs involve at most three times that index in distinct labels. Taking the moment root preserves the stated probability dependence.

### [quantum-soundness](papers/quantum-soundness/main.tex)

Conditional Jensen bounds the absolute type bias under an arbitrary near law. Exchanges at fixed size produce a monotone binomial test, which supplies uniform slack before the cell approximation. Coupling m draws loses at most m times the cell diameter.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C020 | quantum | Routine | Pass | [Replay](repro/receipts/quantum/check.py.txt) |
| C021 | layers | Routine | Pass | [Replay](repro/receipts/layers/check.cjs.txt) |
| C022 | weights | Routine | Pass | [Replay](repro/receipts/weights/check.cjs.txt) |
| C031 | feedback | Routine | Pass | [Replay](repro/receipts/feedback/check.py.txt) |
| C032 | interactive | Routine | Pass | [Replay](repro/receipts/interactive/check.py.txt) |
| C033 | roc | Routine | Pass | [Replay](repro/receipts/roc/check.py.txt) |
| S005 | [Program](proofs/examples/run.py) | Supplementary | Pass | [Replay](repro/receipts/F09-run.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
