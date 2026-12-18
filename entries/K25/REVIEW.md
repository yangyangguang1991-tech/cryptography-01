# K25 / Mathematical review

Multicopy exponent and matching bounds for a fixed mixture

[Statement](K25.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The slope-mixture proof supplies the part of the equality interval above $`\sqrt{153}/8`$. The zero-denominator constraints must hold before averaging the slices and tensorizing the bound.

At the lower endpoint $`l_0=2\tau_0`$ the formulas $`\sqrt{1+l_0^2}/l_0`$ and $`\sqrt{1+1/(4\tau_0^2)}`$ agree. The tensor lower bound allows correlated coordinates within one side. The matching upper bound uses the overlap of parameter intervals and product tests.

There are 6889 ordered score pairs and nine mass points, giving 62001 comparisons. Product equality is proved on the specified interval.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [142 · Sharp absolute-moment comparison for real product scores in a range containing the phase threshold](papers/sharp-comparison/main.pdf)

[TeX source](papers/sharp-comparison/main.tex)

[Lines 62 to 106](papers/sharp-comparison/main.tex#L62-L106)  
The product lower bound is proved in the local continuous-mixtures paper. For the upper bound the two real orientations have mean absolute cost equal to a maximum. The endpoint T-d=1/4 follows from d=11/8.

[Lines 108 to 166](papers/sharp-comparison/main.tex#L108-L166)  
The opposite signs use the difference of magnitudes. The two radical estimates cover p and negative q separately. In the balanced interval the minimum of concave lower bounds is concave.

[Lines 168 to 192](papers/sharp-comparison/main.tex#L168-L192)  
At the smaller masses the singleton replacement preserves the endpoint estimates because w is at least one half.

## [030 · An optimal continuous mixture for one-copy absolute moments at small cross-cell mass](papers/continuous-mixtures/main.pdf)

[TeX source](papers/continuous-mixtures/main.tex)

[Lines 64 to 119](papers/continuous-mixtures/main.tex#L64-L119)  
The extremal test has opposite diagonal contributions and private cost $`2\tau R_z`$. The capped distribution integrates the larger of y and z, and the rank-one determinant controls the resulting square root.

[Lines 121 to 175](papers/continuous-mixtures/main.tex#L121-L175)  
The absolute-value support estimate is exact within the interval. Holding a measurable sign fixed permits endpoint reduction by concavity. For unbalanced light weights, the gain and possible cost increase are both compared with q.

[Lines 193 to 234](papers/continuous-mixtures/main.tex#L193-L234)  
In the product lower bound the signed coefficients must be averaged over each constant light slice before discarding any negative entries. The identity uses rank one across whole words, without coordinate independence of the summand. The shifted density gives light mass exactly one half. The intermediate construction is valid down to w=1/2 and up to d=11/8.

Further derivation in this text  
[Lines 177 to 191](papers/continuous-mixtures/main.tex#L177-L191) · [Lines 221 to 231](papers/continuous-mixtures/main.tex#L221-L231)

## [150 · A mixture of slopes extends the exact product-score interval for the four-letter source](papers/slope-mixture/main.pdf)

[TeX source](papers/slope-mixture/main.tex)

[Lines 61 to 142](papers/slope-mixture/main.tex#L61-L142)  
For each fixed measurable sign field the private costs have strictly positive coefficients. Optimizing their ratio gives the radical bound. At H=-1 the cancellation tests apply before minimizing, so the same fixed signs remain admissible.

[Lines 144 to 200](papers/slope-mixture/main.tex#L144-L200)  
The two slope orientations give a switch at t=a. The integrated slope derivative matches the target up to a constant. Interpolation with the atom at one preserves the slope moment. The slack on the shorter interval reduces to a square.

[Lines 206 to 226](papers/slope-mixture/main.tex#L206-L226)  
The six summands have rank one. The mixed maximum branch uses 4T(T-tau)=1 and XY at least the magnitude of W. The tensor lower bound appears in the local continuous-mixtures paper.

## [083 · The exact one-copy comparison at large mass by two coupled families of slopes](papers/large-mass/main.pdf)

[TeX source](papers/large-mass/main.tex)

[Lines 61 to 133](papers/large-mass/main.tex#L61-L133)  
The one-variable parameter is monotone. Both orientations are required in the cancellation average. The costs are normalized per representative light cell and heavy diagonal.

[Lines 137 to 191](papers/large-mass/main.tex#L137-L191)  
Differentiating the four pieces of J gives the switched contribution. The derivative jump at the center of the gap exactly matches its two adjacent parabolas.

[Lines 193 to 243](papers/large-mass/main.tex#L193-L243)  
At the negative weight endpoint, choose the signs maximizing the actual terms before bounding the heavy and light coefficients. The same-sign negative branch uses the mass of the second type.

[Lines 245 to 333](papers/large-mass/main.tex#L245-L333)  
The atoms at v, A and c enter the right derivatives with strict tail inequalities. The two stationary curves join across the flat segment. Separate convexity extends the lower bound to the exterior strips and separate affinity covers the last square. The light-block and support restrictions follow from finitely many zero tests and nonnegative rank-one support.

## Boundary of the claim

The interval claim is separate from the global lower bound. The exact-score replay covers 6,889 ordered score pairs at each of nine masses (62,001 comparisons) and boundary tests. It cannot imply multiplicativity at arbitrary mass.

## Model and boundary checks

First deduce constancy on the light slices. Direct multiplication of inequalities with signed coefficients is unjustified. The finite comparison covers the ordered square of 83 score vectors separately at each of nine masses.

## Additional checks

The zero-budget test gives constancy on designated slices before the product comparison. The replay covers 6,889 ordered score pairs at nine masses, giving 62,001 comparisons. The interval endpoints also require analytic bounds.

### [continuous-mixtures](papers/continuous-mixtures/main.tex)

Recomputed the signed tensor coefficients. Each supported heavy diagonal gives 1/2 and the eight private cells contribute at least tau times the signed reciprocal difference. At the intermediate join T squared minus d squared is 3/4, hence T-d is at least 1/4 up to the specified endpoint.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C108 | large | Routine | Pass | [Replay](repro/receipts/large/check.py.txt) |
| C109 | large | Routine | Pass | [Replay](repro/receipts/large/exact_check.py.txt) |
| C110 | continuous | Routine | Pass | [Replay](repro/receipts/continuous/check.py.txt) |
| C111 | sharp | Routine | Pass | [Replay](repro/receipts/sharp/sharp_check.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
