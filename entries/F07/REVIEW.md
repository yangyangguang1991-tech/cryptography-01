# F07 / Mathematical review

Joint costs of near-zero privacy error and correctness

[Statement](F07.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The cost is the larger worst-case sample cap. The correctness error stays below a fixed constant less than one half. Perfect simulation sets the logarithmic cost to infinity. Flat inputs are uniform on unknown supports.

For fixed correctness error, increasing the simulation demand eventually meets the ordinary testing cost. In the flat case this is the square-root scale, while repeats of heavy labels require the separate general-input estimate. Inverting a confidence bound requires retaining the additive logarithmic term.

Evenness holds before conversion to mass coordinates. A common support contributes its intersection size divided by the larger flat support size.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [028 · Joint dependence on simulation and decision errors](papers/confidence-costs/main.pdf)

[TeX source](papers/confidence-costs/main.tex)

[Lines 82 to 93](papers/confidence-costs/main.tex#L82-L93)  
The joint objective requires one simulator for all far inputs. The flat estimator needs relative control only in the smaller-support direction on far inputs.

[Lines 96 to 112](papers/confidence-costs/main.tex#L96-L112)  
The padded arrays must be generated with fresh calls on both sides, including after malformed output. The diagonal polynomial has degree at most 2M, and polarization costs $`(2e)^M`$ per port.

[Lines 114 to 126](papers/confidence-costs/main.tex#L114-L126)  
The swap average is a conditional expectation only under equality. The heavy component bounds the denominator in the affinity comparison. The shuffle is conditional on port totals, not individual block counts.

[Lines 129 to 137](papers/confidence-costs/main.tex#L129-L137)  
On distinct prefetched blocks the first unmatched report fails with posterior probability at least one half. A repeatedly used slot contributes $`(n/j)^{\ell-1}`$. Added a direct proof for the endpoint b=1 and specified the prover model.

Further derivation in this text  
[Line 82](papers/confidence-costs/main.tex#L82) · [Line 137](papers/confidence-costs/main.tex#L137)

## [130 · Compiling a bounded sampling verifier by private reference tables](papers/reference-tables/main.pdf)

[TeX source](papers/reference-tables/main.tex)

[Lines 83 to 90](papers/reference-tables/main.tex#L83-L90)  
The smoothed empirical law loses at most sk/N in verifier value. The pointwise comparison with the product law is needed for two separate closeness tests.

[Lines 93 to 97](papers/reference-tables/main.tex#L93-L97)  
Each pair sees two random evaluations of a quadratic, and two evaluations plus the public constant determine the final sharing.

[Lines 100 to 104](papers/reference-tables/main.tex#L100-L104)  
The commitments must bind all simultaneous openings to a fixed record before the question. Conditioning on both early challenges would invalidate the uniform bound for one mask.

[Lines 106 to 109](papers/reference-tables/main.tex#L106-L109)  
Clarified the conditional law when the second commitment is delayed, including malformed queries, first openings and arbitrary scheduling. The fixed-distance ordinary test is Theorem 1.2 of Diakonikolas et al. The verifier needs effective finite bounds for the enumeration.

Further derivation in this text  
[Line 85](papers/reference-tables/main.tex#L85) · [Line 93](papers/reference-tables/main.tex#L93) · [Line 107](papers/reference-tables/main.tex#L107)

## [134 · Separate sample budgets for honest verification and malicious-verifier simulation of statistical distance](papers/sample-budgets/main.pdf)

[TeX source](papers/sample-budgets/main.tex)

[Lines 65 to 106](papers/sample-budgets/main.tex#L65-L106)  
A separate simulator for each hardwired tape pair can be chosen in advance. Averaging then gives one four-stream test. Pinning the second law to a point leaves a binary relative entropy cost of order one over M per draw.

[Lines 108 to 125](papers/sample-budgets/main.tex#L108-L125)  
Each certified row law is bounded pointwise by $`1+k/N`$ times the smoothed first-row law on its side. For $`s`$ independent row choices on each side the product loss is $`(1+k/N)^{2s}`$. Cross-openings bind outside the union over every possible query pair. The first disclosed query covers every potential intersection.

[Lines 127 to 172](papers/sample-budgets/main.tex#L127-L172)  
Separate the disjoint endpoint before using the quadratic estimate. Truncated Poisson counts can lose only overflow probability. The two empirical differences are independent after splitting.

[Lines 174 to 221](papers/sample-budgets/main.tex#L174-L221)  
The convolutions give an even trigonometric polynomial in the angle. Substitution need not preserve evenness in the mass variable. Shifted factorial moments control its truncation. The squared-count check is needed before bounding the conditional variance.

[Lines 224 to 297](papers/sample-budgets/main.tex#L224-L297)  
Poisson sampling uses unnormalized weights. The four small interpolation nodes make the fourth moments summable uniformly in degree.

[Lines 298 to 352](papers/sample-budgets/main.tex#L298-L352)  
Apply moment cancellation only at zero or one actual hit. The heavier common component supplies a denominator at two hits. At disjointness the loss of full support forces the separate estimate.

Further derivation in this text  
[Line 117](papers/sample-budgets/main.tex#L117) · [Line 119](papers/sample-budgets/main.tex#L119) · [Line 121](papers/sample-budgets/main.tex#L121)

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

## Boundary of the claim

The result counts the larger of the verifier and simulator worst-case sample caps. The proof fixes the two distance thresholds and an upper bound below one half on the correctness error. Time and communication can increase.

## Scope of the verification

For two uniform supports the overlap in the training argument is measured relative to the larger support. The general perfect-simulation bound also uses the reference-table reduction and the stated interior thresholds.

## Model and boundary checks

The amplification argument for small leakage and the decision lower bound cover complementary ranges. For flat laws of unequal support size the overlap fraction uses the larger support as denominator. A testing subroutine alone supplies no privacy guarantee.

## Additional checks

Inverting the confidence inequalities uses the larger of the two sample caps. The general-input repeated-label scale and the flat-input scale differ. The simulation contribution saturates at the corresponding testing cost.

### [confidence-costs](papers/confidence-costs/main.tex)

Two point masses provide a fixed alternative for the confidence lower bound. For disjoint support the product posterior success uses every origin, while the perfect simulation uses a separate support test. The logarithms of the two error budgets enter at different steps.

### [reference-tables](papers/reference-tables/main.tex)

A first completed opening reveals a fresh uniform share conditional on the public view. A second opening of the same pair fixes its complement. For each fixed secret the two evaluations at distinct nonzero points are jointly uniform. The secret and both evaluations uniquely determine the quadratic polynomial. The intersection condition is needed for interleaved opening requests.

### [sample-budgets](papers/sample-budgets/main.tex)

Multiplication raises the sharing degree to four, requiring degree reduction with public consistency checks. The first valid request covers all fields that may be opened in both directions. The other request determines the actual intersection. The union bound must include both challenge orientations and the ordered pair of questions.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C023 | budgets | Routine | Pass | [Replay](repro/receipts/budgets/check.py.txt) |
| C025 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/polynomial-table.cjs.txt) |
| C027 | tables | Routine | Pass | [Replay](repro/receipts/tables/circuit.py.txt) |
| C028 | tables | Routine | Pass | [Replay](repro/receipts/tables/reference.py.txt) |
| C029 | confidence | Routine | Pass | [Replay](repro/receipts/confidence/confidence.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Exact example

Check quadratic sharing over the field of eight elements for all secrets and pairs of nonzero evaluation points. Check the smoothed-row factor and its product on a finite count grid. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.
