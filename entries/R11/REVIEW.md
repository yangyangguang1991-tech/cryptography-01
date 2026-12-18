# R11 / Mathematical review

A pairwise criterion for multiletter sources with quantum side information

[Statement](R11.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

All cut factors are strictly positive and at most one. A cut separates either zero or two pairs in a triple. Conditional on acceptance, $`r^m`$ is the error odds and $`r^m/(1+r^m)`$ is the probability.

The squared overlap contributes $`|G_{ij}|^{2m}`$, constant at unit modulus. The comparison with the crossed term uses a strict ratio. The converse needs diagonal symmetrizability and the binary-cut representation.

Structural conditions are sufficient. All cut factors belong to $`(0,1]`$. A zero factor would require a separate extension. Unit overlaps stay constant under powers.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [066 · Pair thresholds and critical moment certificates](papers/flagged-states/main.pdf)

[TeX source](papers/flagged-states/main.tex)

[Lines 82 to 92](papers/flagged-states/main.tex#L82-L92)  
The operator condition is a contraction on the support of each conditional law. Its tensor power predicts a reliable key bit by mean-square loss, including after conditioning on a public transcript.

[Lines 94 to 125](papers/flagged-states/main.tex#L94-L125)  
For a fixed triple a binary cut separates zero or two pairs. After filtering, conditional on acceptance the error odds are $`r^m`$ and the error probability is $`r^m/(1+r^m)`$. Compare $`r`$ with the squared overlap. The adjoint with the pseudoinverse gives a projection, so linear dependence causes no problem.

[Lines 127 to 149](papers/flagged-states/main.tex#L127-L149)  
Pair saturation forces equal weights on each diagonal support. Vanishing diagonal of the residual PSD matrix forces vanishing rows, then clique closure. Directional balance must be tested independently of subset feasibility.

[Lines 151 to 156](papers/flagged-states/main.tex#L151-L156)  
The four-point split coefficients recover all six distances. The integer cut obstruction rules out the certificate alone.

Further derivation in this text  
[Line 130](papers/flagged-states/main.tex#L130)

## Boundary of the claim

The stated structural hypotheses suffice for the converse. We assume positive diagonal masses for the tested letters and do not claim necessity of each condition. The external zero-rate criterion and its application here have distinct scopes. An arbitrary Gram matrix need not have a cut representation.

## Scope of the verification

The criterion assumes diagonal symmetrizability and a binary-cut product representation. C223 tests a separate obstruction. It does not verify the general criterion.

## Model and boundary checks

At unit overlap the overlap factor remains constant. Pairwise criticality also leaves directed cycle obstructions possible. Rescaling the three-symbol example cannot repair the imbalance between products in opposite directions.

## Additional checks

After scaling the overlap term is $`g^{2m}`$, constant when $`g=1`$. For $`r<g^2`$ it dominates the crossed entropy term. In the converse each separating binary cut enters the triple product twice.

### [flagged-states](papers/flagged-states/main.tex)

Checked both directions of the critical criterion. The complex entry $`w/\overline{G_{yx}}`$ gives $`G_{yz}`$ in the weighted column identity. Its range inclusion allows a pseudoinverse for singular signals. Triangle balance comes from rank-one directional ratios, independently of Gram feasibility.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C223 | flags | Routine | Pass | [Replay](repro/receipts/flags/flags.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
