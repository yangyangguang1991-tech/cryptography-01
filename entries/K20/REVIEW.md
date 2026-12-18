# K20 / Mathematical review

Scope of harmonic tests

[Statement](K20.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Only the logarithms of the two lower bounds cancel. The actual factors can have product $`25/21`$. The open comparison concerns the expectation of the harmonic quantity for arbitrary positive scores without a product assumption.

The logarithmic inequality implies the harmonic inequality by Jensen's inequality. The converse direction is unavailable. The product construction for the harmonic bound needs factorization on only one side. Fractional powers lie between the two tests and require their own counterexamples.

The logarithms of the lower bounds cancel. Actual losses can differ. The full-length harmonic bound still needs factorization on one side.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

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

## [076 · One-sided optimization and a posterior tail bound for the harmonic test](papers/harmonic-tail/main.pdf)

[TeX source](papers/harmonic-tail/main.tex)

[Lines 87 to 138](papers/harmonic-tail/main.tex#L87-L138)  
All-private words enforce coercivity and strict convexity in every opposite coordinate. The stationarity constraints tensor as conditional equalities, so the harmonic lower bound needs a product on just one side.

[Lines 140 to 197](papers/harmonic-tail/main.tex#L140-L197)  
The perturbation comparison follows from a feasible rescaling. Conditioning on private letters discards only nonnegative terms.

[Lines 202 to 274](papers/harmonic-tail/main.tex#L202-L274)  
Completing the contrast square leaves the stated $`\omega`$. Transpose the entire opposite word.

[Lines 276 to 351](papers/harmonic-tail/main.tex#L276-L351)  
The three nonconstant norm ratios tensorize. The split at M controls the unweighted square and 15.592 is below 0.92 times 17.

## [131 · An exchangeable replica for the four-letter source and a one-sided harmonic inequality](papers/replica/main.pdf)

[TeX source](papers/replica/main.tex)

[Lines 86 to 129](papers/replica/main.tex#L86-L129)  
The four equiprobable class pairs give two conditionally independent replicas. The conditional law of the opposite letter is symmetric in them. Eve's coins are independent given the labels, permitting the posterior substitution.

[Lines 132 to 197](papers/replica/main.tex#L132-L197)  
Weighted Cauchy--Schwarz bounds both norms and implies the factor 14.

[Lines 199 to 229](papers/replica/main.tex#L199-L229)  
The reciprocal difference lower bound on conditional variance supplies 0.95 delta, which dominates the loss of at most 0.85 delta under the proposed hypothesis. The spectral criterion omits every term with a light contrast.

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

## Boundary of the claim

Counterexamples to a stronger test do not settle the harmonic inequality for arbitrary positive functions. The fractional exponent range excludes both endpoints. At $`x=1/2`$ and $`F=G=(1,1,2,2)`$ the shared and private labels give $`H=9/10`$ and $`9/8`$ with probabilities $`2/3`$ and $`1/3`$. Thus $`\mathbb E H=39/40<1`$, illustrating the importance of the parameter range.

## Scope of the verification

The positive one-site statement requires $`x\ge1`$. Below this range the example at $`x=1/2`$ already has first moment $`39/40`$. Counterexamples to fractional powers leave the general harmonic question open.

## Model and boundary checks

Only the optimized dual side needs a block product. The logarithmic comparison and the fractional-power argument use different examples. The endpoint value at one half checks the parameter restriction. The optimized one-sided functional can be strictly supermultiplicative. The remaining question is whether $`\mathbb E[H]\ge 1`$ holds for every $`x\ge 1`$ and every block length when both scores are strictly positive and neither has to factor.

## Additional checks

A tensor feasible point uses conditional independence at the word level and only one factored score. The logarithmic upper bound at 512 sites is strictly negative. Jensen transfers a positive log bound in one direction only.

### [covariance](papers/covariance/main.tex)

The telescoping inequality uses a partial transpose on the entire second word. The two real scores can be entangled across their own sites, so a single-site transpose would not suffice. Translating the scores recovers every variance direction by a limit. The imported allocation uses the same residual sign budgets.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C101 | harmonic | Routine | Pass | [Replay](repro/receipts/harmonic/check.py.txt) |
| C102 | harmonic | Routine | Pass | [Replay](repro/receipts/harmonic/clone_check.py.txt) |
| C103 | logarithm | Routine | Pass | [Replay](repro/receipts/logarithm/check.py.txt) |
| S030 | [Program](proofs/example.py) | Supplementary | Pass | [Replay](repro/receipts/S030-recalculation.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
