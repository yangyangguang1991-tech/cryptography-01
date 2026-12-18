# K26 / Mathematical review

A strict advantage of three-copy mixtures over products

[Statement](K26.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Measures may have continuous support. The explicit strict saving at three copies extends by concatenation to every greater length. It leaves the two-copy question untouched.

The interval grid includes both indices 237 and 294, hence 58 bounds. The altered mixture preserves its matrix integral. For $`n>3`$ tensor a strict three-copy improvement with $`(n-3)`$ single-copy mixtures, taking an infimum if needed. No strict two-copy comparison follows.

The three-copy saving propagates to every length at least three. It makes no claim at two copies or outside the certified parameter range.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [160 · A strict three-copy improvement over the best one-copy mixture for absolute conditional products](papers/three-copies/main.pdf)

[TeX source](papers/three-copies/main.tex)

[Lines 68 to 146](papers/three-copies/main.tex#L68-L146)  
The independent one-site lower estimate uses the same normalization as the proposed attaining law. It is included directly in the paper.

[Lines 148 to 189](papers/three-copies/main.tex#L148-L189)  
Strict concavity outside the endpoints of the signed bound restricts positive-budget equality to a single matched letter. When XY tends to zero or infinity the ratio cannot tend to C. This excludes lost maximizing sequences.

[Lines 191 to 224](papers/three-copies/main.tex#L191-L224)  
Complementary strings cancel the diagonal terms only at odd length. Signed representations agree on a mismatched letter.

[Lines 226 to 286](papers/three-copies/main.tex#L226-L286)  
The constant and hinge functions span the grid interpolant. Integration forces the coefficient sum to one. Replacing atoms by bounded densities preserves a strict margin on the compact grid domain. Monotonicity and separate convexity give the correct orientation for all 58 interval upper estimates.

Further derivation in this text  
[Lines 103 to 128](papers/three-copies/main.tex#L103-L128)

## Boundary of the claim

This proof gives no two-copy strict inequality. It concerns the decomposition functional and leaves the all-blocklength binary source conjecture unresolved.

## Scope of the verification

The interval certificate covers its stated 58 intervals. Failure of a particular bound beyond this grid supplies no counterexample to the underlying inequality.

## Model and boundary checks

The positive lower margin belongs to an integral upper certificate on 58 intervals. Failure of that estimate at the next mesh point does not prove the opposite inequality or a two-copy gain.

## Additional checks

The signed change has zero matrix integral. On matching triples the odd length cancels both diagonals. The grid from index 237 through 294 supplies 58 interval bounds. The strict gain extends by the product construction for longer words.

### [three-copies](papers/three-copies/main.tex)

The test density integrates to $`l/R`$ and its endpoint atom completes the law. Differentiation of the maximum expectation gives $`y/R_y`$ up to $`l`$. Checked the compactness split for vanishing and diverging light products. Smoothing the signed representation preserves the mean and the strict margin.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C112 | triple | Routine | Pass | [Replay](repro/receipts/triple/check.py.txt) |
| C113 | triple | Routine | Pass | [Replay](repro/receipts/triple/independent.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
