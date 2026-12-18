# K23 / Mathematical review

Five posteriors for optimal agreement

[Statement](K23.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The sign of the second variation is used at interior posteriors after combining duplicates. The argument excludes simultaneous occurrence of the two indicated types only under the record hypotheses.

Count posterior laws for each accepted transcript. In the second family the first conditional mean is zero. The second may vary. Without the central law the second variation rules out retaining just one posterior of each sign in that family.

Count distinct posteriors almost surely on accepted records. The five-point assertion is an existence statement and endpoints can degenerate.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [112 · An exact agreement–leakage tradeoff under the complex phase test](papers/phase-frontier/main.pdf)

[TeX source](papers/phase-frontier/main.tex)

[Lines 62 to 136](papers/phase-frontier/main.tex#L62-L136)  
The transcript argument and the interior derivative give the scalar envelope. The endpoints have direct realizations.

[Lines 138 to 187](papers/phase-frontier/main.tex#L138-L187)  
Intersection of the two unconstrained disks controls all weights whose free minimizer is feasible. Convex separation reduces the rest to boundary minimizers.

[Lines 189 to 253](papers/phase-frontier/main.tex#L189-L253)  
Keep the variance correction when applying the tangent inequality. The final square uses the split at one third.

[Lines 255 to 277](papers/phase-frontier/main.tex#L255-L277)  
The common supporting line forces the same leakage almost surely. The angular derivative balances the signs after refining the posteriors.

## [060 · Five distinct posteriors are necessary and sufficient for the optimal phase-test tradeoff](papers/five-posteriors/main.pdf)

[TeX source](papers/five-posteriors/main.tex)

[Lines 65 to 129](papers/five-posteriors/main.tex#L65-L129)  
Equality in the supporting line determines the leakage at each accepted transcript. Equality in the triangle estimate leaves three families. The angular derivative forces both signs in each noncentral family.

[Lines 131 to 173](papers/five-posteriors/main.tex#L131-L173)  
In the absence of a central posterior all moduli are differentiable. The first variation fixes the total mass of type II. The real second variation gives a strictly stronger inverse-bias bound than two type II posteriors can meet.

[Lines 175 to 187](papers/five-posteriors/main.tex#L175-L187)  
Compactness gives a uniform gap only after excluding equality.

## [027 · Complex phases as a test for conditional independence and a bound on classical secret-bit protocols](papers/complex-phases/main.pdf)

[TeX source](papers/complex-phases/main.tex)

[Lines 68 to 126](papers/complex-phases/main.tex#L68-L126)  
The L1 functional is well defined even at a zero denominator. Transcript probabilities factor before normalization.

[Lines 129 to 183](papers/complex-phases/main.tex#L129-L183)  
The private cells supply independent disks by column. Negating both sets of heavy values preserves the shared sums.

[Lines 185 to 214](papers/complex-phases/main.tex#L185-L214)  
The less-noisy comparison needs all tilted priors. The operator bound uses positive semidefinite order on the Gram matrices.

[Lines 216 to 256](papers/complex-phases/main.tex#L216-L256)  
Uniform phase averaging extends the real norm estimate to complex inputs.

[Lines 259 to 298](papers/complex-phases/main.tex#L259-L298)  
The four-point cross ratio forces a strict gap above the amount lost by erasure.

## [151 · The sharp small-leakage constant for the complex phase test](papers/small-leakage/main.pdf)

[TeX source](papers/small-leakage/main.tex)

[Lines 62 to 140](papers/small-leakage/main.tex#L62-L140)  
Track the factor of two between bias and total variation. The six-label probabilities normalize and the subtracted terms leave a convex combination with the required center.

[Lines 142 to 200](papers/small-leakage/main.tex#L142-L200)  
The angular loss first forces the second modulus to diverge and then the first to vanish. Minimization in the second modulus gives the limiting constant.

[Lines 207 to 319](papers/small-leakage/main.tex#L207-L319)  
Removing the anticorrelated component requires a new triangle remainder. Near equality the phase sum and scale error are both controlled by the shared modulus. The quadratic term has positive net coefficient.

## Boundary of the claim

Count distinct conditional laws of the two outputs at a fixed accepted transcript. Five is the minimum. The result does not classify every attaining source. At zero leakage independent fair outputs give one posterior and zero correlation. At unit leakage constant equal outputs give one posterior and perfect agreement.

## Model and boundary checks

Use the two conditional means and their joint product moment to parameterize a binary posterior. In the second type only the first mean is fixed at zero. When there is no central law the real second variation rules out one posterior of each sign in this type.

## Additional checks

Count posterior laws at a fixed accepted transcript and at an interior budget. An endpoint may require just one law. The proof assumes independent private coins and no additional hidden common seed.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C107 | posteriors | Routine | Pass | [Replay](repro/receipts/posteriors/check.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
