# R04 / Mathematical review

Reducing the high-noise zero-rate question to a uniform 14-cell source

[Statement](R04.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Public mixing transfers a lower-noise construction with coefficient $`(1+x)/(1+y)`$. The threshold normalization gives equal cell weights after filtering. This transfer alone does not decide the critical point.

The useful fraction of calls is $`(1+x)/(1+y)\le1`$. The scaling goes with the call being simulated, so zero at the critical point propagates to larger noise. For $`q=2`$, the four light, eight mixed and two heavy cells give the fourteen-cell support.

The lower-noise source simulates the higher-noise source, so the positive-rate implication runs back toward lower noise.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [118 · From positive rate to finite rectangles](papers/positive-rectangles/main.pdf)

[TeX source](papers/positive-rectangles/main.tex)

[Lines 84 to 105](papers/positive-rectangles/main.tex#L84-L105)  
Gohari, Gunlu and Kramer, Theorem 4(ii), uses disjoint sets and the strict Renyi comparison. Randomized weights are implemented locally with an explicit rejection symbol. Taylor expansion cancels the two first-order terms and leaves half the displayed gap.

[Lines 107 to 116](papers/positive-rectangles/main.tex#L107-L116)  
Pairing orders makes the tilted log ratio centered. Chebyshev gives the needed subexponential loss, also at variance zero.

[Lines 118 to 125](papers/positive-rectangles/main.tex#L118-L125)  
Public replacement at a higher cross weight has no added conditional information because its ordered mixed cell is already identified by Eve. Both filters at the critical point preserve positivity, not the numerical rate. Specified the correct heavy label for a Latin square with arbitrary indexing.

Further derivation in this text  
[Line 125](papers/positive-rectangles/main.tex#L125)

## Boundary of the claim

The reduction preserves the quantifier over all finite blocklengths. Monotonicity gives an initial interval of positivity. It does not by itself decide membership at a boundary or the uniform source's rate.

## Model and boundary checks

At order one, parameter zero gives a shared private bit and parameter one gives independent observations. This rules out a converse to the noise monotonicity implication. At the four-letter critical point, both local retention filters are needed for equivalence.

## Additional checks

Public simulation implies that positive rate at $`y`$ gives positive rate at $`x`$ when $`x\le y`$. The reverse implication can fail. The two local filters separately prove equivalence of positivity between the critical four-letter source and the uniform fourteen-cell source.

### [positive-rectangles](papers/positive-rectangles/main.tex)

Checked the necessity bound by replacing total mass by matched mass in the negative term. The two opposite matched laws give a symmetric tilted likelihood ratio on their common support. A zero variance causes no extra loss in the concentration step. The strict overlap inequality remains necessary, including when the crossed mass vanishes.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C213 | two-copy | Routine | Pass | [Replay](repro/receipts/two-copy/verify-symmetric-two.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Exact example

Verify the one-letter-class example by its exact joint masses. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.
