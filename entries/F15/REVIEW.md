# F15 / Mathematical review

Cheating beyond entanglement and hidden positions

[Statement](F15.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The second-order rate gap has the sign of $`v^2-a`$. The staged example shows why a particular reduction can fail. Joint answers, nonsignalling strategies and commuting measurements impose different constraints.

The equality $`a=e^2`$ belongs to the converse. The loss $`5\sqrt{13\eta}`$ vanishes with the error only after the fixed-cap truncation and overlap estimates. A constant gap cannot be inferred for every fixed error. The time-ordered example concerns the specified staged test.

Choose the sample budget for the target error before taking alphabet size large. The equality case belongs to the impossibility side.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [116 · A threshold for one-round statistical zero knowledge in distribution farness verification](papers/pooled-questions/main.pdf)

[TeX source](papers/pooled-questions/main.tex)

[Lines 64 to 101](papers/pooled-questions/main.tex#L64-L101)  
The group-product masks are uniform subject to one product, and the formula owners are fixed. Tiny ties and geometric ties cost at most one grid unit together.

[Lines 103 to 133](papers/pooled-questions/main.tex#L103-L133)  
The information gap follows at small noise correlation from the quadratic coefficient. Count possible guesses per syndrome without conditioning on the hidden target. The alternative likelihood has a factored second moment.

[Lines 135 to 180](papers/pooled-questions/main.tex#L135-L180)  
Conditional on a distinct stream the two priors give product posteriors. The centered binomial event avoids multiplying the collision cost by a square root of m.

[Lines 183 to 206](papers/pooled-questions/main.tex#L183-L206)  
Variance comparison can be applied one coordinate at a time given all others. For hidden positions with no extra draws, matched records identify the entire posterior. For a fixed verifier budget the separate sparse-support proof permits more draws.

## [078 · Hidden sample positions in one-round farness verification with a bounded surplus of simulator draws](papers/hidden-positions/main.pdf)

[TeX source](papers/hidden-positions/main.tex)

[Lines 62 to 104](papers/hidden-positions/main.tex#L62-L104)  
A distinct simulator record has the same subprobability under each magnitude. The disjoint prior detects the first unmatched adjusted sign with probability at least one half.

[Lines 106 to 133](papers/hidden-positions/main.tex#L106-L133)  
Removing matched coordinates leaves a nonnegative multilinear density. Each extra factor is bounded by one plus e. Integrating outside J gives the public estimate without a surplus bound.

[Lines 135 to 187](papers/hidden-positions/main.tex#L135-L187)  
The posterior moments agree through degree two after tilting. On the left strip boundary use the square-root derivative. On the right use the pointwise envelope and the exact first moment. The limiting exponent yields the square root of M.

[Lines 188 to 215](papers/hidden-positions/main.tex#L188-L215)  
Normalize by total mass before the two maximal couplings. Clipping uses the same strategy on the altered input.

Further derivation in this text  
[Line 59](papers/hidden-positions/main.tex#L59)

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

## [159 · Nonattainment of the binomial testing boundary at positive near distance and unsplit cutoffs](papers/testing-boundary/main.pdf)

[TeX source](papers/testing-boundary/main.tex)

[Lines 64 to 116](papers/testing-boundary/main.tex#L64-L116)  
Choose the separating likelihood strictly between adjacent ratios. Only the configurations with exactly h minus one other successes contribute to the derivative. Their conditional law is independent of the baseline parameter, so the chosen scaling cancels the linear term.

[Lines 118 to 147](papers/testing-boundary/main.tex#L118-L147)  
A uniform margin preserves orientation and bounds disagreement by the squared skew.

[Lines 149 to 179](papers/testing-boundary/main.tex#L149-L179)  
The two rare coordinates have reversed order, while the remaining reliabilities approach e, strictly larger than the threshold for positive a.

[Lines 181 to 189](papers/testing-boundary/main.tex#L181-L189)  
The forced trajectory has probability of first order in the scale. Fix more inputs than first-prover maps before shrinking that scale.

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

## [132 · Posterior resampling for one-round verification with hidden positions](papers/resampling/main.pdf)

[TeX source](papers/resampling/main.tex)

[Lines 64 to 97](papers/resampling/main.tex#L64-L97)  
Complete the signed stream by fair independent signs. The disjoint and biased inputs and the erasure channel have the correct posterior laws after averaging over the completion.

[Lines 98 to 121](papers/resampling/main.tex#L98-L121)  
The disjoint prior detects mismatches. The residual multilinear density ignores all used coordinates. Average first over the unused signs conditional on the stream and T, then over the stream given Q and T.

[Lines 123 to 139](papers/resampling/main.tex#L123-L139)  
Interpolate the posterior mean at the two channel outputs. Its slope lies in the unit interval. Changing the prior costs at most twice its variation distance after averaging.

[Lines 141 to 145](papers/resampling/main.tex#L141-L145)  
The full Walsh coefficient exceeds the erasure ceiling even after a small full-support perturbation.

## [136 · A transfer of verification scores with hidden sample positions and unrestricted simulator surplus](papers/score-transfer/main.pdf)

[TeX source](papers/score-transfer/main.tex)

[Lines 64 to 89](papers/score-transfer/main.tex#L64-L89)  
Merge local classes only when the entire payoff is unchanged. A factorization with scaled coordinate columns always exists.

[Lines 91 to 125](papers/score-transfer/main.tex#L91-L125)  
Normalize the density at disjoint vertices before extending. Jensen controls the normalization cost for the smaller magnitude. The extension is a probability law on the whole cube.

[Lines 127 to 158](papers/score-transfer/main.tex#L127-L158)  
The squared feature plus the posterior factor needs just three moments per site. Nested conditional means control each marginal discrepancy. The dimension cost comes from replacing Euclidean norm by total variation.

[Lines 160 to 169](papers/score-transfer/main.tex#L160-L169)  
Multilinearity preserves the mean score. The last two losses account for collisions and clipping.

Further derivation in this text  
[Line 58](papers/score-transfer/main.tex#L58)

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

## Boundary of the claim

These are distinct adversarial models. The sparse-support bound permits hidden positions and extra draws for a fixed verifier budget. It gives no corresponding impossibility for ordinary classical or entangled cheaters, or for arbitrary growth of the verifier budget with the domain. The exhibited response is specific to its original protocol.

## Model and boundary checks

Choose the budget after fixing the target error. For a single trial at thresholds zero and one half, the largest far-to-near likelihood ratio is $`3/2`$. A near acceptance cap of $`1/8`$ therefore permits power at most $`3/16`$ in that trial experiment.

## Additional checks

For each prescribed error choose a budget, then keep it fixed as the alphabet grows. The converse also pays for repairing both nonsignalling marginals after the projection steps.

For a fixed record, the multilinear predictor squared has degree at most two in each coordinate. The record likelihood adds at most one. Both priors have moments 1, 0, e squared and 0 in degrees zero through three. The squared prediction error thus transfers exactly before clipping. If the joint predictor and each marginal predictor have mean total variation error at most epsilon, each marginal discrepancy costs at most twice epsilon. Two coupled repairs and the original joint error give a total bound of five times epsilon.

### [hidden-positions](papers/hidden-positions/main.tex)

The disjoint and far experiments can follow the same trajectory with distinct adjusted signs. A mismatch has probability at least one half on the relevant event, which explains the factor two. The surplus budget must remain controlled.

### [score-transfer](papers/score-transfer/main.tex)

The vertex values of the score vector are nonnegative and normalized before multilinear extension. The posterior comparison uses conditional Jensen for the disjoint experiment. The argument keeps losses depending on the actual answer separate.

### [hidden-surplus](papers/hidden-surplus/main.tex)

Halving controls the sum of posterior dispersions over dyadic scales. The comparison of total masses is averaged before applying the overlap estimate. This prevents an exponential factor in the simulation error. Conditional clipping costs half the mean distance by equality of mean masses.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C025 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/polynomial-table.cjs.txt) |
| C041 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/pooled-questions.cjs.txt) |
| S008 | [Program](proofs/examples/run.py) | Supplementary | Pass | [Replay](repro/receipts/F15-run.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Exact example

Compute the one-trial power bound for the two Bernoulli laws. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.
