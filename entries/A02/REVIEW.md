# A02 / Mathematical review

Classical and quantum gaps in three-bit privacy amplification

[Statement](A02.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Cardinality is fixed before comparing singleton weights. The classical budget is an average. The quantum examples use normalized Bloch vectors, with the dimension restriction counted separately.

A public bit splitting the eight words into cells of sizes three and five spends $`(3/8)/3+(5/8)/5=1/4`$ of guessing probability. Applying a separate pointwise cap of one quarter in each cell would exclude this example. The qubit calculation must also satisfy the average guessing constraint.

The seed must be independent of the joint source and side system. Separate independence does not imply the stated distances.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [175 · The two classical optima in dimension three](papers/walsh-three/main.pdf)

[TeX source](papers/walsh-three/main.tex)

[Lines 81 to 89](papers/walsh-three/main.tex#L81-L89)  
Averaging binary variation introduces the factor 1/14. Nonconstant sums of complementary supports differ by sign. Three points have one annihilating character after translation. The affine basis has four coefficients of absolute value two.

[Lines 90 to 93](papers/walsh-three/main.tex#L90-L93)  
The capped simplex and the scaled cube solve different optimizations. The latter uses an average guessing constraint. The 3+5 split attains both inequalities with equality.

## [048 · Exact Worst-Case Security of One-Bit Inner-Product Extraction with an Independent Biased Public Seed at One Bit of Conditional Min-Entropy Deficit](papers/extraction/main.pdf)

[TeX source](papers/extraction/main.tex)

[Lines 79 to 182](papers/extraction/main.tex#L79-L182)  
For A09 take all inverses on the average state support. The constant Walsh component costs one full unit of the Parseval budget. The pretty-good measurement need only lower bound the optimal guessing probability.

[Lines 186 to 246](papers/extraction/main.tex#L186-L246)  
Orthogonality gives the announced signed block and the scaled conditional states form the attaining POVM.

[Lines 248 to 322](papers/extraction/main.tex#L248-L322)  
The saturated cap leaves at most one fractional coordinate, including both endpoint laws. A01 instead optimizes under a fixed four-point cap and is proved in its own note. A02 also needs the separate low-dimensional construction.

## [146 · A Single Qubit Attains the Exact Three-Bit Inner-Product Extraction Bound](papers/single-qubit/main.pdf)

[TeX source](papers/single-qubit/main.tex)

[Lines 69 to 116](papers/single-qubit/main.tex#L69-L116)  
The seven nonconstant squared trace norms total at most one.

[Lines 118 to 172](papers/single-qubit/main.tex#L118-L172)  
The three Bloch squared components sum to one, the eight vectors cancel, and the scaled pure states give a POVM attaining 1/4.

[Lines 174 to 229](papers/single-qubit/main.tex#L174-L229)  
Weight-one coefficients have orthogonal vertical and tangential contributions. Their squared sum is 1/7, matching weights two and three. The dimension-one comparison is exhaustive because all capped extreme points have exactly four equal masses.

## Boundary of the claim

The Walsh program checks the two classical statements. The independent quantum argument has separate hypotheses. The three numerical optima refer to this dimension and this entropy budget.

## Scope of the verification

The classical Walsh and one-qubit optimizations have different feasible sets. The attaining quantum measurement needs both positivity and normalization of all effects.

## Model and boundary checks

Seed independence is joint with the source and all side information. With classical information the three-point set and its complement occur with their natural weights. The seven qubit biases have equal squared magnitudes. A one-dimensional side system gives the unassisted value.

## Additional checks

The no-information optimum uses four-point supports. A classical conditional posterior can be rescaled by its own largest atom before averaging. Requiring a pointwise cap of 1/4 would exclude the stated three-element posterior. Check the one-qubit example separately from the general Clifford construction.

### [extraction](papers/extraction/main.tex)

The constant Fourier mode consumes exactly one unit of squared Hilbert-Schmidt norm. All other frequencies together cost at most one by the success of the pretty-good measurement. The Clifford construction saturates both bounds for every seed law, including zero entries. The three-qubit construction gives an upper bound on sufficient memory and is compatible with a smaller realization.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C001 | walsh | Routine | Pass | [Replay](repro/receipts/walsh/walsh.py.txt) |
| C002 | qubit | Routine | Pass | [Replay](repro/receipts/qubit/verify-qubit-refinement.mjs.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Exact example

Exhibit pairwise independence without joint seed independence, with distance three eighths. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.
