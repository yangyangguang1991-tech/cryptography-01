# F08 / Mathematical review

Fixed verifier budgets and large-budget limits

[Statement](F08.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

For a random block of input masses the likelihood derivative is first used on a truncated path. Integration precedes removal of the truncation. The simulator error floor depends on the fixed verifier budget.

The exact simulator reproduces both independent training frequency tables and the challenge sequence. The training error controls correctness. The converse truncates the adaptive sampling process before integration by parts.

Truncate the counts before summation by parts and restore them by monotone convergence. Independent training tables cannot be reused as one draw.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [062 · Linear simulation cost for a fixed verifier budget](papers/fixed-budget/main.pdf)

[TeX source](papers/fixed-budget/main.tex)

[Lines 82 to 84](papers/fixed-budget/main.tex#L82-L84)  
The hard verifier cap is fixed before k grows. Joint cheating cannot improve the conditional posterior tail for independent hidden source signs.

[Lines 87 to 98](papers/fixed-budget/main.tex#L87-L98)  
The ordinary block mass derivative has a negative anchor term. Truncating before integration by parts avoids a derivative of an infinite stopping rule.

[Lines 101 to 109](papers/fixed-budget/main.tex#L101-L109)  
Conditioning on the simulator transcript preserves a posterior atom of at least gamma on any unsampled claimed block. On a good path the signs factor because the reported blocks are distinct and queried exactly once. The inverse likelihood expectation is at least one even if the two letters disagree.

Further derivation in this text  
[Line 82](papers/fixed-budget/main.tex#L82)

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

## Boundary of the claim

The two budgets belong to different parties. Joint growth can be sublinear even when a fixed verifier budget forces a linear simulator. With a forced equal split between sampling ports only the stated exponential comparison persists.

## Model and boundary checks

Truncate the reported counts before integration by parts. Pass the two nonnegative counts separately to the limit. The linear lower bound assumes a fixed verifier cap. The exact construction requires a sufficiently large constant cap.

## Additional checks

The small-error threshold depends on the verifier budget. A fixed-budget lower bound permits a different regime when both budgets grow.

### [fixed-budget](papers/fixed-budget/main.tex)

The empirical training loss is bounded by the square root of alphabet size divided by training size, with the ratio inside the square root. Conditional on the challenge letters the origin bits are independent. Truncating counts before differentiating avoids differentiating a random stopping boundary.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C025 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/polynomial-table.cjs.txt) |
| C026 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/simulation-exponents.cjs.txt) |
| C030 | fixed-verifier | Routine | Pass | [Replay](repro/receipts/fixed-verifier/fixed-verifier.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
