# K19 / Mathematical review

Optimal constants for comparing posterior covariances

[Statement](K19.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The third statistic changes from a conditional joint moment to a product of conditional means. The positive semidefinite comparison is for the specified processing. At $`x=3`$ the two regimes have common factor $`3/2`$.

At $`t=2`$ the second root equation reduces to $`2d^2-7d+3=0`$, whose smaller root is $`1/2`$. This agrees with $`1/t`$. The raw triple uses the conditional joint moment. Replacing it by a product of conditional means would change both the expectation and the matrix inequality.

The third statistic after processing is a product of two conditional means. The sharp comparison is for the specified randomized processing.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [001 · An exponential obstruction to absolute covariance bounds for the four-letter source](papers/absolute-covariance/main.pdf)

[TeX source](papers/absolute-covariance/main.tex)

[Lines 77 to 158](papers/absolute-covariance/main.tex#L77-L158)  
Shown active signs support the light contribution. A hidden sign is required for the heavy covariance. The two supports are disjoint and symmetry bounds the real projections.

[Lines 160 to 223](papers/absolute-covariance/main.tex#L160-L223)  
Fix the light frequency before the heavy one. The chord lower bound and arithmetic-geometric upper bound apply on opposite sides of the reveal threshold. Even length makes the cross moments nonnegative.

[Lines 225 to 267](papers/absolute-covariance/main.tex#L225-L267)  
Average out the second block before taking absolute values. A linear-length parity suffix suppresses the full-record means, and padding preserves the exponential separation.

## [032 · A partial-transpose proof of covariance domination for all powers of a four-letter source](papers/covariance/main.pdf)

[TeX source](papers/covariance/main.tex)

[Lines 67 to 171](papers/covariance/main.tex#L67-L171)  
Expand the partial transpose on shared and private forms. The apparent indefinite term is the transpose of a positive square.

[Lines 173 to 246](papers/covariance/main.tex#L173-L246)  
Telescoping works because both end matrices stay positive under transpose. Product evaluation is across entire words. Strict positivity of the orientation kernel gives the full zero set.

[Lines 248 to 306](papers/covariance/main.tex#L248-L306)  
The private Walsh projections commute with orientation exchange. For unequal noises the determinant is necessary since a negative quadratic loss dominates the fourth-order term.

[Lines 308 to 422](papers/covariance/main.tex#L308-L422)  
Regression and second-moment truncation give separate thresholds. The rare peak has growing second moment despite a bounded first moment.

Further derivation in this text  
[Line 388](papers/covariance/main.tex#L388)

## [093 · A logarithmic inequality at one site and its limits for the four-letter source](papers/logarithmic-test/main.pdf)

[TeX source](papers/logarithmic-test/main.tex)

[Lines 91 to 167](papers/logarithmic-test/main.tex#L91-L167)  
A strict counterexample to the scalar inequality would attain an interior minimum. The common derivatives force the two inputs to coincide. Clearing denominators gives three Bernstein tests on 63 terminal squares.

[Lines 168 to 186](papers/logarithmic-test/main.tex#L168-L186)  
Opposite signs on the shared labels make the logarithms of the two group lower bounds cancel. The logarithms of the actual contributions need not cancel.

[Lines 188 to 225](papers/logarithmic-test/main.tex#L188-L225)  
The rescaled harmonic comparison survives products. The logarithmic comparison fails for a pair of product scores.

[Lines 227 to 269](papers/logarithmic-test/main.tex#L227-L269)  
The fourth moments ensure uniform integrability. Strict concavity applies to the nonconstant limit for every fixed exponent in the open interval.

## [090 · A Lipschitz bound for all tensor powers of the four-letter source](papers/lipschitz/main.pdf)

[TeX source](papers/lipschitz/main.tex)

[Lines 79 to 130](papers/lipschitz/main.tex#L79-L130)  
The active correction averages to zero and its absolute moment is controlled by light energy.

[Lines 132 to 159](papers/lipschitz/main.tex#L132-L159)  
Orthogonality on one revealed side and Bessel's inequality give the squared interaction bound with the other side's energy.

[Lines 161 to 192](papers/lipschitz/main.tex#L161-L192)  
The second trial remains in the threshold interval by the upper slope bound. Subtracting the weights at zero increment is valid by conditional centering. The arithmetic-geometric mean estimate yields the sixth-power condition.

## [075 · A sharp tensor remainder and a harmonic test for the four-letter source](papers/harmonic-remainder/main.pdf)

[TeX source](papers/harmonic-remainder/main.tex)

[Lines 64 to 107](papers/harmonic-remainder/main.tex#L64-L107)  
Check the two endpoint roots and the positive branch of the square root.

[Lines 109 to 176](papers/harmonic-remainder/main.tex#L109-L176)  
Transposition is simultaneous on a whole word. Averaging over light signs removes the residual product term.

[Lines 178 to 248](papers/harmonic-remainder/main.tex#L178-L248)  
The local extremum follows by taking the chord excess and optimizing over the endpoint classes. The small-parameter limit and the class sign give the two sharpness tests.

[Lines 250 to 311](papers/harmonic-remainder/main.tex#L250-L311)  
A single contrast permits the improved coefficient. Higher products use the original bound. Centering the squared residual yields the stated harmonic radius.

## Boundary of the claim

The comparison has a fixed direction between the posterior statistics defined in the proof. Taking absolute values changes the functional and can incur an exponential loss.

## Scope of the verification

Only the designated random processing has the asserted domination. At $`x=3`$ the formulas meet at $`3/2`$. One may not replace the processing by the identity.

## Model and boundary checks

The single-term and multi-term remainders have different bounds. At $`x=3`$ the small root and reciprocal branch both equal one half. The limiting construction establishes the optimal constant without asserting attainment for each parameter.

## Additional checks

At t=2 the second small root is 1/2, which coincides with 1/t. The sharp enlargement concerns the covariance order of the three statistics, where the raw third component is a joint conditional moment and the processed one is a product.

### [covariance](papers/covariance/main.tex)

The telescoping inequality uses a partial transpose on the entire second word. The two real scores can be entangled across their own sites, so a single-site transpose would not suffice. Translating the scores recovers every variance direction by a limit. The imported allocation uses the same residual sign budgets.

### [lipschitz](papers/lipschitz/main.tex)

The four rows have equal mass 2(1+x) before normalization. Shared labels and the thinned private labels together have mass 2/(1+x). Dividing this by four times either inactive orientation probability gives 1/(x-1), as required by the energy estimate.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C093 | global | Routine | Pass | [Replay](repro/receipts/global/check.py.txt) |
| C098 | surrogate | Routine | Pass | [Replay](repro/receipts/surrogate/surrogate_check.py.txt) |
| C099 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/absolute-covariance.cjs.txt) |
| C100 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/lipschitz.cjs.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
