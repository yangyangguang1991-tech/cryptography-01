# R13 / Mathematical review

Critical zero-rate certificates and a five-symbol obstruction

[Statement](R13.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

A binary cut restricts to either a constant partition of a triple or a split of type one plus two. The squared overlap competes with the crossed ratio. The conditional error probability includes the acceptance denominator.

The five chosen coefficients sum to one. A subset with integral coefficient sum $`t`$ contributes $`t(1-t)\le0`$. For $`r=31/32`$, the proposed distances instead give $`4(1-r^{10})-6(1-r^6)>0`$. This obstructs the auxiliary certificate. It does not establish positive rate.

The error flags must be mutually orthogonal and perpendicular to every matching state. Pairwise orthogonality alone leaves the model underspecified.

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

The five-letter source and every positive finite tensor power of it fail this certificate test. Each four-letter restriction has a certificate, which also tensors on that restriction. It does not establish positive distillable key for the five-letter example. The error flags must be mutually orthogonal and perpendicular to every matching state. Pairwise orthogonality alone leaves the model underspecified.

## Model and boundary checks

With unit diagonal weights and directed masses two and one half, the arithmetic and geometric means are $`5/4`$ and one. This distinguishes the intermediate pair estimates. The five-letter obstruction concerns powers of the full source. Each four-letter restriction retains its own tensor certificate.

## Additional checks

Mishra and Senthilkumar give the arithmetic-mean estimate in Eq. (S20). Applying Cauchy–Schwarz to the component sum in Eq. (S21) gives the geometric mean. Lemma S5 addresses a critical three-symbol case. The five-letter obstruction persists under tensor powers of the full source and leaves key positivity undecided.

### [flagged-states](papers/flagged-states/main.tex)

Checked both directions of the critical criterion. The complex entry $`w/\overline{G_{yx}}`$ gives $`G_{yz}`$ in the weighted column identity. Its range inclusion allows a pseudoinverse for singular signals. Triangle balance comes from rank-one directional ratios, independently of Gram feasibility.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C223 | flags | Routine | Pass | [Replay](repro/receipts/flags/flags.py.txt) |
| C225 | critical | Routine | Pass | [Replay](repro/receipts/critical/verify-estimator.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Exact example

Check the directed-mean distinction and the five-letter cut obstruction. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.
