# R10 / Mathematical review

Coherent quantum lifts of four-letter sources and local dimension reduction

[Statement](R10.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Keep the norms of the three-coordinate vectors when forming the outer products. A normalization change would alter the spectrum. The state comparison alone yields no unrestricted classical key-rate conclusion.

The four transposed pairs have eigenvalues $`v+1,v-1`$, so zero at $`v=1`$ is allowed. The product-vector conditions $`ab=0`$ and $`a^2=b^2`$ force both entries to vanish over the complex numbers. The separability claim for a projection also assumes the specified block structure.

Both matching vectors have squared norm three. The mixture uses their unnormalized outer products.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [015 · A coherent lift and all class-preserving line deletions](papers/class-projections/main.pdf)

[TeX source](papers/class-projections/main.tex)

[Lines 82 to 97](papers/class-projections/main.tex#L82-L97)  
The local filter scales each mixed mass by $`1/\sqrt2`$. Four transposed two-dimensional blocks and eight remaining eigenvalues account for all 16 dimensions. Mismatches force a product vector in the range to have zero diagonal projection even over the complex numbers.

[Lines 101 to 116](papers/class-projections/main.tex#L101-L116)  
The phase average kills the three distinct powers modulo four. In the heavy-line case the normalized sum and difference require reciprocal amplitudes. The residual after either deletion is a sum of positive product operators even at v=1.

## Boundary of the claim

The projection removes one complex line lying entirely within either class on one side. Lines mixing the two classes are outside the result. The quantum statement gives no classical zero-key conclusion. Both matching vectors have squared norm three. The mixture uses their unnormalized outer products.

## Scope of the verification

The trace-one mixture has weights $`(x+\sqrt2)/2`$ and $`(x-\sqrt2)/2`$ before division by $`1+x`$. At $`x=2`$ a heavy diagonal entry is $`1/12`$. Projection separability assumes that the removed line lies within one class.

## Model and boundary checks

Averaging the four projectors in each sign branch gives the half factors in the weights. At parameter two the heavy diagonal is $`1/12`$. Excluding within-class lines leaves cross-class lines outside that argument.

## Additional checks

The four transposed pairs have eigenvalues v plus or minus one. The range constraints ab=0 and a squared equal to b squared force both amplitudes to vanish even over the complex numbers. The projection statement has a separate block hypothesis.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C222 | project | Routine | Pass | [Replay](repro/receipts/project/verify-restrictions.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Finite scope check

Run `python -I -B proofs/scope.py` in this entry folder. The [calculation](proofs/scope.py) uses only the Python standard library. Compare its output with the [reference values](proofs/scope.json). This check illustrates a condition in the argument. The claim and proof are in the local papers.
