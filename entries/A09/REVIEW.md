# A09 / Mathematical review

Biased-seed extraction with quantum side information of arbitrary dimension

[Statement](A09.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Matrix Parseval is applied on the support with a weighted norm. The dimension may vary in the optimization even though each realization has finite dimension. A fixed entropy number does not specify the side-information model.

Restrict all inverse powers to the support of the marginal. In Parseval's identity the total quadratic budget is at most two and the zero character consumes one. The normalized anticommuting sum squares to the identity, so the attaining states are positive even if some seed weights vanish.

The upper bound holds in every finite dimension. Its optimum allows the dimension to vary and need not be attained in a prescribed dimension.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [048 · Exact Worst-Case Security of One-Bit Inner-Product Extraction with an Independent Biased Public Seed at One Bit of Conditional Min-Entropy Deficit](papers/extraction/main.pdf)

[TeX source](papers/extraction/main.tex)

[Lines 79 to 182](papers/extraction/main.tex#L79-L182)  
For A09 take all inverses on the average state support. The constant Walsh component costs one full unit of the Parseval budget. The pretty-good measurement need only lower bound the optimal guessing probability.

[Lines 186 to 246](papers/extraction/main.tex#L186-L246)  
Orthogonality gives the announced signed block and the scaled conditional states form the attaining POVM.

[Lines 248 to 322](papers/extraction/main.tex#L248-L322)  
The saturated cap leaves at most one fractional coordinate, including both endpoint laws. A01 instead optimizes under a fixed four-point cap and is proved in its own note. A02 also needs the separate low-dimensional construction.

## Boundary of the claim

Uniform seeds give $`1/(2\sqrt{2^n-1})`$. The three-bit instance is $`1/(2\sqrt7)`$. The entropy assumption varies with dimension. Fixed entropy two for an unassisted source defines a different optimization. The upper bound holds in every finite dimension. Its optimum allows the dimension to vary and need not be attained in a prescribed dimension.

## Scope of the verification

Compute on the support of the average state and deduct the zero-frequency term. The anticommuting construction certifies an achievable dimension.

## Model and boundary checks

The whitening step subtracts the constant coefficient before applying Cauchy–Schwarz. Allow zero seed weights, keep the joint independence assumption and use unsmoothed entropy. The stated side dimension is a sufficient realization.

## Additional checks

Both the trace-distance and guessing bounds use the unsmoothed cq state. For a deterministic seed the trace distance reaches 1/2. Concentrating under the cap gives exactly the stated residual atom and also covers a reciprocal integer cap.

### [extraction](papers/extraction/main.tex)

The constant Fourier mode consumes exactly one unit of squared Hilbert-Schmidt norm. All other frequencies together cost at most one by the success of the pretty-good measurement. The Clifford construction saturates both bounds for every seed law, including zero entries. The three-qubit construction gives an upper bound on sufficient memory and is compatible with a smaller realization.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C018 | example | Routine | Pass | [Replay](repro/receipts/example/a09.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Exact example

Exhibit pairwise independence without joint seed independence, with distance three eighths. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.
