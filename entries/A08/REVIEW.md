# A08 / Mathematical review

A conditional spectral bound for affine threshold functions

[Statement](A08.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The erasure premise is Kamath, Kumar and Manurangsi's revised conjecture. Fang and Wang supply the homogenization. The target is the dimension-free constant in O'Donnell's Conjecture 5.3. The argument does not establish fixed-dimensional extremality.

After removing ties, pair each hidden completion with its negation. An agreeing pair has the sign of the revealed sum. In the odd lift, the coefficient on the extra sign contributes exactly the square of the original mean. Divide the stability comparison by the correlation before taking the limit at zero.

The implication retains its conjectural premise and uses the cited tie-free homogenization. The finite nine-dimensional calculation covers a restricted class.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [049 · Antipodal pairing on observed faces](papers/face-edits/main.pdf)

[TeX source](papers/face-edits/main.tex)

[Lines 81 to 88](papers/face-edits/main.tex#L81-L88)  
Averaging the two antipodal alternatives works on distinct faces by sign symmetry. On a shared face it is the second difference of absolute value. The same boundary orbit optimizes every mask density including the endpoints.

[Lines 90 to 100](papers/face-edits/main.tex#L90-L100)  
Adding the two linear forms fixes the sign of all equal pairs on a face. The extra threshold bit converts the mean into a first-level coefficient. The cubic upper bound applies because the lift is odd. The erasure conjecture enters only as a hypothesis.

## Boundary of the claim

The singleton weight alone does not determine the full erasure curve. The finite spectral comparison is restricted to the specified classes and cannot be used as a nine-variable optimum over all balanced signs. The executable examples check 20 affine lifts and 60 erasure comparisons. The implication is proved analytically and assumes the revised conjecture.

## Model and boundary checks

For three-bit majority, a mask exposing exactly one random coordinate gives bias $`1/2`$. Independent retention with the same marginal gives $`10/27`$. The conditional Fourier implication uses the latter model, which the finite lift checks cannot establish universally.

## Additional checks

The conditional implication assumes independent retention and the stated Gaussian erasure conjecture. The supplementary program tests twenty lifts and sixty exact erasure comparisons. These finite checks leave the premise open.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C016 | chow | Routine | Pass | [Replay](repro/receipts/chow/verify-chow.py.txt) |
| C017 | chow | Routine | Pass | [Replay](repro/receipts/chow/verify-limits.py.txt) |
| S036 | [Program](proofs/lifts.py) | Supplementary | Pass | [Replay](repro/receipts/S036-recalculation.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Exact example

Compare independent and fixed-size revealing masks for three-bit majority. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.
