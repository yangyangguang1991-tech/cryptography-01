# F03 / Mathematical review

Sample regimes for malicious verifiers with comparable budgets

[Statement](F03.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Minimizing the larger of two budgets allows the numerical caps to differ. The endpoint of disjoint supports is handled separately. The individual-prover simulation in the shared proof knows the observed role.

Write $`B=\max\{M,S\}`$. If $`B=o(k^{2/3})`$, both branches of the positive-interior lower bound dominate $`B`$. At near distance zero, $`B\sqrt B\gtrsim k`$ gives the same power. Enlarging the verifier budget also enlarges the class of deviations.

The relative-interior polynomial argument needs the far threshold below one. Ignored real draws still contribute to the degree.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [134 · Separate sample budgets for honest verification and malicious-verifier simulation of statistical distance](papers/sample-budgets/main.pdf)

[TeX source](papers/sample-budgets/main.tex)

[Lines 65 to 106](papers/sample-budgets/main.tex#L65-L106)  
A separate simulator for each hardwired tape pair can be chosen in advance. Averaging then gives one four-stream test. Pinning the second law to a point leaves a binary relative entropy cost of order one over M per draw.

[Lines 108 to 125](papers/sample-budgets/main.tex#L108-L125)  
Each certified row law is bounded pointwise by $`1+k/N`$ times the smoothed first-row law on its side. For $`s`$ independent row choices on each side the product loss is $`(1+k/N)^{2s}`$. Cross-openings bind outside the union over every possible query pair. The first disclosed query covers every potential intersection.

[Lines 127 to 172](papers/sample-budgets/main.tex#L127-L172)  
Separate the disjoint endpoint before using the quadratic estimate. Truncated Poisson counts can lose only overflow probability. The two empirical differences are independent after splitting.

[Lines 174 to 221](papers/sample-budgets/main.tex#L174-L221)  
The convolutions give an even trigonometric polynomial in the angle. Substitution need not preserve evenness in the mass variable. Shifted factorial moments control its truncation. The squared-count check is needed before bounding the conditional variance.

[Lines 224 to 297](papers/sample-budgets/main.tex#L224-L297)  
Poisson sampling uses unnormalized weights. The four small interpolation nodes make the fourth moments summable uniformly in degree.

[Lines 298 to 352](papers/sample-budgets/main.tex#L298-L352)  
Apply moment cancellation only at zero or one actual hit. The heavier common component supplies a denominator at two hits. At disjointness the loss of full support forces the separate estimate.

Further derivation in this text  
[Line 117](papers/sample-budgets/main.tex#L117) · [Line 119](papers/sample-budgets/main.tex#L119) · [Line 121](papers/sample-budgets/main.tex#L121)

## [011 · General Tolerant Farness Verification with Both Verifier and Prover Privacy](papers/both-privacy/main.pdf)

[TeX source](papers/both-privacy/main.tex)

[Lines 73 to 135](papers/both-privacy/main.tex#L73-L135)  
Replacing the preparation leaves the base decision and binding lemmas in force. Tiny masses and rank rounding together lose at most one eighth of the gap.

[Lines 137 to 246](papers/both-privacy/main.tex#L137-L246)  
The opposite orientations use distinct pads and the same verifier bit. The affine sharing simulation preserves one evaluation by an invertible translation. The other prover's private coin string stays uniform even given the observed shared tape.

[Lines 249 to 354](papers/both-privacy/main.tex#L249-L354)  
Enumerate contexts before revealing the actual labels. Preinput masks must be common across contexts. End relaying before binding. If binding holds and every extracted guess fails the threshold, each repetition has a rejecting pair in its fixed records. Each independent check finds a rejecting pair with probability at least $`1/16`$. The probability that all $`R`$ checks pass is at most $`(15/16)^R`$.

[Lines 356 to 436](papers/both-privacy/main.tex#L356-L436)  
Keep the observed parties' coins and all unused samples. A dummy zero guess can be reconciled with any output via the independent field masks.

[Lines 438 to 521](papers/both-privacy/main.tex#L438-L521)  
The variance-sensitive Bernstein and Chernoff bounds agree in order with the relative entropy converse, including disjointness.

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

## [061 · Five-Round Honest-Verifier Statistical Zero Knowledge for General Tolerant Farness Verification](papers/five-rounds/main.pdf)

[TeX source](papers/five-rounds/main.tex)

[Lines 73 to 171](papers/five-rounds/main.tex#L73-L171)  
The ceiling in the decision corresponds exactly to a strict lower-tail event. A joint guess may depend on the entire batch, but conditional on that batch the hidden bits are independent.

[Lines 173 to 229](papers/five-rounds/main.tex#L173-L229)  
One conflicting opening fixes a full challenge vector. Compare postcommitments only at the same label string. Extract the earlier values over all contexts before invoking the label bound.

[Lines 231 to 314](papers/five-rounds/main.tex#L231-L314)  
The nonbit filter vanishes off the binary subfield. Two visible evaluations determine the slope translation and the full output polynomial is fixed using its constant term.

[Lines 316 to 407](papers/five-rounds/main.tex#L316-L407)  
All passing pairs imply one consistent virtual computation. The independent queries act on fixed extracted data.

[Lines 409 to 488](papers/five-rounds/main.tex#L409-L488)  
Uniform replies and forced opening pads preserve the joint view conditional on a successful true guess. The relay does disclose information to the provers.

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

## [130 · Compiling a bounded sampling verifier by private reference tables](papers/reference-tables/main.pdf)

[TeX source](papers/reference-tables/main.tex)

[Lines 83 to 90](papers/reference-tables/main.tex#L83-L90)  
The smoothed empirical law loses at most sk/N in verifier value. The pointwise comparison with the product law is needed for two separate closeness tests.

[Lines 93 to 97](papers/reference-tables/main.tex#L93-L97)  
Each pair sees two random evaluations of a quadratic, and two evaluations plus the public constant determine the final sharing.

[Lines 100 to 104](papers/reference-tables/main.tex#L100-L104)  
The commitments must bind all simultaneous openings to a fixed record before the question. Conditioning on both early challenges would invalidate the uniform bound for one mask.

[Lines 106 to 109](papers/reference-tables/main.tex#L106-L109)  
Clarified the conditional law when the second commitment is delayed, including malformed queries, first openings and arbitrary scheduling. The fixed-distance ordinary test is Theorem 1.2 of Diakonikolas et al. The verifier needs effective finite bounds for the enumeration.

Further derivation in this text  
[Line 85](papers/reference-tables/main.tex#L85) · [Line 93](papers/reference-tables/main.tex#L93) · [Line 107](papers/reference-tables/main.tex#L107)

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

The two budgets may have different constant factors. The cap on deviating verifiers remains the verifier budget. We do not require the same numerical cap for the simulator. Changing $`a`$, $`e`$ or confidence with $`k`$ requires the separate inequalities and their constants. No simultaneous time optimum is claimed. The relative-interior polynomial argument needs the far threshold below one. Ignored real draws still contribute to the degree.

## Scope of the verification

The optimum minimizes $`B=\max\{M,S\}`$ over feasible pairs. Only the verifier cap $`M`$ restricts deviations. Under exact simulation, $`S=M`$ forces an ordinary test with $`2M`$ samples. Corollary 3.3 of Canonne, Jain, Kamath and Li then gives an obstruction for sufficiently small fixed positive thresholds.

## Model and boundary checks

An artificial tape specifies a deviation, so its simulator may vary with the tape. It must work uniformly over far pairs. The exact-case argument takes degrees in free mass coordinates only after eliminating the final mass of each law. The ignored record consumes the entire equal budget.

## Additional checks

After bounding both budgets by their maximum, the term k squared divided by the squared cap forces the cubic balance. At zero near distance the k over square-root cap inequality gives the same exponent. Disjoint alternatives use the separate birthday estimate.

### [sample-budgets](papers/sample-budgets/main.tex)

Multiplication raises the sharing degree to four, requiring degree reduction with public consistency checks. The first valid request covers all fields that may be opened in both directions. The other request determines the actual intersection. The union bound must include both challenge orientations and the ordered pair of questions.

### [both-privacy](papers/both-privacy/main.tex)

The XOR mask is fresh for each label context. In failure coordinates Bernstein applies above the honest far mean and the lower binomial tail applies below the near mean. The inequality between the gap and twice the baseline failure parameter holds also at the disjoint endpoint.

### [fixed-layers](papers/fixed-layers/main.tex)

The address encoding gives $`2^r\le 2(l+1)`$. For fixed $`m`$ the product $`2^{mr}`$ is polynomial in the bit length $`l`$ of a bucket index. Finite tapes separately approximate uniform sampling on the original layers. The private tape and the independent pad choices are included in the simulated distribution.

### [common-label](papers/common-label/main.tex)

In a product of centered pairs, an isolated pair averages to zero with the order of the other operators unchanged. The surviving products on twice the moment index in pairs involve at most three times that index in distinct labels. Taking the moment root preserves the stated probability dependence.

### [quantum-soundness](papers/quantum-soundness/main.tex)

Conditional Jensen bounds the absolute type bias under an arbitrary near law. Exchanges at fixed size produce a monotone binomial test, which supplies uniform slack before the cell approximation. Coupling m draws loses at most m times the cell diameter.

### [five-rounds](papers/five-rounds/main.tex)

All ten pairs must check local shares and consistent broadcasts to force the same quadratic reconstruction. Four bits reduced modulo ten give every pair probability at least one sixteenth. The extraction argument fixes the relevant views before the final disclosure.

### [reference-tables](papers/reference-tables/main.tex)

A first completed opening reveals a fresh uniform share conditional on the public view. A second opening of the same pair fixes its complement. For each fixed secret the two evaluations at distinct nonzero points are jointly uniform. The secret and both evaluations uniquely determine the quadratic polynomial. The intersection condition is needed for interleaved opening requests.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C020 | quantum | Routine | Pass | [Replay](repro/receipts/quantum/check.py.txt) |
| C021 | layers | Routine | Pass | [Replay](repro/receipts/layers/check.cjs.txt) |
| C022 | weights | Routine | Pass | [Replay](repro/receipts/weights/check.cjs.txt) |
| C023 | budgets | Routine | Pass | [Replay](repro/receipts/budgets/check.py.txt) |
| S003 | [Program](proofs/examples/run.py) | Supplementary | Pass | [Replay](repro/receipts/F03-run.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Exact example

Check quadratic sharing over the field of eight elements for all secrets and pairs of nonzero evaluation points. Check the smoothed-row factor and its product on a finite count grid. Verify the degree obstruction on univariate slices and the constant confidence slack. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.
