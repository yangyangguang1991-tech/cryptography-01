# H05 / Mathematical review

Exact simulation of full views from finite statistical experiments

[Statement](H05.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Equal sampling laws are merged first. A positive exponential moment of the stopping time is an existence condition. The uniform cap test also uses a common submeasure for every observable symbol.

For an included support, an input word of positive probability remains possible in the larger law. A deterministic cap also allows the same letter to be repeated to the cap, forcing a common output submeasure for every law containing it. A pairwise likelihood bound alone misses this constraint.

A hard cap needs a nonzero common submeasure for all relevant targets of an input letter. Pairwise intersections do not suffice.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [139 · Exact simulation with four stopping rules](papers/sequential-experiments/main.pdf)

[TeX source](papers/sequential-experiments/main.tex)

[Lines 82 to 93](papers/sequential-experiments/main.tex#L82-L93)  
For a stopped experiment the density is the product on each length cylinder. Wald's identity here needs integrability only for the finite-mean row. For cap zero, padding once supplies the same common submeasure.

[Lines 96 to 107](papers/sequential-experiments/main.tex#L96-L107)  
M has row j supported on subsets of j, so every term of the inverse series uses the domination in the correct direction. The mass equation forces normalization.

[Lines 110 to 124](papers/sequential-experiments/main.tex#L110-L124)  
The successful sublaw sums to $`P_j/(2d)`$, even with zero layers, since $`h_{ij}`$ is dominated by $`f_i`$. The restart argument uses the failure-weighted moment, allowing dependence between cost and success. Two overlapping incomparable supports separate the cap test from all pair tests.

## Boundary of the claim

The four resource classes are ordered. The constructive proof assumes free independent randomness and arbitrary output kernels. Identical supports alone do not guarantee a deterministic cap.

## Scope of the verification

Apply the pairwise conditions only when $`A_i\subseteq A_j`$, from $`i`$ to $`j`$. Disjoint point masses admit copying. A hard cap also requires common output submeasures for the observable letters.

## Model and boundary checks

Pairwise support intersections may coexist with an empty total intersection. For targets uniform on each two-element subset of a three-element set, a letter possible under all inputs has no common nonzero submeasure. The hard cap then fails.

## Additional checks

The stopped path comparison gives an absolute-continuity implication only along support inclusions. A bounded stopping rule has the stronger obstruction from a common repeated input letter. Equal input distributions must be merged before applying the support tests.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C064 | experiments | Routine | Pass | [Replay](repro/receipts/experiments/verify-experiments.py.txt) |
| S034 | [Program](proofs/example.py) | Supplementary | Pass | [Replay](repro/receipts/S034-recalculation.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
