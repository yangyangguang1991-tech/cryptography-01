# F14 / Mathematical review

Commitments, private comparisons and two-stage quantum soundness

[Statement](F14.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Soundness allows reliability reports chosen after seeing all samples. For the positive threshold use the optimum-error argument. At zero use the zero-distance paper. The general variational characterization has separate hypotheses.

Check the encoding cost after choosing a geometric bin. The number of bins and the bit length of their indices are different quantities. Opening shares, transmitting pads and providing hash keys all count, and the second exchange may use only the history available at that stage.

The initial comparison string is included in the communication cost. Product tables need independently generated hidden subsets.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [022 · Communication accounting, entangled soundness and independent checks for private farness verification](papers/communication/main.pdf)

[TeX source](papers/communication/main.tex)

[Lines 62 to 86](papers/communication/main.tex#L62-L86)  
Count both sample lists in the verifier view and both message directions, including each of the hash diagonals. Only the comparison length varies beyond the name cost at fixed precision.

[Lines 88 to 145](papers/communication/main.tex#L88-L145)  
The first-state normalization is on the support of the averaged state. The constant Fourier coefficient is the reciprocal token count. Two active blocks supply twice the hash tail length, offsetting the reply count.

[Lines 146 to 159](papers/communication/main.tex#L146-L159)  
A single retained ciphertext has a nonnegative total including the constant coefficient. Use this to pay for negative terms before applying the contextual maximum.

[Lines 161 to 167](papers/communication/main.tex#L161-L167)  
The two finite programs test separate parts of the argument.

## [097 · Model checks for distribution farness and extensions of the sparse-support converse](papers/model/main.pdf)

[TeX source](papers/model/main.tex)

[Lines 56 to 77](papers/model/main.tex#L56-L77)  
Separate the uniform local strategy assumption from the quantifier for the common verifier simulator. Counting all messages includes raw keys, comparison traffic and the last answer.

[Lines 79 to 89](papers/model/main.tex#L79-L89)  
Predraw two independent lists. After the simulated transcript, append only independent suffixes. Adaptive stopping does not inspect those suffixes. Project a finite protocol to its finite decision profile.

[Lines 91 to 105](papers/model/main.tex#L91-L105)  
The angle estimate removes a factor two by minimizing over the radial coordinate. At the chosen growing-budget scale, the energy is of order m over R and the fourth root dominates the needed third moment. The growth condition absorbs exponential factors in m.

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

## [156 · Two exchanges for private verification of distribution farness](papers/staged-test/main.pdf)

[TeX source](papers/staged-test/main.tex)

[Lines 63 to 101](papers/staged-test/main.tex#L63-L101)  
For every nontrivial character at least one table coordinate has nonzero frequency. Parseval bounds the vector coefficients even with entanglement.

[Lines 103 to 147](papers/staged-test/main.tex#L103-L147)  
The geometric grid and tiny ties each lose at most half the resolution. The unique true prefix tag is randomly shifted and the remaining pads mask all other sums.

[Lines 149 to 177](papers/staged-test/main.tex#L149-L177)  
Revealing both split addresses for soundness leaves the conditional hidden-label law unchanged. The two pad lists have exactly one intersection. This provides a coupling for the full transcript including flags.

[Lines 178 to 195](papers/staged-test/main.tex#L178-L195)  
The second exchange has two questions and two replies of table length, explaining the exponential dependence on sample count.

Further derivation in this text  
[Lines 188 to 193](papers/staged-test/main.tex#L188-L193)

## [004 · Logarithmic communication for contextual allocations in statistical zero-knowledge farness verification](papers/allocation-tables/main.pdf)

[TeX source](papers/allocation-tables/main.tex)

[Lines 64 to 121](papers/allocation-tables/main.tex#L64-L121)  
The supremum over assignments is even and separately convex. Successive chords reduce it to a Bernoulli mixture, attained in the supremum by three letters. Two types already distinguish joint-context and fixed-map constraints.

[Lines 123 to 170](papers/allocation-tables/main.tex#L123-L170)  
Capping the difference of grid indices permits a constant set of labels. Independent mask bits make the first comparison uniform.

[Lines 172 to 197](papers/allocation-tables/main.tex#L172-L197)  
Discard small fibers first. In a retained heavy piece fixing another key leaves at most the stated number of completions. Hash seeds are independent and the exceptional path is selected before the origins are revealed.

[Lines 199 to 229](papers/allocation-tables/main.tex#L199-L229)  
The hidden selector survives conditioning on the first messages. Coupling pays for both posterior replacements and restoring the far mean.

[Lines 231 to 243](papers/allocation-tables/main.tex#L231-L243)  
The cap gives the thinning loss. The zero-threshold refinement requires the separate allocation proof.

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

## [051 · Feasibility, simulation and a dyadic converse for private farness verification](papers/feasibility/main.pdf)

[TeX source](papers/feasibility/main.tex)

[Lines 63 to 84](papers/feasibility/main.tex#L63-L84)  
Finite communication gives a finite list of degree-m acceptance polynomials. Binary correctness bits make one common count test. Equality forces the upper tail and its positive derivative.

[Lines 86 to 100](papers/feasibility/main.tex#L86-L100)  
Differentiating one factor leaves m minus one successes to reweight. The sign changes at split minus one, including the split at zero. Removing equal mass from both bulk symbols gives the joint derivative obstruction even at zero near distance.

[Lines 102 to 129](papers/feasibility/main.tex#L102-L129)  
Fix the comparison size first, take the perturbation small and bound the probability of a suboptimal map by the uniform deficit. Each fixed map pair is a rectangle. Orthogonality of prefix martingale increments makes its antisymmetric discrepancy vanish as depth grows.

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

## [079 · Hidden sample positions in one-round zero-knowledge verification of distribution farness](papers/hidden-surplus/main.pdf)

[TeX source](papers/hidden-surplus/main.tex)

[Lines 62 to 86](papers/hidden-surplus/main.tex#L62-L86)  
The converse needs one simulator for all supports at the fixed alphabet size. The smaller support in a restriction is hidden from that simulator.

[Lines 88 to 120](papers/hidden-surplus/main.tex#L88-L120)  
Conditional on the smaller support the larger one is uniform among supersets even after observing the clean stream. The squared inclusion probabilities form a bounded increasing energy in expectation. Telescope all three questions together to select one scale.

[Lines 122 to 151](papers/hidden-surplus/main.tex#L122-L151)  
The disjoint prior detects mismatches. The common target is the actual posterior answer mean, so its two marginal versions are consistent.

[Lines 153 to 188](papers/hidden-surplus/main.tex#L153-L188)  
Uniform halving conditional on the simulator record plants its actual index set. The test statistic has conditional variance at most a quarter of the dispersed energy. The second restriction costs at most one additional simulation error.

[Lines 190 to 252](papers/hidden-surplus/main.tex#L190-L252)  
The overlap vanishes unless the two light index sets meet. The switch of density uses the bounded common mass and an averaged overlap estimate, avoiding any factor growing with the surplus. The three remaining errors have coefficients five, four and four.

[Lines 254 to 283](papers/hidden-surplus/main.tex#L254-L283)  
With bounded budget clipping instead gives three costs of four.

[Lines 285 to 314](papers/hidden-surplus/main.tex#L285-L314)  
The posterior isometry uses moments through degree three. Absolute values followed by normalization incur the sharp elementary distance bound stated here. The joint coupling and two marginal repairs cost five prediction errors.

Further derivation in this text  
[Line 76](papers/hidden-surplus/main.tex#L76) · [Lines 293 to 298](papers/hidden-surplus/main.tex#L293-L298)

## Boundary of the claim

Two exchanges and a longer masked protocol have different timing. A product value for an independent table game is a separate assertion. A bound on a particular opening length is not a protocol-independent optimum. Individual simulation is for a specified role. A common simulator is given the role explicitly.

## Scope of the verification

Both question strings, both replies and the hash seed enter the communication count. The construction has its own soundness model. Individual privacy is given for each specified role. An unlabelled common simulator is outside this claim.

## Model and boundary checks

The count is per port. The hidden origin selects the names actually used. The high-frequency bound must include the first comparison message for the key-length cancellation, and the low-frequency estimate applies along a fixed path.

## Additional checks

Count the hash keys, pads, commitments and openings as well as the comparison indices. The bit length of a geometric bin index grows doubly logarithmically. The timing of the second exchange determines which answers may depend on the first transcript.

### [model](papers/model/main.tex)

A count of complete records and a comparison holding one local algorithm fixed have different quantifiers. The slow-growth estimate uses a positive effective sample budget. Padding an empty stream changes the logarithmic scale by a bounded amount.

### [staged-test](papers/staged-test/main.tex)

In the character expansion a nonzero answer frequency requires a nonempty matched support. Parseval is applied to the product of the selected response operators in the commuting model. Independent stages do not justify adding arbitrary side information.

### [hidden-surplus](papers/hidden-surplus/main.tex)

Halving controls the sum of posterior dispersions over dyadic scales. The comparison of total masses is averaged before applying the overlap estimate. This prevents an exponential factor in the simulation error. Conditional clipping costs half the mean distance by equality of mean masses.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C025 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/polynomial-table.cjs.txt) |
| C026 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/simulation-exponents.cjs.txt) |
| C038 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/communication-1.cjs.txt) |
| C039 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/communication-2.cjs.txt) |
| C040 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/staged-test.cjs.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
