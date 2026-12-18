# A01 / Mathematical review

Worst-case inner-product extraction with biased seeds in four regimes

[Statement](A01.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

At three bits the entropy numbers can coincide with a quantum side-information example. The side-information models differ. The classical argument separates affine planes from affinely independent four-point supports.

At dimension three the two spectra have, respectively, one unit entry or four half entries away from zero. At a cap of one the last switch lies at the endpoint. For larger dimensions the number of nonzero unit biases of the plane is $`2t-1`$, since the zero seed is excluded.

Bias is twice total variation. Convexity permits reduction to four-point sources. Zero seed weights and the three-bit endpoint are allowed.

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

Independence is imposed throughout the optimization. A pointwise bound on the largest posterior atom implies the same bound on average guessing probability. The reverse need not hold. A distance bound proved under the pointwise hypothesis need not extend to the average constraint alone. The finite check enumerates all quadruples for three and four bits.

## Model and boundary checks

The four-point sets in dimensions three through five have two bias spectra. Test the upper envelope at reciprocal capacity breakpoints and between them. The tabulated expression is twice the distance. A pointwise posterior bound is stronger than an average guessing bound.

## Additional checks

The pointwise min-entropy constraint implies its average analogue. A bound derived only for that smaller class need not hold for every source satisfying the average constraint.

### [extraction](papers/extraction/main.tex)

The constant Fourier mode consumes exactly one unit of squared Hilbert-Schmidt norm. All other frequencies together cost at most one by the success of the pretty-good measurement. The Clifford construction saturates both bounds for every seed law, including zero entries. The three-qubit construction gives an upper bound on sufficient memory and is compatible with a smaller realization.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C001 | walsh | Routine | Pass | [Replay](repro/receipts/walsh/walsh.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
