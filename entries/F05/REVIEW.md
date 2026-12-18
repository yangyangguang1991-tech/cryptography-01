# F05 / Mathematical review

Finite-communication feasibility and obstructions to equality

[Statement](F05.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Choose the size-constrained binomial optimum with power $`c_*>c`$. Scaling by $`c/c_*<\rho<1`$ leaves positive slack in both size and power. The hidden-tree construction spends exactly the prescribed total number of samples.

Both binomial parameters lie strictly between zero and one, so a count cannot be discarded as a null event. At the power boundary the likelihood-ratio test can have one fractional layer. The obstruction must therefore treat all orientations of that layer. Rounding a test only works with strict slack.

The same local rules are used across inputs at a fixed size. Allowing a separate response table for every pair invalidates the obstruction.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [051 · Feasibility, simulation and a dyadic converse for private farness verification](papers/feasibility/main.pdf)

[TeX source](papers/feasibility/main.tex)

[Lines 63 to 84](papers/feasibility/main.tex#L63-L84)  
Finite communication gives a finite list of degree-m acceptance polynomials. Binary correctness bits make one common count test. Equality forces the upper tail and its positive derivative.

[Lines 86 to 100](papers/feasibility/main.tex#L86-L100)  
Differentiating one factor leaves m minus one successes to reweight. The sign changes at split minus one, including the split at zero. Removing equal mass from both bulk symbols gives the joint derivative obstruction even at zero near distance.

[Lines 102 to 129](papers/feasibility/main.tex#L102-L129)  
Fix the comparison size first, take the perturbation small and bound the probability of a suboptimal map by the uniform deficit. Each fixed map pair is a rectangle. Orthogonality of prefix martingale increments makes its antisymmetric discrepancy vanish as depth grows.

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

## [137 · Nonattainment of the entire binomial testing frontier for separated classical honest provers](papers/separated-inputs/main.pdf)

[TeX source](papers/separated-inputs/main.tex)

[Lines 64 to 124](papers/separated-inputs/main.tex#L64-L124)  
Adaptive schedules are included in the polynomial coefficients. Equality exhausts the size constraint and forces both tails on all strings.

[Lines 126 to 172](papers/separated-inputs/main.tex#L126-L172)  
The likelihood ratios of the remaining trials cross at the split minus one. Two simultaneous mass shifts are admissible even at zero near distance. They give a strictly negative derivative sum without individual signs.

[Lines 174 to 219](papers/separated-inputs/main.tex#L174-L219)  
Fix n first. Finite profiles bound the exceptional mass uniformly as the scale tends to zero.

[Lines 221 to 245](papers/separated-inputs/main.tex#L221-L245)  
The Fourier coefficient has sign reciprocal to the column minus row difference. Rectangle decomposition bounds the sum linearly while the lower bound has a diverging harmonic factor.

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

## [162 · A limit of transferring the full simulator law in one-round verification](papers/transfer/main.pdf)

[TeX source](papers/transfer/main.tex)

[Lines 64 to 96](papers/transfer/main.tex#L64-L96)  
For distinct indices the extra sample law is multilinear only in the unused biases. This example concerns the specified paired family.

[Lines 98 to 135](papers/transfer/main.tex#L98-L135)  
The Taylor remainder is bounded by its endpoint quotient. The fifth power of the second moment gives the required strict rate. The exponential moment estimate is uniform in binary laws. Truncation and pairwise hash collision handle the low-information case. Decoding uses a union bound over the wrong candidates.

[Lines 137 to 149](papers/transfer/main.tex#L137-L149)  
The affine posterior is independent of the hash before the coset test. Its collision bound controls the largest mass. Averaging unused signs gives uniformity on the hash image, with a small rank exception for the full output space.

Further derivation in this text  
[Line 150](papers/transfer/main.tex#L150)

## [147 · The complete one-sample testing boundary with separate classical input descriptions](papers/single-sample/main.pdf)

[TeX source](papers/single-sample/main.tex)

[Lines 62 to 111](papers/single-sample/main.tex#L62-L111)  
The source is selected before the forced symbol. Splitting off the common mass on the near and far pairs gives simultaneous equality for H and L, including at the transition s equal to p. Full support forces equality separately at each symbol.

[Lines 113 to 136](papers/single-sample/main.tex#L113-L136)  
The two opposite forced symbols expose a fixed gap twice L minus twice H. Coupling the tapes with one common second input turns that gap into uniform separation in a separable space of response maps.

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

## [117 · Nonattainment of the entire binomial testing frontier at positive near distance with separate honest inputs](papers/positive-frontier/main.pdf)

[TeX source](papers/positive-frontier/main.tex)

[Lines 64 to 124](papers/positive-frontier/main.tex#L64-L124)  
A fixed response pair yields a finite polynomial. The optimal profile is forced on every nonsplit binary string, giving strict increase of the binomial mean.

[Lines 126 to 162](papers/positive-frontier/main.tex#L126-L162)  
Coupling the other bits across the two continuations handles later changes of source. The weighted difference has the required sign on both sides of the split. The one-source near perturbation needs positive near distance.

[Lines 164 to 193](papers/positive-frontier/main.tex#L164-L193)  
In the crossed pairs the smaller scales disappear after dividing by the leading mass. Finiteness gives a uniform Taylor bound and permits a common tape over all triples. A monochromatic triangle forces one profile into disjoint zero-derivative classes.

## [012 · Nonattainment on the two extreme segments of the binomial testing frontier](papers/boundary-rays/main.pdf)

[TeX source](papers/boundary-rays/main.tex)

[Lines 63 to 101](papers/boundary-rays/main.tex#L63-L101)  
The near reweightings preserve mass and orientation by scaling the difference by a over e. Equality in the two likelihood bounds removes every monomial with an ineligible cell, using full support.

[Lines 103 to 118](papers/boundary-rays/main.tex#L103-L118)  
Compensate transfers within the rows, or transfer simultaneously at zero distance. Euler homogeneity identifies the forced-call derivative with the claimed positive probability.

[Lines 120 to 139](papers/boundary-rays/main.tex#L120-L139)  
Both four-letter inputs have distance exactly e and reverse one cell. Use the same second description and the same other samples. Finite-valued maps on ordinary bit tapes form a separable metric space modulo null sets.

## [086 · A squared lower bound on the transcript count near the binomial testing frontier](papers/leaf-weights/main.pdf)

[TeX source](papers/leaf-weights/main.tex)

[Lines 63 to 104](papers/leaf-weights/main.tex#L63-L104)  
The second prover rescaling by the child-to-parent leaf ratio converts each inverse weight to the same parent coefficient. The first prover uses concatenation. Squaring effects can only decrease the two sums.

[Lines 106 to 121](papers/leaf-weights/main.tex#L106-L121)  
Freeze one external rule at a time. A path of positive forced probability also has positive ordinary probability by full support. Common pruning need only preserve off-diagonal entries. The two rules implement the signed derivative difference.

[Lines 123 to 142](papers/leaf-weights/main.tex#L123-L142)  
Each of the twice-m many matrices contributes at most pi times n times the square root of the leaf count. The harmonic sum gives the squared logarithmic bound.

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

The attainable binary testing curve alone cannot settle equality on general alphabets. The entangled extension requires input-independent initial resources and the stated soundness model. If strategies can depend on the pair, take $`a=0`$, $`e=s=1/2`$, $`m=1`$. A prover can hardwire a maximum-posterior source table and guess the origin of a fair mixture draw. Near identical laws give success $`1/2`$ against any table, and far success is at least $`3/4=B_1(s)`$. This removes the strict boundary in that example.

## Scope of the verification

Choose a finite tree separately at each alphabet size and keep the local rules fixed across pairs. A table selected for the pair can achieve the binary boundary in the one-draw example.

## Model and boundary checks

The same finite response tables must work across inputs. The derivative argument at a binary law tests perturbations toward a third symbol. Choosing a new table for each pair would invalidate the communication comparison.

## Additional checks

Compare the full finite binary experiment with the protocol at both extreme input pairs. Equality would require simultaneous saturation across the oriented sample patterns, which the finite communication obstruction excludes. A test below the boundary can absorb discretization error.

### [transfer](papers/transfer/main.tex)

The rank failure estimate follows by summing over nonzero binary characters. The conditional distribution on a coset can still be far from a fixed prediction. Small failure probability alone does not imply conditional independence.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C025 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/polynomial-table.cjs.txt) |
| C026 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/simulation-exponents.cjs.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
