# H06 / Mathematical review

Layered sets, local balance and adaptive recursion

[Statement](H06.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Minimal sets start on the first level and covers skip no levels. Equal sizes within each level convert local balance into a retention probability. Without balance the prefix of the chain can matter.

In the five-port example a uniform draw hits the two-element child with probability $`2/5`$. Retention kills the chain at zero. The uniform survival coefficient is $`3/5`$, whereas the optimum is $`1/2`$.

The scalar balance hypothesis includes equal cardinalities within each level. Equal port marginals alone do not give this condition.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [085 · Sharp survival asymptotics and finite rational certificates](papers/leading-constants/main.pdf)

[TeX source](papers/leading-constants/main.tex)

[Lines 84 to 107](papers/leading-constants/main.tex#L84-L107)  
The degree comparison uses every critical submember, including those reached only after skipped covers. At equality of rates a first omission with positive mass gives the required lower forcing.

[Lines 110 to 119](papers/leading-constants/main.tex#L110-L119)  
For ordered vector payoffs, the sign of each intersection residual stabilizes before one selects a tail action. Rational verification uses the binomial-basis consecutive ratios.

[Lines 122 to 137](papers/leading-constants/main.tex#L122-L137)  
The extension at zero coordinates needs the safe-tail upper semicontinuity argument and one-sided grid domination. Pointwise convergence by itself would not suffice.

[Lines 139 to 142](papers/leading-constants/main.tex#L139-L142)  
Rational affine relations preserve all vanishing leading coefficients on the relative neighborhood.

[Lines 145 to 184](papers/leading-constants/main.tex#L145-L184)  
Bounded positive-weight rows survive the subsequence limit. Unbounded vanishing-weight rows give only nonnegative slack. In a base case a bounded diagonal table eventually uses safe actions, and summable increments admit lexicographic extreme choices. This justifies finite mixtures in the enumeration.

[Lines 186 to 193](papers/leading-constants/main.tex#L186-L193)  
The h-column survives with probability at least $`2^{-t}`$ for every policy, giving the lower estimate for the last two branches.

Further derivation in this text  
[Line 193](papers/leading-constants/main.tex#L193)

## [139 · Exact simulation with four stopping rules](papers/sequential-experiments/main.pdf)

[TeX source](papers/sequential-experiments/main.tex)

[Lines 82 to 93](papers/sequential-experiments/main.tex#L82-L93)  
For a stopped experiment the density is the product on each length cylinder. Wald's identity here needs integrability only for the finite-mean row. For cap zero, padding once supplies the same common submeasure.

[Lines 96 to 107](papers/sequential-experiments/main.tex#L96-L107)  
M has row j supported on subsets of j, so every term of the inverse series uses the domination in the correct direction. The mass equation forces normalization.

[Lines 110 to 124](papers/sequential-experiments/main.tex#L110-L124)  
The successful sublaw sums to $`P_j/(2d)`$, even with zero layers, since $`h_{ij}`$ is dominated by $`f_i`$. The restart argument uses the failure-weighted moment, allowing dependence between cost and success. Two overlapping incomparable supports separate the cap test from all pair tests.

## [077 · Private queries and saturated chains](papers/hidden-chains/main.pdf)

[TeX source](papers/hidden-chains/main.tex)

[Lines 82 to 100](papers/hidden-chains/main.tex#L82-L100)  
A private history is realizable below the current set by the downward absolute-continuity relation and factorization of the two tapes after freezing the message sequence. The fallback to an arbitrary response can occur only on a dead branch. A fixed cheating tape sees identical requests, which fixes a chain.

[Lines 102 to 104](papers/hidden-chains/main.tex#L102-L104)  
The common all-ones sublaw works under a greatest element. A common accepting branch suffices for the protocol announcing a maximum first. Several incomparable maxima can also admit direct attainment without this branch.

[Lines 107 to 121](papers/hidden-chains/main.tex#L107-L121)  
Corrected a missing bottom-level condition. A maximal singleton disjoint from a two-point minimal member gives vacuous balance but unequal scalar values. The prefix recursion has no grading hypothesis.

Further derivation in this text  
[Line 114](papers/hidden-chains/main.tex#L114)

## Boundary of the claim

Local balance suffices for the displayed formula. Without it, a different scalar recursion can still exist. For a five-port root with children $`\{1,2\}`$, $`\{1,3\}`$ and $`\{4,5\}`$ the retention probabilities at ports one and four sum to one and cannot both equal $`2/5`$. Uniformly choosing between these two ports nevertheless gives survival probability $`1/2`$ conditional on a zero at the root, as proved in the accompanying chain analysis. The scalar balance hypothesis includes equal cardinalities within each level. Equal port marginals alone do not give this condition.

## Model and boundary checks

In the five-port example the hit probability, survival after a zero and optimal survival are different quantities. The layer recursion also assumes that covers do not skip levels and that all elements of a given level have equal set size.

## Additional checks

Local balance suffices for the size-based recursion. For children of a five-port root a different query distribution and matching prior yield coefficient $`1/2`$ even though uniform retention $`2/5`$ is impossible.

### [leading-constants](papers/leading-constants/main.tex)

For a fixed linear comparison of actions the intersection residual has eventual sign. At boundary priors it is the decreasing upper approximation with a summable safe tail that gives upper semicontinuity. For the convex description, discard only vanishing weights and retain their possible positive contributions as slack. In the four-port obstruction the h-column lower bound applies before minimizing over policies.

### [hidden-chains](papers/hidden-chains/main.tex)

A surviving row only needs the exposed prefix. If a public reply is possible at an earlier chain member, exact simulation transfers its positivity down to the exposed member. No response is needed below the exposed prefix until another zero. The common no-request submeasure in the cap proof is valid for a greatest member.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C054 | chains | Routine | Pass | [Replay](repro/receipts/chains/verify-chains.py.txt) |
| C055 | chains | Routine | Pass | [Replay](repro/receipts/chains/verify-minimax.py.txt) |
| C056 | chains | Routine | Pass | [Replay](repro/receipts/chains/verify-nested.py.txt) |
| C057 | asymptotic | Routine | Pass | [Replay](repro/receipts/asymptotic/verify-program.py.txt) |
| C058 | asymptotic | Routine | Pass | [Replay](repro/receipts/asymptotic/tail-chains.py.txt) |
| C059 | asymptotic | Routine | Pass | [Replay](repro/receipts/asymptotic/verify-infinite-faces.py.txt) |
| C060 | asymptotic | Routine | Pass | [Replay](repro/receipts/asymptotic/regularized.py.txt) |
| C061 | asymptotic | Routine | Pass | [Replay](repro/receipts/asymptotic/coefficient-game.py.txt) |
| S035 | [Program](proofs/example.py) | Supplementary | Pass | [Replay](repro/receipts/S035-recalculation.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
