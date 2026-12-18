# Q31 / Mathematical review

Sparse matrices between Boolean layers and Johnson graphs

[Statement](Q31.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The inverse entropy function on its lower branch is convex. Concavity enters only after composition with the spectral profile. Deletions and insertions have fixed counts in the limiting argument.

For one admissible pair of sets there are $`a!b!`$ paths with the prescribed deletions followed by insertions. Extra paths produce a nonnegative matrix comparison. At either extreme density the full-layer entropy vanishes, giving zero after normalization because $`a+b>0`$.

On the lower branch the inverse binary entropy is convex. The spectral composite is concave. The distance is fixed in the limit.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [010 · Sparse matrices between Boolean layers and the spectral profile of Johnson graphs](papers/boolean-layers/main.pdf)

[TeX source](papers/boolean-layers/main.tex)

[Lines 72 to 109](papers/boolean-layers/main.tex#L72-L109)  
Conditional bit entropies sum to at most the joint entropy. On the lower branch the inverse binary entropy is convex. The concave composite $`c(r)=\sqrt{x(r)(1-x(r))}`$ with $`x(r)=H_2^{-1}(r)`$ gives the cube estimate with factor two.

[Lines 110 to 146](papers/boolean-layers/main.tex#L110-L146)  
The commutator ensures normalized steps exist on both sides until the asserted depth. The sine eigenvector cancels that factor of two. The entrywise path domination needs only nonnegative input.

[Lines 148 to 194](papers/boolean-layers/main.tex#L148-L194)  
The two blocks use opposite density biases. Biregularity gives the geometric mean of degrees. A bounded loss of classes at the ends of the growing window is negligible.

## Boundary of the claim

Whole-cube spectral estimates are prior inputs. If either entropy rate is zero, only the normalized leading term vanishes. The argument does not address growing distances or lower-order terms. On the lower branch the inverse binary entropy is convex. The spectral composite is concave. The distance is fixed in the limit.

## Scope of the verification

Fix a pair of sets before counting ordered deletions and insertions. The additional admissible paths contribute nonnegative mass.

## Model and boundary checks

A long path controls the factor lost in the cube spectral estimate. The block construction approaches each entropy budget from below. At zero entropy the limiting normalized statement gives no finite-size guarantee for a table exceeding the budget.

## Additional checks

A fixed endpoint pair admits a! b! ordered deletion and insertion paths of the specified kind. Nonnegative kernel comparison is valid before normalization. A zero effective entropy only forces the normalized leading coefficient to vanish.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C208 | boolean | Routine | Pass | [Replay](repro/receipts/boolean/check.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
