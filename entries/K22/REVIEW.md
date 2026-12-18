# K22 / Mathematical review

Agreement and leakage under complex phase tests

[Statement](K22.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Acceptance is public and has positive probability. All conditional biases use the same accepted law, with independent private coins. The upper envelope optimizes over sources as well as finite protocols.

The derivative equation forces $`0<s<1/\sqrt3`$. As the budget tends to zero, the two leading contributions are $`d^{2/3}/4`$ and $`d^{2/3}/2`$. At $`d=1`$ the stationary point is $`\sqrt2-1`$, giving the maximal possible agreement bias one.

Conditioning includes the public coin. Independent private tapes give the local factors. The optimizing source may vary with the budget.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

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

## [113 · The exact one-copy complex phase test for the four-letter source and extensions to nonproduct scores](papers/phase-test/main.pdf)

[TeX source](papers/phase-test/main.tex)

[Lines 88 to 157](papers/phase-test/main.tex#L88-L157)  
Scale both heavy slices before grouping the ten labels. The missing-letter expansion charges each private product once.

[Lines 159 to 204](papers/phase-test/main.tex#L159-L204)  
Reciprocal positive rescaling and a common sign preserve both products. The infimum includes zero factors. The remaining concave minimization needs realization only at the two endpoints.

[Lines 206 to 239](papers/phase-test/main.tex#L206-L239)  
Fixed witnesses to slice dependence survive linear combinations in the suffix. Below the transition the sign-reversed slices must also qualify.

[Lines 241 to 251](papers/phase-test/main.tex#L241-L251)  
The zero crossed products preclude the proposed overlap bound.

## Boundary of the claim

The optimization permits public discussion and postselection. A particular fixed four-letter source need not attain the envelope. An extra secret fair sign shared in advance would give $`R=1`$ at $`d=0`$ even on a constant source.

## Scope of the verification

Both private tapes and the public coins are independent of the source, with independent private coins across parties. Without this convention a shared secret bit would trivialize the tradeoff. The bias budget is twice the variation leakage.

## Model and boundary checks

Factor the transcript probabilities after fixing public randomness. The parameter is twice total variation. At unit budget the minimizing scalar is $`\sqrt2-1`$, while the zero endpoint requires a limit. Attainment varies the source as well as the protocol.

## Additional checks

Differentiating the scalar objective gives $`d=\tfrac{8s^3}{(1+s^2)(1-3s^2)}`$. The minimizing root lies below the reciprocal square root of three and leads to the coefficient 3/4 at small leakage.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C105 | sharpness | Routine | Pass | [Replay](repro/receipts/sharpness/check.py.txt) |
| C106 | frontier | Routine | Pass | [Replay](repro/receipts/frontier/check.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
