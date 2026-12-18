# Q10 / Mathematical review

Asymptotically optimal bounds with a dimension constraint on one side

[Statement](Q10.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Every readable flag contributes to the dimension budget. Vanishing optimal advantage does not require each strategy to have zero signed bias.

The condition $`b^2\log b=o(\sqrt K)`$ controls the upper error. The lower construction for fair encryption needs at least two output dimensions to store the sign. A scalar output gives joint bias zero, even though the growth condition holds.

Dimension counts every readable flag. In the scalar fair-input case optimal bias vanishes even though deliberately opposite answers have negative bias.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [161 · Clifford sums controlled by the trace of their coefficient squares](papers/trace-control/main.pdf)

[TeX source](papers/trace-control/main.tex)

[Lines 88 to 132](papers/trace-control/main.tex#L88-L132)  
The transposed matrix unit in the auxiliary action makes its commutator with the block matrix vanish. The first nonzero component of a highest weight vector gives the bound.

[Lines 134 to 215](papers/trace-control/main.tex#L134-L215)  
The phase has two values according to parity. Two separate projection ranges require their joint span.

[Lines 217 to 260](papers/trace-control/main.tex#L217-L260)  
Telescoping one block against a tail avoids a second logarithmic sum.

[Lines 276 to 384](papers/trace-control/main.tex#L276-L384)  
The rectangular Gram is real. Embed the columns together before applying the Hermitian estimate. Both fourth-root diagonal subtractions improve the upper bound. Taking the ceiling leaves the factor two in the choice of k.

[Lines 386 to 439](papers/trace-control/main.tex#L386-L439)  
The semigroup drops have squared trace sum bounded by the dimension. Polarizing adjacent scales leaves the product of two drops. After division by the squared scale count the expense has power five thirds in that count. With the stated fourth-power scale ratio the smoothing remainder decays exponentially in the log of inverse bias.

## [037 · A gap-free estimate for anticommuting monogamy with one finite-dimensional receiver](papers/dimension-bound/main.pdf)

[TeX source](papers/dimension-bound/main.tex)

[Lines 90 to 122](papers/dimension-bound/main.tex#L90-L122)  
The Poisson mean is half the semigroup time. Compression of the trial costs two diagonal corrections and a quadratic term bounded by spectral calculus.

[Lines 124 to 194](papers/dimension-bound/main.tex#L124-L194)  
Take the rank bound before antisymmetrizing the entry matrix. The squared drops of a monotone scalar orbit sum to at most one and handle the coincident times.

[Lines 196 to 243](papers/dimension-bound/main.tex#L196-L243)  
The squared-prior measure controls coefficient norms while the original prior determines the generator. Centering the tuple costs a variance term absorbed when the number of averaging times is at least twice the dimension.

## [044 · Entropy along a random unitary semigroup and a cubic logarithmic dimension bound for monogamy](papers/entropy-bound/main.pdf)

[TeX source](papers/entropy-bound/main.tex)

[Lines 64 to 113](papers/entropy-bound/main.tex#L64-L113)  
The entropy increment controls the cost of changing the density in the variance estimate. Right halves at each bisection are disjoint.

[Lines 117 to 164](papers/entropy-bound/main.tex#L117-L164)  
Stack all increments first so the trace has no time-count loss.

[Lines 167 to 230](papers/entropy-bound/main.tex#L167-L230)  
Revealing the suffix in reverse order yields a martingale. The two triangular parts are estimated by conditional future energy.

[Lines 232 to 271](papers/entropy-bound/main.tex#L232-L271)  
The cubic trace expansion costs 36, 12 and 16 times the dimension. The resulting dyadic bound is summable in norm. With m of order log K over log log K the remaining squared relative error has one square root of a logarithm.

Further derivation in this text  
[Line 118](papers/entropy-bound/main.tex#L118) · [Line 164](papers/entropy-bound/main.tex#L164)

## [138 · Sequential measurements and sharp leading bounds for the Clifford monogamy game](papers/sequential-entropy/main.pdf)

[TeX source](papers/sequential-entropy/main.tex)

[Lines 105 to 144](papers/sequential-entropy/main.tex#L105-L144)  
Omitting the current label gives the trial its two commutation properties. The diagonal corrections use the product of the original and squared-prior laws.

[Lines 146 to 193](papers/sequential-entropy/main.tex#L146-L193)  
The transcript includes settings. The simulated coin keeps the conditional output law and discarding the prefix gives the difference of the two weighted operators. The two blocks account for the factor four.

[Lines 195 to 220](papers/sequential-entropy/main.tex#L195-L220)  
The projection energy of the geometric sum is at most linear in time. Balancing it against inverse square root error gives the cubic criterion.

[Lines 222 to 261](papers/sequential-entropy/main.tex#L222-L261)  
Schmidt truncation controls probability by the square root of discarded mass.

## Boundary of the claim

The upper bound also holds with a free referee state. In that model a top eigenstate and constant answers attain the benchmark even at dimension one. In encryption, any input-dependent classical flag contributes to the dimension. Dimension counts every readable flag. In the scalar fair-input case optimal bias vanishes even though deliberately opposite answers have negative bias.

## Scope of the verification

With total dimension one there is no input-dependent record. The optimal joint success is $`1/2`$ and the bias is zero. For eventual dimension at least two the copied sign supplies the lower bound. The free-state game has a different scalar case.

## Model and boundary checks

A scalar receiver in the fair game has success one half. The asymptotic comparison requires dimension at least two eventually, even along subsequences. The relative error combines a chain-rule term and a dimension term.

## Additional checks

For a growing receiver of total dimension at least two both relative error terms vanish in the stated regime. The fair encryption and free referee models have different scalar endpoints.

### [trace-control](papers/trace-control/main.tex)

The trace is unnormalized. Separating real and imaginary coefficient parts costs a factor two after squaring. The bound on a single Clifford sum extends to the stacked application by Hermitian dilation, without assuming convergence of a tuple of sums.

### [entropy-bound](papers/entropy-bound/main.tex)

At each bisection depth the right halves are disjoint, so their entropy charges sum to at most log b. Halving the time grid produces the required squared differences, and both halves of the Hermitian dilation contribute to the trace bound 2b/M.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C162 | example | Routine | Pass | [Replay](repro/receipts/example/q10.py.txt) |
| S026 | [Program](proofs/example.py) | Supplementary | Pass | [Replay](repro/receipts/S026-recalculation.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
