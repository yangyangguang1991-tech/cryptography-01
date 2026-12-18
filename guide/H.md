# Hidden ports and finite verification games

Information and Computation: Classical and Quantum · **Cryptography, Volume I** · CRY-01

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

[All subjects](../README.md) · [Catalog](../CATALOG.md) · [Verification](../CHECKS.md)

## CRY-01-H01 · Optimal finite interaction for families of hidden anomaly sets

A positive instance forces all ports in one member of a finite nonempty family of nonempty sets to return one. The null ports are independent with success probabilities $`0<q_i<1`$. With one prover, perfect completeness and exact honest full-view simulation, the minimum worst-case null acceptance at $`v`$ queries is the maximum of the survival game values over the maximal members. A simulator with an exponential tail attains this value. The infimum over protocols with finite deterministic simulation caps is the same. The cap may grow as the target accuracy increases.

Timing, port identities and private queries are hidden unless explicitly communicated. The infimum ranges over all finite caps, which may increase with the required accuracy. Several maximal members can still permit attainment. For $`\{1,2\}`$ and $`\{1,3\}`$ at common $`q`$, querying port one $`v`$ times and accepting only all ones gives a constant honest view and null acceptance $`q^v`$. This is optimal by the likelihood of the all-ones path, and simulation needs no calls. The bounded-simulation infimum ranges over all finite caps. A single prescribed cap can give a different value.

[Entry](../entries/H01/README.md) · [Technical papers from page 3](../entries/H01/H01.pdf#page=3) · [Review](../entries/H01/REVIEW.md) · [Evidence](../entries/H01/EVIDENCE.md)

## CRY-01-H02 · Exact asymptotics and computable constants for hidden chains

For a fixed finite nonempty family of nonempty forced-one sets and fixed independent background probabilities $`0<q_i<1`$, the hidden-chain survival optimum has the asymptotic form $`C v^D\rho^v(1+o(1))`$. The base is $`\rho=\max_S\min_{i\in S}q_i`$. Among 368 specified three-port games, mixtures of stationary policies attain the optimum leading coefficient in 367. In the exceptional game a change on the final query suffices.

The rational-coefficient and finite-computability conclusions concern rational backgrounds in this model. A finite description at each fixed prior does not give one finite payoff matrix valid simultaneously for all priors. C061 covers 236 of the 368 specified three-port games. A separate calculation here covers all 368, including the other 132. No classification over all background parameters follows.

[Entry](../entries/H02/README.md) · [Technical papers from page 5](../entries/H02/H02.pdf#page=5) · [Review](../entries/H02/REVIEW.md) · [Evidence](../entries/H02/EVIDENCE.md)

## CRY-01-H03 · Hit counts and fractional covers of hidden sets

For a common background probability $`0\le q<1`$ and $`0<s<1`$, let $`t(s)`$ be the least null audit budget such that each fixed member is missed with probability at most $`s`$. With isolated holders, shared coins and exact simulation the minimum sum $`N`$ of the two caps for error at most $`s`$ satisfies $`t(s)\le N\le2(t(s)+1)`$ and has order $`\tau_f/(1-q)`$ at fixed error. Here $`\tau_f`$ is minimum fractional hitting weight.

The cap formula concerns a single informed prover. One prover knows the entire member and sees only ordered messages, with the calls and their timing private. For $`0<q<1`$ and $`\tau\ge2`$, the minimum simulator cap achieving some worst-case null acceptance strictly below one is $`\lceil\tau/2\rceil`$. At $`\tau=1`$ it is zero. For two singleton alternatives with $`q=1/2`$, simulator cap one forces worst-case null acceptance at least $`1/2`$. Splitting the simulator law according to its query and applying weighted Cauchy--Schwarz yields this bound in the supporting paper. For a separate comparison, take three singleton alternatives at background probability one half. Strict soundness requires a simulator cap of two calls in the informed model. Isolation allows a simulator cap of one with worst null acceptance eleven twelfths. The budget is the minimum sum of caps at specified error. The separate strict comparison uses three singleton alternatives and counts simulator calls.

[Entry](../entries/H03/README.md) · [Technical papers from page 2](../entries/H03/H03.pdf#page=2) · [Review](../entries/H03/REVIEW.md) · [Evidence](../entries/H03/EVIDENCE.md)

## CRY-01-H04 · Adaptive lists for one hidden anomaly position

For $`1\le d\le m`$ and $`0<q<1`$, one port among $`m`$ always answers one. All other ports answer independent Bernoulli $`q`$ bits. With at most $`T`$ adaptive queries and a list of size $`d`$, the maximum prior hit probability is $`\sum_{j=1}^m\pi_{(j)}\Pr(Z\ge j-d)`$, with descending prior masses and $`Z`$ binomial with parameters $`T,1-q`$.

For a message reporting the sole exceptional index, the optimal simulation distance is one minus the value at $`d=1`$. This equality concerns that first message. Additional messages can carry further distinguishing information.

[Entry](../entries/H04/README.md) · [Technical papers from page 2](../entries/H04/H04.pdf#page=2) · [Review](../entries/H04/REVIEW.md) · [Evidence](../entries/H04/EVIDENCE.md)

## CRY-01-H05 · Exact simulation of full views from finite statistical experiments

Consider exact sequential simulation of target laws $`P_i`$ from independent draws of one of finitely many finite-alphabet laws $`Q_i`$. Equal input laws must have equal targets. Merge them first. For targets on a standard Borel space, only ordered pairs with input support inclusion enter the absolute continuity, relative entropy and likelihood moment tests for almost sure, integrable and exponentially integrable stopping times. The last test asks for some positive exponential moment, with no prescribed rate. A deterministic cap also requires uniform domination and a nonzero common submeasure for each observable letter.

The four resource classes are ordered. The constructive proof assumes free independent randomness and arbitrary output kernels. Identical supports alone do not guarantee a deterministic cap.

[Entry](../entries/H05/README.md) · [Technical papers from page 2](../entries/H05/H05.pdf#page=2) · [Review](../entries/H05/REVIEW.md) · [Evidence](../entries/H05/EVIDENCE.md)

## CRY-01-H06 · Layered sets, local balance and adaptive recursion

For a forced-one family ordered by inclusion, assume all minimal members are on level one and every cover joins consecutive levels. Assume that members at the same level have equal size. With a common port parameter, local balance then permits an exact scalar survival recursion. This covers a single maximal member with regular layers and extends to a prefix-dependent recursion for asymmetric families. The one-step retention probability from level $`j`$ to a random child is $`n_{j-1}/n_j`$ for an individual port, where $`n_j`$ is the common member size.

Local balance suffices for the displayed formula. Without it, a different scalar recursion can still exist. For a five-port root with children $`\{1,2\}`$, $`\{1,3\}`$ and $`\{4,5\}`$ the retention probabilities at ports one and four sum to one and cannot both equal $`2/5`$. Uniformly choosing between these two ports nevertheless gives survival probability $`1/2`$ conditional on a zero at the root, as proved in the accompanying chain analysis. The scalar balance hypothesis includes equal cardinalities within each level. Equal port marginals alone do not give this condition.

[Entry](../entries/H06/README.md) · [Technical papers from page 2](../entries/H06/H06.pdf#page=2) · [Review](../entries/H06/REVIEW.md) · [Evidence](../entries/H06/EVIDENCE.md)
