# H02 / Mathematical review

Exact asymptotics and computable constants for hidden chains

[Statement](H02.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

No mixture of stationary policies attains the optimum in the exceptional game. Changing the final decision suffices. Under the explicit root repetition restriction the new lower coefficient exceeds the unrestricted value by $`32/35445`$.

Every descendant of a critical member has minimum background at least the critical value, hence exactly that value by maximality. A critical state with no live omitting descendant has degree zero via the sentinel $`-1`$. Noncritical geometric waits cannot create a further leading power.

The finite classification covers the stated two families of background rates. The limiting coefficient must be extended continuously at a boundary prior.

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

The rational-coefficient and finite-computability conclusions concern rational backgrounds in this model. A finite description at each fixed prior does not give one finite payoff matrix valid simultaneously for all priors. C061 covers 236 of the 368 specified three-port games. A separate calculation here covers all 368, including the other 132. No classification over all background parameters follows.

## Scope of the verification

C061 covers 236 games. S025 verifies all 368, including the other 132. Mixtures of stationary policies suffice in 367. In the exceptional game a final change lowers the leading coefficient from $`704/501`$ to $`352/255`$. The enumeration uses only two specified rate vectors.

## Model and boundary checks

The leading term for each fixed prior need not be continuous at the boundary. Optimize its continuous extension. In the exceptional three-port game no mixture of stationary policies attains the optimum. Changing only the final decision suffices to reduce the coefficient from $`704/501`$ to $`352/255`$.

## Additional checks

The degree uses all omitting descendants, including the ones reached after several exposed covers. Full support at each prefix is essential to the lower bound. A boundary prior can have a smaller pointwise leading coefficient, which is why the maximization uses the continuous extension.

### [leading-constants](papers/leading-constants/main.tex)

For a fixed linear comparison of actions the intersection residual has eventual sign. At boundary priors it is the decreasing upper approximation with a summable safe tail that gives upper semicontinuity. For the convex description, discard only vanishing weights and retain their possible positive contributions as slack. In the four-port obstruction the h-column lower bound applies before minimizing over policies.

### [hidden-chains](papers/hidden-chains/main.tex)

A surviving row only needs the exposed prefix. If a public reply is possible at an earlier chain member, exact simulation transfers its positivity down to the exposed member. No response is needed below the exposed prefix until another zero. The common no-request submeasure in the cap proof is valid for a greatest member.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C057 | asymptotic | Routine | Pass | [Replay](repro/receipts/asymptotic/verify-program.py.txt) |
| C058 | asymptotic | Routine | Pass | [Replay](repro/receipts/asymptotic/tail-chains.py.txt) |
| C059 | asymptotic | Routine | Pass | [Replay](repro/receipts/asymptotic/verify-infinite-faces.py.txt) |
| C060 | asymptotic | Routine | Pass | [Replay](repro/receipts/asymptotic/regularized.py.txt) |
| C061 | asymptotic | Routine | Pass | [Replay](repro/receipts/asymptotic/coefficient-game.py.txt) |
| S025 | [Program](proofs/three_port.py) | Supplementary | Pass | [Replay](repro/receipts/S025-recalculation.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
