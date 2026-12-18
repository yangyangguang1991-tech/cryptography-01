# F20 / Mathematical review

Optimal risk for a fixed comparison prior

[Statement](F20.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The two hypotheses have equal prior and hidden signs persist across queries. At the disjoint endpoint the port supports are disjoint conditional on the signs. The observation laws under the hypotheses can still overlap.

At disjointness an occupied box carries one freely chosen sign even when it has several records. Thus $`J\le T`$, the overlap factor is at most one, and a collision-free core gives Bayes error $`1/2`$. The likelihood comparison uses the same reference process under both priors.

Each box retains its latent sign. The draws are fresh conditional on that sign. Resampling the sign changes the testing problem.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [025 · Optimal testing risk for two coordinate priors](papers/comparison-risk/main.pdf)

[TeX source](papers/comparison-risk/main.tex)

[Lines 82 to 102](papers/comparison-risk/main.tex#L82-L102)  
Port standardization keeps the latent signs fixed, which makes the whole adaptive transcript simulable. At $`a=1`$ each visit to a box after its first contributes a factor of $`1/2`$ to the overlap.

[Lines 104 to 113](papers/comparison-risk/main.tex#L104-L113)  
The sparse limit needs growing m. Ordered distinct pairs give the stated factorial moments and Poisson thinning.

[Lines 116 to 127](papers/comparison-risk/main.tex#L116-L127)  
Checked the conditional fourth moment, including singleton cancellation, and the tilted normal mean. Uniform integrability follows from equal limiting first moments.

[Lines 130 to 152](papers/comparison-risk/main.tex#L130-L152)  
Expanding the fourth centered likelihood cancels terms below degree four at y=0. The tilt has variance of order at most m(1-H)/H. Both de-Poissonization inequalities use decreasing risk.

[Lines 155 to 172](papers/comparison-risk/main.tex#L155-L172)  
The local estimate for the second claim requires a nondegenerate doubleton lattice and therefore excludes a=1. The sign flip changes the B core alone.

## Boundary of the claim

The proof specifies a fixed equal-prior experiment with retained independent signs. The risk is for this experiment only. The finite calculations test its formulas. No unrestricted minimax or priority claim is made.

## Scope of the verification

Normalize the sign by the queried port before comparing path likelihoods. Keep one latent sign per box. Conditional on those signs and the hypothesis, draw a fresh observation at each step.

## Model and boundary checks

A bin uses one persistent hidden sign. Resampling it on each visit would erase the distinction between the two laws. At the disjoint endpoint compute the common support through occupancy, without extending the interior logarithmic estimate.

## Additional checks

The Bayes rule integrates the smaller of the two likelihoods under the fair reference measure. At disjointness each occupied box contributes one free sign. Hence the endpoint mass is 2 raised to the difference between occupied boxes and core records, before the prior factor.

### [comparison-risk](papers/comparison-risk/main.tex)

At the endpoint a conflict in the column required to be constant makes the corresponding likelihood zero. On their common support the two likelihoods agree. Counting consistent signs gives the displayed endpoint risk. In the sparse limit the doubleton mean is split by the two sign patterns before taking the minimum.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C046 | risk | Routine | Pass | [Replay](repro/receipts/risk/endpoint.py.txt) |
| C047 | risk | Routine | Pass | [Replay](repro/receipts/risk/dense.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Finite scope check

Run `python -I -B proofs/scope.py` in this entry folder. The [calculation](proofs/scope.py) uses only the Python standard library. Compare its output with the [reference values](proofs/scope.json). This check illustrates a condition in the argument. The claim and proof are in the local papers.
