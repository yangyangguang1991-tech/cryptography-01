# A10 / Mathematical review

The constant-field conjecture in the secret-sharing appendix

[Statement](A10.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Simple roots after the substitution allow a local Laurent-series expansion. The resulting embedding gives no bound of degree $`d`$ for the global splitting field. The finite-field estimate is an independent reproof with the prior result identified.

The roots at infinity lift separately because the leading roots are rational and the derivative there is nonzero. A degree-one residue field rules out extra constants. This argument uses fewer hypotheses than the subsequent tame genus bound. The attribution to Adams and Hyde applies to the constant-field step.

The independent argument establishes geometricity. Counting split translates also uses the stated divisibility, field-size and ramification conditions.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [029 · Constant fields and the weighted splitting probability in the conjectures of Bogdanov and Chen](papers/constant-fields/main.pdf)

[TeX source](papers/constant-fields/main.tex)

[Lines 70 to 182](papers/constant-fields/main.tex#L70-L182)  
A unique smallest valuation rules out any algebraic series with a nonzero tail after constant subtraction. The simple-root lift works because d is invertible and the d initial coefficients are distinct in the base field. Embedding a splitting field does not bound its global degree by the local degree.

[Lines 196 to 287](papers/constant-fields/main.tex#L196-L287)  
Transitivity gives $`d\le D\le d!`$. Under $`p>d`$ the group is tame. There are at most d geometric branch values. The identity Frobenius fibers give D points each and the remaining rational points cost at most dD. Substitution in Hasse-Weil yields both constants. The subsequent section converts this estimate to the weighted probability in Conjecture 12. The paper does not verify the remaining hypotheses of a sharing protocol.

## Boundary of the claim

This deduction uses Adams and Hyde, Proposition 6.1, and Micheli, Propositions 3.1 and 3.3. The weighted bound applies to sufficiently large primes at fixed degree. We claim no priority.

## Scope of the verification

The geometric input follows from Adams and Hyde, Proposition 6.1. Retain the tame-characteristic condition and the restriction on repeated-root shifts. The derivation is independent.

## Model and boundary checks

The counting statement holds for fixed degree and sufficiently large field under the stated divisibility and leading coefficient assumptions. Over the field of five elements the fourth degree example shows why divisibility alone cannot give the asymptotic conclusion.

## Additional checks

After the Laurent substitution the constant derivative at each residue root is nonzero because the degree divides q minus one. Frobenius fixes no nonconstant algebraic Laurent series over the ground field. Keep the separate counting estimate independent of this constant-field argument.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C019 | example | Routine | Pass | [Replay](repro/receipts/example/a10.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Counting the ordered arrangements

For the [preprint definition](https://opencryptology.org/2026/2008.pdf#page=5), a split polynomial with root multiplicities $`m_i`$ contributes $`1/\prod_i m_i!`$ to the sum over shifts. Each completely split, square-free shift therefore contributes exactly one. All other positive contributions occur at critical values, of which there are at most $`d-1`$ under the stated prime and divisibility hypotheses. If $`S`$ counts the square-free split shifts, the weighted probability lies between $`S/q`$ and $`(S+d-1)/q`$. The [counting argument](papers/constant-fields/main.pdf#page=4) gives the lower bound $`1/(2d!)`$ for fixed $`d`$ and sufficiently large admissible primes. This supplies the precise connection to [Conjecture 12](https://opencryptology.org/2026/2008.pdf#page=6).

The [constant-field statement](https://opencryptology.org/2026/2008.pdf#page=16) is Conjecture 23 in this version. [Adams and Hyde](https://arxiv.org/pdf/2504.13028v1#page=50) give the direct precedent. [Micheli](https://arxiv.org/pdf/1806.11492v2#page=6) supplies the counting estimates. The program checks finite examples. The general conclusions use the analytic argument.
