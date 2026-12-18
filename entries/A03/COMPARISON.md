# CRY-01-A03 · What follows from Bogdanov and Chen

**Yang-Guang Yang** · [Article](article.pdf) · [Proof](papers/ternary-obstruction/main.pdf) · [Reproduction](REPRODUCE.md)

## Source and version

Andrej Bogdanov and Yanbo Chen, *New Imperfect High Threshold and Slice Secret Sharing Schemes*, [IACR ePrint 2026/2008](https://eprint.iacr.org/2026/2008), [full text](https://opencryptology.org/2026/2008.pdf). The [TCC chapter](https://doi.org/10.1007/978-3-032-43588-0_2) has a separate bibliographic record. All page, theorem and conjecture numbers here refer to the 16-page preprint. The comparison covers the full preprint. The proceedings text has not been assumed identical. The source PDF is linked separately and is outside the project licences.

The preprint has 452,883 bytes and SHA-256 `1c59a88635d97a16765637c3cfedb119cc8942947aa71924600591bfc8bb48a7`.

## The model

The target is the minimum largest alphabet size for a bit with zero reconstruction error, threshold three on four labelled parties and identical supports for every unauthorized view. [Beimel and Franklin, Definition 3](https://www.cs.bgu.ac.il/~beimel/Papers/BFTCC.pdf#page=6) give the weak privacy condition. [Beimel, Ishai, Kushilevitz and Li](https://opencryptology.org/2025/1978.pdf#page=7) discuss high thresholds. For a view with conditional probabilities $`p_0,p_1`$ and $`p_0+p_1>0`$, the absolute likelihood imbalance $`|p_0-p_1|/(p_0+p_1)`$ is below one exactly when both probabilities are positive. There are finitely many views. Taking the maximum therefore relates equality of supports to the existence of a bound strictly below one in [equation (1)](https://opencryptology.org/2026/2008.pdf#page=1). There is no prescribed stronger bound in the exclusion. Uniform laws on the two nonempty supports suffice to realize a candidate.

| Location in the preprint | Earlier result or method | Consequence for A03 |
| --- | --- | --- |
| [Theorem 1](https://opencryptology.org/2026/2008.pdf#page=2), [proof](https://opencryptology.org/2026/2008.pdf#page=4) | A four-symbol construction for threshold $`n-1`$. Its proof gives differential parameter $`4/5`$. | Setting $`n=4`$ supplies the upper bound directly. We credit this construction. |
| [Corollary 6 and Proposition 7](https://opencryptology.org/2026/2008.pdf#page=3) | Five symbols suffice under anonymity and are necessary there for $`n\ge5`$. | Permutation invariance and the range of party counts both matter. A03 imposes neither restriction. |
| [Concrete lower bounds](https://opencryptology.org/2026/2008.pdf#page=4) and [the public program](https://github.com/yanbo-chen/search-for-weak-threshold-secret-sharing/blob/299538d188e24478663106adfec58b2b32b23bb8/awptss.py) | The authors describe a finite constraint formulation. The anonymous search uses multisets. | The finite modelling idea has a precedent. The two local checks retain ordered words. |
| [Proof of Proposition 7 and Section 6](https://opencryptology.org/2026/2008.pdf#page=12) | Fixing a share reduces both parameters. The reported ordinary searches give optimum four for three of six and lower bound four for four of six. | Neither six-party lower bound implies a lower bound for three of four by restriction. |

If a scheme exists, deleting players at fixed threshold (while enough remain) produces a scheme on fewer players. The contrapositive propagates nonexistence **from fewer to more**. Fixing a common value of one share reduces both the threshold and the number of players by one. These implications justify applying the ordered four-party exclusion to all $`3\le t<n`$ by fixing $`t-3`$ values and retaining four of the remaining players. The fixed view has the same support for both secrets. For each remaining pair, adjoining the fixed coordinates still leaves at most $`t-1`$ coordinates. This supplies equality of the conditional supports.

## Two lower-bound checks

1. Run `python -I -B repro/sharing/verify-wp-ternary.py` as specified by the [entry guide](REPRODUCE.md) or use `python -B verify.py --replay`. The [verifier](repro/sharing/verify-wp-ternary.py) reconstructs 729 incompatibilities, 972 projection clauses and two normalization units. The [tree](repro/sharing/wp-ternary-certificate.json) has 164 splits and 165 leaves closed by propagation. A separate negative control rejected an empty proof.
2. Run `python -I -B repro/sharing/support_search.py`. The [support search](repro/sharing/support_search.py) reads no clauses, tree or prior output. Only the zero word is fixed on one side. A demanded pair missing on the other side must be supplied by one of the compatible words sharing that view. Branching on all such words preserves every possible completion. A step strictly increases the number of selected words. All branches terminate with unsatisfied demands. The [output](repro/receipts/sharing/support_search.py.txt) records 6,455 calls, 680 closed branches and a maximum of 23 selected words.

## Two constructions on four symbols

The same independent program checks equality of the six pair supports and disjointness of the four triple supports. The specialization of Theorem 1 has support sizes 36 and 28. The polynomial example, using [Shamir interpolation](https://doi.org/10.1145/359168.359176) with the bit in the leading coefficient, has sizes 16 and 16 and equal pair probabilities. We make no priority claim for the optimum, the binary classification, the transfer or the methods. These checks establish the precise finite claim and identify which parts the cited comparison supplies.
