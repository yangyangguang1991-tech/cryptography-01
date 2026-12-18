# L05 / Mathematical review

Finite cutoffs for noncommuting or entangled quantum inputs

[Statement](L05.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The coefficient lower bound is $`49/64-1/64-1/4=1/2`$. The inverse construction also needs the partial-trace normalization. The noncommuting example and the entangled example test distinct properties.

The two local registers are selected independently conditional on the input bit. With $`b=\lambda/8`$, the joint lower bound divided by $`\lambda`$ is at least $`49/64-1/64-1/4=1/2`$. Two players give the squared success term, and the cutoff follows by solving $`(1+t)^2/4\le1/2`$.

The general estimate is sufficient. The specific rank and marginal example uses a lower bound at three copies and an upper bound at four.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [107 · Simultaneous parity guesses with classical and quantum signals](papers/parity-cutoffs/main.pdf)

[TeX source](papers/parity-cutoffs/main.tex)

[Lines 81 to 91](papers/parity-cutoffs/main.tex#L81-L91)  
A common threshold simultaneously saturates the two unanimity constraints for a binary target. Translation removes all dependence beyond parity. The Fourier decay uses the translated support span, avoiding a periodic coset.

[Lines 93 to 110](papers/parity-cutoffs/main.tex#L93-L110)  
Centered tensor blocks retain the one-copy gap by domination on one factor. Cauchy-Schwarz gives variance at most (1-gamma) times one minus squared mean. Each disagreement costs at least 2/m, yielding the stated cutoff.

[Lines 112 to 124](papers/parity-cutoffs/main.tex#L112-L124)  
The numerator has positive lower bound. In its marginal the opposite coefficient is $`ab(a-b)-ab(a^2-b^2)=0`$. The intended coefficient is $`(a-b)(a^2+b^2)`$. The two selected halves of different pre-shared states are independent, as required for the cross term. Direct comparison at copies three and four confirms sharpness of the example.

## Boundary of the claim

Full-rank marginals alone do not imply the required joint support. The constant strategy uses the fair prior and only one parity bit.

## Scope of the verification

The local preparation equations require positivity as well as correct traces. Full rank of each marginal alone does not ensure the hypotheses.

## Model and boundary checks

Full-rank marginal states do not imply a full-rank joint state. A common noise bit can preserve an advantage at every finite length. The four-copy threshold uses both the explicit simulation and lower bounds at smaller lengths.

## Additional checks

Partial traces fix the two seed marginals uniquely. Substitution in the joint inverse leaves a positive numerator since 49/64 - 1/64 - 1/4 = 1/2. This step uses a positive joint eigenvalue on the full tensor product.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C118 | signals | Routine | Pass | [Replay](repro/receipts/signals/verify-cutoff.py.txt) |
| C119 | signals | Routine | Pass | [Replay](repro/receipts/signals/verify-joint.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
