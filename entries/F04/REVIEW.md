# F04 / Mathematical review

Communication near optimal honest-verifier privacy

[Statement](F04.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The boundary randomization determines whether one sample can be removed. The criterion uses a neighborhood of the limiting objective, so reaching a supremum at an isolated point would be insufficient.

For the fractional threshold at count $`j`$, the leading coefficient is proportional to $`\gamma\binom mj-\binom{m-1}j`$. Its cancellation occurs exactly at $`\gamma=(m-j)/m`$. Deletion also needs a feasible shorter test. The budget for the simulation and the restrictions on local strategies belong in the converse.

Strict slack in power does not alone justify removing a trial. The inverse inequality also matters at the integer transition.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [120 · The communication cost of optimal verifier privacy in verification of statistical distance](papers/privacy-cost/main.pdf)

[TeX source](papers/privacy-cost/main.tex)

[Lines 65 to 104](papers/privacy-cost/main.tex#L65-L104)  
The common simulator must be fixed before the reliability law is chosen. The converse assumes a fixed local rule or simulation of both full tapes.

[Lines 106 to 141](papers/privacy-cost/main.tex#L106-L141)  
Revealing the shifted height vector preserves conditional independence and avoids any unique-factorization assumption. Bounded likelihood ratios on the active support permit replay even for separately selected classical tables. Use inward perturbations at positive near distance.

[Lines 143 to 155](papers/privacy-cost/main.tex#L143-L155)  
Sub-square-root sampling makes collisions negligible. A reported unobserved site passes the activity check with probability at most the active fraction. Use one common postprocessing kernel on both laws.

[Lines 157 to 184](papers/privacy-cost/main.tex#L157-L184)  
Every centered site must recur on the second tape. The marginal product experiment bounds the transcript sum by one. Extract the simulator vector before the separate table limits.

[Lines 187 to 270](papers/privacy-cost/main.tex#L187-L270)  
The two-type law matches the required bias after tilting. Test both decisions and the forbidden marker. Equality rules out accepting reversals and fixes the upper counts, leaving the split mean to completeness.

[Lines 272 to 314](papers/privacy-cost/main.tex#L272-L314)  
Uniform deletion cancels the leading coefficient precisely at the stated fraction. The next coefficient is nonzero, and compactness supplies the strict neighborhood. Check the last-segment exception to strict slack.

[Lines 316 to 346](papers/privacy-cost/main.tex#L316-L346)  
For zero near distance the arithmetic-geometric mean gain at the displaced split covers small and large reversal counts separately. The half-size boundary is excluded.

## [051 · Feasibility, simulation and a dyadic converse for private farness verification](papers/feasibility/main.pdf)

[TeX source](papers/feasibility/main.tex)

[Lines 63 to 84](papers/feasibility/main.tex#L63-L84)  
Finite communication gives a finite list of degree-m acceptance polynomials. Binary correctness bits make one common count test. Equality forces the upper tail and its positive derivative.

[Lines 86 to 100](papers/feasibility/main.tex#L86-L100)  
Differentiating one factor leaves m minus one successes to reweight. The sign changes at split minus one, including the split at zero. Removing equal mass from both bulk symbols gives the joint derivative obstruction even at zero near distance.

[Lines 102 to 129](papers/feasibility/main.tex#L102-L129)  
Fix the comparison size first, take the perturbation small and bound the probability of a suboptimal map by the uniform deficit. Each fixed map pair is a rectangle. Orthogonality of prefix martingale increments makes its antisymmetric discrepancy vanish as depth grows.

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

## [179 · A finite-sample distinction at zero near distance in statistical zero-knowledge farness verification](papers/zero-distance/main.pdf)

[TeX source](papers/zero-distance/main.tex)

[Lines 62 to 105](papers/zero-distance/main.tex#L62-L105)  
The thinning endpoint satisfies the supporting-line identity. For a size ratio greater than one half the split lies below the center by order square root of m.

[Lines 107 to 143](papers/zero-distance/main.tex#L107-L143)  
The extra atom pays for reversing signs. Arithmetic versus geometric mean gives an exponential gain for many reversals. For few reversals the exponentially small intercept controls the loss.

[Lines 145 to 194](papers/zero-distance/main.tex#L145-L194)  
At equality continuity forces the count allocation to be optimal on the product support. Swapping a nearly full word and its opposite bounds all log odds away from both endpoints.

[Lines 196 to 230](papers/zero-distance/main.tex#L196-L230)  
The complemented branch changes the reported origin mass. The second positive part is zero near the equality support, while omitted counts save a positive first-order term.

[Lines 232 to 252](papers/zero-distance/main.tex#L232-L252)  
Quantize at a smaller scale than the completeness slack and round downward. Uniform origins under identical inputs enforce size for every fixed path.

## [057 · A finite-transcript obstruction to exact binomial testing with classical or entangled honest provers](papers/finite-transcripts/main.pdf)

[TeX source](papers/finite-transcripts/main.tex)

[Lines 64 to 104](papers/finite-transcripts/main.tex#L64-L104)  
The history factors require an input-independent initial state and commuting local operations including adjoints. This gives a single inner product for all description pairs.

[Lines 106 to 186](papers/finite-transcripts/main.tex#L106-L186)  
Bound coefficients by grouping sample strings and oracle schedules. Forcing a correct symbol on the selected source recovers the joint source-and-acceptance sign. Two common shifts handle zero near threshold.

[Lines 189 to 225](papers/finite-transcripts/main.tex#L189-L225)  
Compactness applies to the finite list of probabilities and coefficients. It requires no closure of an entangled correlation set. Choose one scale before varying n.

[Lines 227 to 255](papers/finite-transcripts/main.tex#L227-L255)  
The vector Fourier estimate bounds each transcript contribution, whereas the ordered lower bound grows harmonically.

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

## Boundary of the claim

The converse uses fixed local algorithms at each alphabet size. For classical strategies selected separately for each far pair, it requires a simulator on each side using the local law and a constant number of opposite samples. Both full-tape simulation errors, including shared coins, must vanish. The endpoint $`a=0`$ requires separate conditions.

## Scope of the verification

Strict feasibility and the finite inequalities control the interior threshold. Pair-dependent honest tables require vanishing errors for both full local tapes with bounded opposite sampling.

## Model and boundary checks

Two independent verifier tapes force every centered coordinate to occur again on the other tape. At a randomized interior boundary, cancel the highest-degree coefficient and then check that the next coefficient remains nonzero.

## Additional checks

Deletion is allowed only when the shorter testing curve retains the required power. The two direction costs add only under the stated local-view hypotheses. The simulation lower bound fixes the call cap before taking the alphabet limit.

### [quantum-soundness](papers/quantum-soundness/main.tex)

Conditional Jensen bounds the absolute type bias under an arbitrary near law. Exchanges at fixed size produce a monotone binomial test, which supplies uniform slack before the cell approximation. Coupling m draws loses at most m times the cell diameter.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C024 | sample-cost | Routine | Pass | [Replay](repro/receipts/sample-cost/check.py.txt) |
| C025 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/polynomial-table.cjs.txt) |
| C026 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/simulation-exponents.cjs.txt) |
| S004 | [Program](proofs/examples/run.py) | Supplementary | Pass | [Replay](repro/receipts/F04-run.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
