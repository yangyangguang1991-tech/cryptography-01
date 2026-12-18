# F21 / Mathematical review

Additional communication in one-round farness verification

[Statement](F21.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The count test must leave room for the approximation error before fixing the draw count and increasing the alphabet. At one draw the available power gap is at most $`(e-a)/2`$.

The exact address cost includes both copies and the ceiling of the bit length. The table correction is lower order in $`\log k`$ only after fixing $`m`$. A dyadic approximation on the original layer of size $`q`$ using $`h`$ random bits has error at most $`q 2^{-h}`$. Budget the sampling error separately from the address cost.

Approximate the law on each original layer with dyadic probabilities. The support size itself need not be a power of two.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [080 · Hiding a comparison tree in one round of distribution verification](papers/hidden-tree/main.pdf)

[TeX source](papers/hidden-tree/main.tex)

[Lines 72 to 104](papers/hidden-tree/main.tex#L72-L104)  
Fresh pads make the selectors jointly uniform in breadth-first order. Local path checks and disjoint failure keys yield exactly one matched leaf. Every public path gives a rectangle even on dishonest answers.

[Lines 106 to 156](papers/hidden-tree/main.tex#L106-L156)  
Check layer parity and the orbit law of the matched strings. The conditional progress moment for three prefix tests is at most 41/64. Rounding preserves the layers, and a uniform first question preserves both single-party marginals.

[Lines 159 to 185](papers/hidden-tree/main.tex#L159-L185)  
Opposite-sign pairs give an exponential Fourier tail. Two odd time blocks force distinct first-degree positions in total degree two.

[Lines 187 to 236](papers/hidden-tree/main.tex#L187-L236)  
Vary a nearest contraction in both complex directions and compress the commuting corners on their supports. The four-over-repetition overlap bound uses centering of disjoint pairs without reordering products.

[Lines 238 to 272](papers/hidden-tree/main.tex#L238-L272)  
The two block factorizations require opposite adjoint orders. The sum of the three-quarter powers costs only a fourth root of the number of leaves. Use Parseval on unnormalized columns for higher degrees.

## Boundary of the claim

General distributions and an honest verifier. The overhead excludes the sample names. Its degree depends on $`m`$. The two-stage construction achieves a smaller overhead under a different round constraint. Individual simulation is for a specified role. A common simulator is given the role explicitly.

## Scope of the verification

The choice-tree analysis counts rectangles and their second moments. The sample budget enters the exponent of the overhead. Individual privacy is given for each specified role. An unlabelled common simulator is outside this claim.

## Model and boundary checks

Reveal masks in ancestor order to keep each leaf a rectangle. Its weight is taken under the independent question law. On the second normalized replacement the adjoint reverses the order. All three error terms retain the count-test dependence.

## Additional checks

The address traffic is counted twice. Approximate uniform sampling on each original Hamming layer by dyadic probabilities. Use enough precision to keep the total error in each group within its budget. The verifier transcript includes the private randomness.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C048 | tree | Routine | Pass | [Replay](repro/receipts/tree/check.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Finite scope check

Run `python -I -B proofs/scope.py` in this entry folder. The [calculation](proofs/scope.py) uses only the Python standard library. Compare its output with the [reference values](proofs/scope.json). This check illustrates a condition in the argument. The claim and proof are in the local papers.
