# K17 / Mathematical review

Smooth duality, required degree and support

[Statement](K17.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The recursion delay is logarithmic in the shifted parameter. Summing the resulting harmonic loss gives a squared-log error. The recursion alone supplies no matching operational witness.

The inner minimum exists by continuity on the compact interval. The finite-difference estimate uses uniform lower bounds on the normalized weights. Passing the polynomial recurrence alone does not give a positive score.

The weight must be continuous and strictly positive. Passing a necessary polynomial test cannot by itself prove positive intrinsic information.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [152 · A uniform obstruction to smooth dual witnesses for the four-letter source at all blocklengths](papers/smooth-witnesses/main.pdf)

[TeX source](papers/smooth-witnesses/main.tex)

[Lines 81 to 135](papers/smooth-witnesses/main.tex#L81-L135)  
Random threshold trials bound the dual from above. Vanishing light energy is equivalent to invariance under each light swap by spanning the marginal space.

[Lines 137 to 177](papers/smooth-witnesses/main.tex#L137-L177)  
Each pair of disjoint subset indices occurs once. The Bessel weights supply the Hilbert--Schmidt bound.

[Lines 179 to 232](papers/smooth-witnesses/main.tex#L179-L232)  
The midpoint comparison keeps the perturbed trial feasible even near an endpoint. Taylor's error is absorbed by the chosen step.

[Lines 234 to 253](papers/smooth-witnesses/main.tex#L234-L253)  
At unit noise use the variance projection directly without dividing by the inactive probability.

## [073 · Sharp leading exponent for a necessary polynomial test and the size of the supports it forces](papers/growth/main.pdf)

[TeX source](papers/growth/main.tex)

[Lines 65 to 137](papers/growth/main.tex#L65-L137)  
The delay controls the loss in log growth. Its contribution to the squared schedule is of order delay times a harmonic sum.

[Lines 139 to 171](papers/growth/main.tex#L139-L171)  
Median monotonicity comes from tilting the same coefficients, and a bounded telescoping sequence gives the two individual degree bounds.

[Lines 173 to 223](papers/growth/main.tex#L173-L223)  
Conditioning one inactive coordinate costs the factor eta. Summing before or after the sign average controls different effective support sizes.

[Lines 225 to 274](papers/growth/main.tex#L225-L274)  
Check Taylor truncation for the derivative as well as the function. The realization cancels by averaging the active signs.

## [034 · Where must a dual witness degenerate? Threshold intervals and exponential blocklength bounds for the four-letter source](papers/degeneration/main.pdf)

[TeX source](papers/degeneration/main.tex)

[Lines 79 to 165](papers/degeneration/main.tex#L79-L165)  
A trial based on Eve's randomized observation upper bounds the conditional minimum. Orthogonality on the inactive signs and summation over nonempty active subsets give exactly the polynomial finite difference.

[Lines 167 to 224](papers/degeneration/main.tex#L167-L224)  
Weighting by squared distance excludes its zero set. Separated good points force reciprocal descent followed by repeated squaring. Integrating the shifted mesh gives the measure bound.

[Lines 226 to 275](papers/degeneration/main.tex#L226-L275)  
In the auxiliary experiment the perturbations preserve positivity. At full exposure the required upper bound would be smaller than the observed absolute increment.

## [128 · A limit of the noisy-revelation recurrence for the four-letter source](papers/recurrence/main.pdf)

[TeX source](papers/recurrence/main.tex)

[Lines 67 to 118](papers/recurrence/main.tex#L67-L118)  
Bernoulli's inequality first gives the fixed-step gain. Monotonicity of the polynomial divided by its argument then covers both extreme ranges of the auxiliary variable. The middle range uses the fixed gain directly.

[Lines 120 to 152](papers/recurrence/main.tex#L120-L152)  
A prefix product survives precisely its matching light contractions. The first two rows and columns cancel, so the synthesized rules give independent fair outputs. The recurrence alone cannot certify dependence.

## Boundary of the claim

This only constrains the specified regular dual class. Passing the necessary hidden-symbol test does not imply positive intrinsic information. Some passing examples admit exact erasure. The eight-label residual violates the finite-difference bound required in the four-letter model.

## Model and boundary checks

Continuity gives a minimum on the compact interval. A weight equal to one except for a downward jump at the midpoint can leave the infimum unattained. The separate eight-label obstruction follows from a residual comparison, independently of this regularity issue.

## Additional checks

The four-letter model has ten raw Eve labels. The eight-label example violates the finite-difference estimate at full exposure by the factor $`128/\rho^{3/2}`$. The label counts alone give no obstruction.

### [recurrence](papers/recurrence/main.tex)

The fixed shift gives a factor of at least three before taking powers. For v up to one use monotonicity of P(t)/t, on [1,2] use the fixed shift, and above two use the ratio at 1+s. The construction never divides by u at zero.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C094 | growth | Routine | Pass | [Replay](repro/receipts/growth/check.py.txt) |
| C095 | barrier | Routine | Pass | [Replay](repro/receipts/barrier/check.py.txt) |
| C096 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/degeneration.cjs.txt) |
| C097 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/smooth-witnesses.cjs.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Exact example

Evaluate the discontinuous-weight example along a sequence tending to the missing extremum. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.
