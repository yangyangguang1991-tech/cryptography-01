# Local state discrimination and simultaneous guesses

Information and Computation: Classical and Quantum · **Cryptography, Volume I** · CRY-01

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

[All subjects](../README.md) · [Catalog](../CATALOG.md) · [Verification](../CHECKS.md)

## CRY-01-L01 · Binary local simultaneous state discrimination for any number of players

For any finite number of players with finite classical questions and any joint prior including a hidden bit, the maximum probability that everyone guesses that bit is the same with classical, entangled and nonsignalling resources independent of the source.

Candidate answer to the arbitrary-player question in Section 1.2 of the cited work. For each fixed answer the players' threshold intervals are nested. The two unanimous outcomes are disjoint. The argument requires one common binary target and classical questions.

[Entry](../entries/L01/README.md) · [Technical papers from page 2](../entries/L01/L01.pdf#page=2) · [Review](../entries/L01/REVIEW.md) · [Evidence](../entries/L01/EVIDENCE.md)

## CRY-01-L02 · Optimal certificates and robustness for binary simultaneous guessing

For finite classical questions and one common binary label, an optimal simultaneous guessing strategy and a matching upper certificate can be obtained by a weighted bipartite cut.

The local marginal perturbation problem uses its own linear constraints, with averaging over orbits of joint linear-program variables when the constraints and prior are invariant. General multi-label conflict graphs need not be bipartite.

[Entry](../entries/L02/README.md) · [Technical papers from page 2](../entries/L02/L02.pdf#page=2) · [Review](../entries/L02/REVIEW.md) · [Evidence](../entries/L02/EVIDENCE.md)

## CRY-01-L03 · Simultaneous parity guessing for arbitrary player and copy counts

Let $`S_i`$ be independent fair bits and player $`j`$ see $`S_i+N_{ji}`$ modulo two. Put $`N_i=(N_{ji})_j`$ and take all sums over $`\mathbb F_2`$. The entire noise array is independent of the secrets but may be correlated. For the single target $`\sum_i S_i`$ the optimum is $`\max(1/2,\|\mathcal L(\sum_i N_i)\|_\infty)`$.

For two players with independent flips of probability $`1/10`$, use $`\max(1/2,(1+(4/5)^n)^2/4)`$. The first exact half is at four copies. Guessing every individual bit is a different payoff.

[Entry](../entries/L03/README.md) · [Technical papers from page 2](../entries/L03/L03.pdf#page=2) · [Review](../entries/L03/REVIEW.md) · [Evidence](../entries/L03/EVIDENCE.md)

## CRY-01-L04 · Finite cutoffs under general classical noise

For a finite observation alphabet, use vertices $`(j,x)`$ indexed by player $`j`$ and local observation $`x`$. Join vertices appearing together in each positive-probability tuple. Let $`C`$ be the common component and $`S`$ the hidden sign. For at least two players assume each local observation in each component permits both signs. For all sufficiently large $`n`$ with independent and identically distributed copies, the common parity success is $`(1+(\mathbb E|\mathbb E[S\mid C]|)^n)/2`$.

Under the stated support assumptions the eventual success equals one half exactly when $`\mathbb E[S\mid C]=0`$ almost surely. Indeed $`\mathbb E|\mathbb E[S\mid C]|`$ vanishes exactly then. If both players observe the same fair bit independent of the fair target, there are two components and the success is one half for every length. Deterministic components can instead be handled by conditioning on their locations.

[Entry](../entries/L04/README.md) · [Technical papers from page 2](../entries/L04/L04.pdf#page=2) · [Review](../entries/L04/REVIEW.md) · [Evidence](../entries/L04/EVIDENCE.md)

## CRY-01-L05 · Finite cutoffs for noncommuting or entangled quantum inputs

For two players receiving independent copies of a fair binary source with conditional joint states positive definite on the entire finite local tensor product, collective local measurements and independent shared entanglement eventually give simultaneous parity success exactly $`1/2`$. Write $`\lambda`$ for the smaller joint minimum eigenvalue. It suffices that $`(1-\lambda/4)^n\le\sqrt2-1`$.

Full-rank marginals alone do not imply the required joint support. The constant strategy uses the fair prior and only one parity bit.

[Entry](../entries/L05/README.md) · [Technical papers from page 2](../entries/L05/L05.pdf#page=2) · [Review](../entries/L05/REVIEW.md) · [Evidence](../entries/L05/EVIDENCE.md)
