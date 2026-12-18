# Distribution testing, zero knowledge and communication

Information and Computation: Classical and Quantum · **Cryptography, Volume I** · CRY-01

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

[All subjects](../README.md) · [Catalog](../CATALOG.md) · [Verification](../CHECKS.md)

## CRY-01-F01 · One-round statistical zero knowledge for farness of arbitrary distributions

Two isolated provers know one distribution each on $`k`$ letters. For arbitrary fixed $`0\le a<e\le1`$ distinguish total variation at most $`a`$ from at least $`e`$. With fixed positive correctness and simulation errors, one simultaneous question and answer per prover suffice with $`O(1)`$ samples for each of verifier and simulator and $`O(\log k)`$ communication. The simulation is for the honest verifier. In the base protocol the perfect individual simulator is given the prover's role.

Candidate answer to Open Problem 4 on page 22 of arXiv:2611.26951v1. The ECCC numbering differs. Honest-verifier simulation includes all coins and samples. Malicious deviations are a separate question, numbered 2 in that version. The constants need not be uniform as the thresholds approach each other.

[Entry](../entries/F01/README.md) · [Technical papers from page 3](../entries/F01/F01.pdf#page=3) · [Review](../entries/F01/REVIEW.md) · [Evidence](../entries/F01/EVIDENCE.md)

## CRY-01-F02 · Separate sample budgets for a malicious verifier and a simulator

Use $`M`$ for the sample cap on honest and deviating verifiers and $`S`$ for the simulator. For fixed thresholds, decision error in $`(0,1/8]`$ and simulation error in $`[0,1/8]`$, $`S=\Omega(M)`$. For $`0<a<e<1`$ also $`S=\Omega(\min\{\tfrac{k}{\log(2+M)},\tfrac{k^2}{M^2}\})`$. For $`a=0<e<1`$ also $`S=\Omega(k/\sqrt M)`$.

Classical capped verifier, $`k\ge3`$, positive correctness error and possibly zero simulation error. The disjoint endpoint requires its own argument. This is a farness-specific tradeoff.

[Entry](../entries/F02/README.md) · [Technical papers from page 3](../entries/F02/F02.pdf#page=3) · [Review](../entries/F02/REVIEW.md) · [Evidence](../entries/F02/EVIDENCE.md)

## CRY-01-F03 · Sample regimes for malicious verifiers with comparable budgets

For the two-distribution malicious-verifier problem, minimize the larger sample budget. At fixed $`0\le a<e<1`$ and fixed small errors the order is $`k^{2/3}`$. At fixed $`a<e=1`$ it is $`\sqrt k`$.

The two budgets may have different constant factors. The cap on deviating verifiers remains the verifier budget. We do not require the same numerical cap for the simulator. Changing $`a`$, $`e`$ or confidence with $`k`$ requires the separate inequalities and their constants. No simultaneous time optimum is claimed. The relative-interior polynomial argument needs the far threshold below one. Ignored real draws still contribute to the degree.

[Entry](../entries/F03/README.md) · [Technical papers from page 4](../entries/F03/F03.pdf#page=4) · [Review](../entries/F03/REVIEW.md) · [Evidence](../entries/F03/EVIDENCE.md)

## CRY-01-F04 · Communication near optimal honest-verifier privacy

For fixed $`0<a<e<1`$, $`0<s<c<1`$ and sufficiently large fixed sample cap $`m`$, approaching optimum honest simulation error costs $`(2n+o(1))\log_2 k`$ worst-case bits as $`k`$ grows. Here $`n=m`$ unless the boundary randomization permits the deletion of one trial, as specified below. We require $`B_m(s)>c`$ and the finite inequalities in the supporting communication proof, including its test for a randomized boundary. They hold for all sufficiently large $`m`$ in this interior range. The converse allows a single sampling simulator with worst-case budget $`o(\sqrt{k})`$. The construction uses at most $`n`$ simulator draws. Both communication schedules count all transmitted bits and expose no free timing information.

The converse uses fixed local algorithms at each alphabet size. For classical strategies selected separately for each far pair, it requires a simulator on each side using the local law and a constant number of opposite samples. Both full-tape simulation errors, including shared coins, must vanish. The endpoint $`a=0`$ requires separate conditions.

[Entry](../entries/F04/README.md) · [Technical papers from page 3](../entries/F04/F04.pdf#page=3) · [Review](../entries/F04/REVIEW.md) · [Evidence](../entries/F04/EVIDENCE.md)

## CRY-01-F05 · Finite-communication feasibility and obstructions to equality

For $`0\le a<e<1`$ and $`0<s<c<1`$, there exist finite classical communication trees at sample budget $`m`$, one for each alphabet size $`k`$, that meet near acceptance at most $`s`$ and far acceptance at least $`c`$ on general alphabets exactly when $`c<B_m(s)`$. For each $`k`$ the same local honest rules apply to every input pair, each rule using only its own distribution and allowed randomness.

The attainable binary testing curve alone cannot settle equality on general alphabets. The entangled extension requires input-independent initial resources and the stated soundness model. If strategies can depend on the pair, take $`a=0`$, $`e=s=1/2`$, $`m=1`$. A prover can hardwire a maximum-posterior source table and guess the origin of a fair mixture draw. Near identical laws give success $`1/2`$ against any table, and far success is at least $`3/4=B_1(s)`$. This removes the strict boundary in that example.

[Entry](../entries/F05/README.md) · [Technical papers from page 3](../entries/F05/F05.pdf#page=3) · [Review](../entries/F05/REVIEW.md) · [Evidence](../entries/F05/EVIDENCE.md)

## CRY-01-F06 · Best simulation error at a finite sample budget

Fix $`0\le a<e<1`$, $`0<s<c<1`$ and total sample cap $`m\ge1`$ with strict binomial feasibility. One simulator per alphabet size must approximate the full view uniformly over far pairs with $`o(\sqrt k)`$ draws. The error infimum is $`\min_z\sup_\mu\min_{\theta\in\mathcal A_\mu}\mathcal L_\mu(\theta,z)`$. For rational parameters finite linear programs approximate it from both sides.

The simulator distribution precedes the choice of reliability law. The table may depend on that law. Exact rational programs require rational input parameters. A finite protocol need not attain the infimum. For context, at $`a=0`$, $`0<e<1`$ and sufficiently large fixed $`m`$, the separate CRY-01-F05 theorem gives equality to its thinning benchmark for $`s/c>1/2`$ and a strict improvement for $`s/c\le1/2`$. Strict improvement at zero near distance requires a far threshold below one. The disjoint endpoint permits exact simulation in the stated example.

[Entry](../entries/F06/README.md) · [Technical papers from page 3](../entries/F06/F06.pdf#page=3) · [Review](../entries/F06/REVIEW.md) · [Evidence](../entries/F06/EVIDENCE.md)

## CRY-01-F07 · Joint costs of near-zero privacy error and correctness

For $`k\ge2`$ and fixed $`0\le a<e<1`$, let $`L=1+\log(1/\delta)`$ and $`H=1+\log(1/\eta)`$ for correctness and honest simulation errors. Take $`0<\delta\le\delta_0<1/2`$ for fixed $`\delta_0`$, and $`H=\infty`$ at $`\eta=0`$. Count $`B=\max(s,T)`$ for verifier and simulator worst-case draw caps $`s,T`$. With two isolated classical provers who know their respective laws, the optimal common sample order is $`L+\min\{H,k^{2/3}L^{1/3}\}`$ for general inputs. The flat case, with each law uniform on an unknown support, replaces the last term by $`\sqrt{kL}`$.

The result counts the larger of the verifier and simulator worst-case sample caps. The proof fixes the two distance thresholds and an upper bound below one half on the correctness error. Time and communication can increase.

[Entry](../entries/F07/README.md) · [Technical papers from page 3](../entries/F07/F07.pdf#page=3) · [Review](../entries/F07/REVIEW.md) · [Evidence](../entries/F07/EVIDENCE.md)

## CRY-01-F08 · Fixed verifier budgets and large-budget limits

Fix $`0\le e_1<e_2<1`$ and decision error $`0<\delta<1/2`$. With a fixed honest-verifier sample cap, sufficiently demanding full-view simulation can require an expected $`\Omega(k)`$ simulator samples. For a sufficiently large constant cap, $`O(k)`$ samples suffice for perfect simulation.

The two budgets belong to different parties. Joint growth can be sublinear even when a fixed verifier budget forces a linear simulator. With a forced equal split between sampling ports only the stated exponential comparison persists.

[Entry](../entries/F08/README.md) · [Technical papers from page 3](../entries/F08/F08.pdf#page=3) · [Review](../entries/F08/REVIEW.md) · [Evidence](../entries/F08/EVIDENCE.md)

## CRY-01-F09 · Communication overhead from both complete random tapes

Fix $`0\le a<e<1`$, a constant verifier sample cap and targets $`0<s<c<1`$. Let $`R_n(u,v;\alpha)`$ be the maximum power against $`\mathrm{Bin}(n,v)`$ at size $`\alpha`$ under $`\mathrm{Bin}(n,u)`$. Set $`p=(1+a)/2`$, $`r=(1+e)/2`$, $`J=\min\{n:R_n(p,r;s)\ge c\}`$ and $`\Delta=c-R_{J-1}(p,r;s)`$. A single simulator for the given side must simulate its full prover view on every far pair to total variation error $`\delta+o(1)`$ with at most $`M`$ opposite samples for fixed $`M`$. For a fixed schedule, $`\Phi_M(\delta)<\Delta`$ forces at least $`J\log_2 k-O(1)`$ bits on the opposite link. Variable lengths require a joint condition.

The statement permits separately selected classical strategies. Removing shared tape from the simulated view permits a roughly single-address construction. One link alone does not establish the sum.

[Entry](../entries/F09/README.md) · [Technical papers from page 3](../entries/F09/F09.pdf#page=3) · [Review](../entries/F09/REVIEW.md) · [Evidence](../entries/F09/EVIDENCE.md)

## CRY-01-F10 · Multiple rounds, feedback and prior entanglement

Write $`J`$ for the minimum number of independent Bernoulli trials admitting a test at parameters $`(1+a)/2,(1+e)/2`$ for the required size and power. For $`0\le a<e<1`$, $`0\le s<c\le1`$, finite $`J`$, fixed sample cap $`m\ge J`$ and targets $`c-o(1),s+o(1)`$, the optimal leading total cost is $`2J`$ in units of $`\log_2 k`$ for fixed schedules with separate local honest rules. The number of rounds may grow. This holds for classical rules and for prior entanglement of uniformly bounded Schmidt rank.

The rank bound weakens with growing $`r`$. The general commuting case is left at its own coefficient. The fraction involving $`J-1`$ has no meaning at $`J=1`$.

[Entry](../entries/F10/README.md) · [Technical papers from page 3](../entries/F10/F10.pdf#page=3) · [Review](../entries/F10/REVIEW.md) · [Evidence](../entries/F10/EVIDENCE.md)

## CRY-01-F11 · How many samples can short communication exploit?

For fixed sample cap, an arbitrary-round classical farness transcript needs $`\Omega(k^J)`$ possible records. Here $`J`$ is the least number of Bernoulli trials meeting the acceptance targets at success parameters $`(1+a)/2,(1+e)/2`$.

Records include routing, framing and stopping decisions. A binary tree charging all of these gives a total cost of at least $`J\log_2 k-O(1)`$ bits. With unbounded free framing we assert only a record count. Directional estimates require more structure, such as uniform local honesty across inputs or the stated full-view simulation guarantees. The transcript-count lower bound includes $`e=1`$. The stronger two-link claim requires $`e<1`$.

[Entry](../entries/F11/README.md) · [Technical papers from page 3](../entries/F11/F11.pdf#page=3) · [Review](../entries/F11/REVIEW.md) · [Evidence](../entries/F11/EVIDENCE.md)

## CRY-01-F12 · Constant-round protocols for arbitrary tolerance and error

For general distributions on $`k\ge2`$ letters, $`0\le a<e\le1`$ and correctness error $`0<\delta<1/3`$, the minimax total verifier sample count in this model is $`\Theta((1-a)\log(1/\delta)/(e-a)^2)`$. The upper bound gives perfect simulation of the honest verifier and of each individual honest prover. The latter simulator knows which prover it simulates. The lower bound also applies without privacy.

The dependence on a narrowing threshold gap must be retained. The one-round fixed-error result has different quantifiers. No uniform communication optimum is inferred. Individual simulation is for a specified role. A common simulator is given the role explicitly.

[Entry](../entries/F12/README.md) · [Technical papers from page 2](../entries/F12/F12.pdf#page=2) · [Review](../entries/F12/REVIEW.md) · [Evidence](../entries/F12/EVIDENCE.md)

## CRY-01-F13 · A general transformation for malicious-verifier perfect zero knowledge

The conversion uses effective access to the bounded classical verifier, enough to enumerate its finite decision tree. Each isolated prover can evaluate cumulative masses of its own law and sample exactly. On rational grids finite enumeration supplies the bounded verifier's game value. Reference samples and delayed masking give exact simulation at increased resource cost. The relevant finite game values must be approximable effectively. The simulation guarantee covers the specified bounded classical deviations.

The finite bounds must be effective. Exact simulation means zero statistical distance. The compilation permits increased sample, communication and computational costs. The first opening of each pair has a uniform masked vector. The partner is then fixed by the XOR constraint. Both masks need not remain independent.

[Entry](../entries/F13/README.md) · [Technical papers from page 3](../entries/F13/F13.pdf#page=3) · [Review](../entries/F13/REVIEW.md) · [Evidence](../entries/F13/EVIDENCE.md)

## CRY-01-F14 · Commitments, private comparisons and two-stage quantum soundness

For a two-exchange threshold test with $`n`$ draws per port, $`2n`$ in total, private comparison and compressed commitments give polynomial transmitted length in $`n`$ and $`\log k`$. The set of possible table indices may still have exponential size.

Two exchanges and a longer masked protocol have different timing. A product value for an independent table game is a separate assertion. A bound on a particular opening length is not a protocol-independent optimum. Individual simulation is for a specified role. A common simulator is given the role explicitly.

[Entry](../entries/F14/README.md) · [Technical papers from page 3](../entries/F14/F14.pdf#page=3) · [Review](../entries/F14/REVIEW.md) · [Evidence](../entries/F14/EVIDENCE.md)

## CRY-01-F15 · Cheating beyond entanglement and hidden positions

For each target error choose a finite verifier budget, then hold it fixed over alphabet sizes. Sampling precedes the questions. At each size $`2N`$ one full-view simulator must work on every far input using $`o(\sqrt N)`$ samples. For fixed thresholds $`0\le a<e\le1`$, the one-round region for arbitrarily small constant errors against pooled or nonsignalling answers is $`a<e^2`$. The construction has fixed sample budgets independent of alphabet size. For $`a\ge e^2`$, fixed verifier budget and one simulator using $`o(\sqrt N)`$ samples on alphabets of size $`2N`$, the completeness and nonsignalling soundness probabilities satisfy $`c-s\le5\sqrt{13\eta}+o(1)`$ at uniform full-view error $`\eta`$. A time-ordered nonsignalling response also defeats one specified staged test.

These are distinct adversarial models. The sparse-support bound permits hidden positions and extra draws for a fixed verifier budget. It gives no corresponding impossibility for ordinary classical or entangled cheaters, or for arbitrary growth of the verifier budget with the domain. The exhibited response is specific to its original protocol.

[Entry](../entries/F15/README.md) · [Technical papers from page 3](../entries/F15/F15.pdf#page=3) · [Review](../entries/F15/REVIEW.md) · [Evidence](../entries/F15/EVIDENCE.md)

## CRY-01-F16 · Lower degree of the test does not imply fewer samples

As in Wästlund's coin-flipping example, the degree of a success polynomial can be strictly smaller than its minimum number of Bernoulli trials. In particular $`z^3+(1-z)^3`$ needs three trials although its ordinary degree is two.

This rules out inferring trial count solely from the degree of the averaged transcript. The additional origin-guessing analysis concerns posterior-optimal answers under its own mask.

[Entry](../entries/F16/README.md) · [Technical papers from page 3](../entries/F16/F16.pdf#page=3) · [Review](../entries/F16/REVIEW.md) · [Evidence](../entries/F16/EVIDENCE.md)

## CRY-01-F17 · Single-prover parallel repetition and arbitrary rewards

One classical prover answers independent finite tests in parallel. For any coordinatewise nondecreasing reward the optimum is obtained by independent optimal play. For general rewards the stated inclusions hold for every collection of independent tests with the given acceptance intervals. Both bounds are sharp across such collections.

Independence of verifier experiments and the single-prover model matter. General rewards require the full set comparison. This argument does not solve multiprover parallel repetition.

[Entry](../entries/F17/README.md) · [Technical papers from page 2](../entries/F17/F17.pdf#page=2) · [Review](../entries/F17/REVIEW.md) · [Evidence](../entries/F17/EVIDENCE.md)

## CRY-01-F18 · Exponential advantage of joint answers and the critical window

For a nonmonotone acceptance set in independent classical tests, separate success and coordinated failure can both be exponentially small. With fixed free-coordinate probability $`0<\alpha<1`$ and equiprobable forced signs, the transition for the maximum coordinated success over all acceptance sets of size $`2^{m-r}`$ occurs near $`r=\alpha m`$.

Failure refers to missing a joint acceptance set. It does not mean the union of single-test rejections. Coordinatewise increasing rewards have a different product law. For $`m=6r`$ and $`\alpha=1/3`$, require equality within $`r`$ disjoint pairs. The correct size holds, yet the coordinated value is $`(7/9)^r`$ since a pair fails precisely on opposite forced signs.

[Entry](../entries/F18/README.md) · [Technical papers from page 2](../entries/F18/F18.pdf#page=2) · [Review](../entries/F18/REVIEW.md) · [Evidence](../entries/F18/EVIDENCE.md)

## CRY-01-F19 · Threshold tails for independent finite-field challenges

Allow local classical responses with shared randomness or local quantum measurements on a shared state, without communication. For each independent challenge take uniform $`x`$ in the field of order eight and an independent fair bit $`b`$. One player sees only the field-element string and the other only the bit string. The players separately return $`c,p`$ in the field and win if $`c+p=bx`$. If $`N`$ counts wins in $`n`$ coordinates, $`\small \Pr(N\ge nq)\le\exp[-nD(q\Vert v)]`$ for $`v=(1+7/\sqrt2)/8<q\le1`$. The complete question strings are mutually independent and independent of the shared state.

For arbitrary nonsignalling answers the conclusion fails. Draw the first answer string uniformly and set the second to the coordinatewise target minus the first. Both marginals are uniform for every question pair, yet every coordinate wins.

[Entry](../entries/F19/README.md) · [Technical papers from page 2](../entries/F19/F19.pdf#page=2) · [Review](../entries/F19/REVIEW.md) · [Evidence](../entries/F19/EVIDENCE.md)

## CRY-01-F20 · Optimal risk for a fixed comparison prior

For two explicitly specified coordinate priors, the optimal Bayes error with a hard budget of $`S`$ adaptive queries equals one half of the expected minimum of two likelihoods under the fair reference law. The hypotheses have equal prior, and each hidden sign is drawn once and retained. At $`a=1`$ the two ports have disjoint supports conditional on the signs, yet the hypotheses can have overlapping observation laws. At this endpoint the error is $`\frac12\mathbb E[2^{J-T}]`$, where $`T`$ counts core records and $`J`$ counts occupied boxes.

The proof specifies a fixed equal-prior experiment with retained independent signs. The risk is for this experiment only. The finite calculations test its formulas. No unrestricted minimax or priority claim is made.

[Entry](../entries/F20/README.md) · [Technical papers from page 2](../entries/F20/F20.pdf#page=2) · [Review](../entries/F20/REVIEW.md) · [Evidence](../entries/F20/EVIDENCE.md)

## CRY-01-F21 · Additional communication in one-round farness verification

First choose a nondecreasing binomial test and a draw count $`m`$ with slack for the target errors. For this fixed $`m`$ as $`k`$ grows, the one-round protocol sends two copies of the sample addresses using $`2m\lceil\log_2 k\rceil`$ bits. Its remaining communication is bounded by $`(1+\log\log(4k))^{O(m)}`$.

General distributions and an honest verifier. The overhead excludes the sample names. Its degree depends on $`m`$. The two-stage construction achieves a smaller overhead under a different round constraint. Individual simulation is for a specified role. A common simulator is given the role explicitly.

[Entry](../entries/F21/README.md) · [Technical papers from page 3](../entries/F21/F21.pdf#page=3) · [Review](../entries/F21/REVIEW.md) · [Evidence](../entries/F21/EVIDENCE.md)

## CRY-01-F22 · Additional communication in two-stage farness verification

For fixed distance thresholds and errors a two-stage farness test uses $`O(1+\log\log(4k))`$ additional bits after the two transmissions of the sample names. It allows commuting-operator cheating, perfect privacy for each prover with its role specified and statistical simulation of the honest verifier's full view.

The comparison is accompanied by a table whose length is exponential in the fixed sample count. The argument uses two stages. It does not give the same overhead for a single simultaneous exchange. Individual simulation is for a specified role. A common simulator is given the role explicitly.

[Entry](../entries/F22/README.md) · [Technical papers from page 3](../entries/F22/F22.pdf#page=3) · [Review](../entries/F22/REVIEW.md) · [Evidence](../entries/F22/EVIDENCE.md)

## CRY-01-F23 · Private simultaneous comparison with perfect transcript privacy

Two senders each hold an $`n`$-bit integer. With a shared random tape hidden from the referee, one simultaneous message each gives comparison error below $`1/8`$ and exact transcript simulation from the true comparison bit. Each link and total encoding randomness have order $`n`$.

Perfect transcript privacy coexists with nonzero decoding error. Ball, Podolskii and Prior, arXiv:2612.15483v1, consider a different multiparty one-bit-input setting. No zero-error optimum is asserted.

[Entry](../entries/F23/README.md) · [Technical papers from page 2](../entries/F23/F23.pdf#page=2) · [Review](../entries/F23/REVIEW.md) · [Evidence](../entries/F23/EVIDENCE.md)

## CRY-01-F24 · An affine criterion for preserving table-game values under all priors

In normalized column encodings over a binary extension field the affine-hull criterion preserves table-game values for every prior. For $`1\le L\le N`$ and field size $`q\ge N`$, taking all sets of at most $`L`$ labels among $`N`$, the least column dimension satisfying the common-intersection criterion for every subfamily is $`\min(N,2L)`$ except for $`N=2L`$ with even $`L`$, when it is one less.

The dimension lower bound concerns this column model only. Checking pairwise intersections misses the condition on arbitrary subfamilies. For fixed $`q`$ and $`L=1`$ the exact dimension is $`1+\lceil\log_q N\rceil`$. Over the four-element field five labels therefore need three coordinates. The restriction on coefficients at support size twice the list length assumes the full intersection criterion.

[Entry](../entries/F24/README.md) · [Technical papers from page 2](../entries/F24/F24.pdf#page=2) · [Review](../entries/F24/REVIEW.md) · [Evidence](../entries/F24/EVIDENCE.md)

## CRY-01-F25 · Linear question length for Hamming balls of fixed radius

For all Hamming balls of fixed radius on $`m`$-bit words, normalized column games can preserve the exact value for every prior with question length $`\Theta(m)`$ per party at fixed answer length. At radius one, the minimum column dimension $`d`$ is four for $`m=2,3`$, and $`5\le d\le7`$ for $`m\ge4`$.

The matrix may be chosen separately for each length. This is a nonuniform statement with constants depending on the radius. For $`m\ge4`$ at radius one the exact minimum is left undetermined. The minimum four counts coordinates over the extension field. The question bit length is the dimension times the extension degree.

[Entry](../entries/F25/README.md) · [Technical papers from page 2](../entries/F25/F25.pdf#page=2) · [Review](../entries/F25/REVIEW.md) · [Evidence](../entries/F25/EVIDENCE.md)
