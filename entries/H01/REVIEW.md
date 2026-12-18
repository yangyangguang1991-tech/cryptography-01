# H01 / Mathematical review

Optimal finite interaction for families of hidden anomaly sets

[Statement](H01.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Outside the forced set the background law is unchanged. Ordered messages reveal no call times. Termination is required against deviations. An infimum over finite caps need not be attained at a prescribed cap.

If a set is contained in another, an honest path possible for the larger forced set is possible for the smaller one. The direction of absolute continuity matters. The exponential-tail construction attains the game value. A bounded simulator with several maximal members is only guaranteed approximation.

The bounded-simulation infimum ranges over all finite caps. A single prescribed cap can give a different value.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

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

## [139 · Exact simulation with four stopping rules](papers/sequential-experiments/main.pdf)

[TeX source](papers/sequential-experiments/main.tex)

[Lines 82 to 93](papers/sequential-experiments/main.tex#L82-L93)  
For a stopped experiment the density is the product on each length cylinder. Wald's identity here needs integrability only for the finite-mean row. For cap zero, padding once supplies the same common submeasure.

[Lines 96 to 107](papers/sequential-experiments/main.tex#L96-L107)  
M has row j supported on subsets of j, so every term of the inverse series uses the domination in the correct direction. The mass equation forces normalization.

[Lines 110 to 124](papers/sequential-experiments/main.tex#L110-L124)  
The successful sublaw sums to $`P_j/(2d)`$, even with zero layers, since $`h_{ij}`$ is dominated by $`f_i`$. The restart argument uses the failure-weighted moment, allowing dependence between cost and success. Two overlapping incomparable supports separate the cap test from all pair tests.

## Boundary of the claim

Timing, port identities and private queries are hidden unless explicitly communicated. The infimum ranges over all finite caps, which may increase with the required accuracy. Several maximal members can still permit attainment. For $`\{1,2\}`$ and $`\{1,3\}`$ at common $`q`$, querying port one $`v`$ times and accepting only all ones gives a constant honest view and null acceptance $`q^v`$. This is optimal by the likelihood of the all-ones path, and simulation needs no calls. The bounded-simulation infimum ranges over all finite caps. A single prescribed cap can give a different value.

## Scope of the verification

A hard cap guarantees the infimum. Announcing a maximal member first may require a common branch in that protocol. The shared-port example attains the value with no simulator queries despite two incomparable maxima.

## Model and boundary checks

Fix public history before splicing private tapes. When two singleton alternatives demand disjoint perfect views, every bounded simulator still has a common all-ones branch. The optimum in this hard-cap model may therefore be an infimum.

## Additional checks

For fixed dishonest coins every descent request has identical content. Survival exposes a complete prefix without identifying the position of the zero. On each positive cylinder the prover and verifier constraints factor after the public messages are fixed. The small common branch proves an infimum guarantee under a hard cap.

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
| S033 | [Program](proofs/example.py) | Supplementary | Pass | [Replay](repro/receipts/S033-recalculation.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
