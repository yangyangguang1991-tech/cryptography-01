# A03 / Mathematical review

Four-party thresholds under weak privacy and binary classification

[Statement](A03.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Conditioning on the common view precedes the reduction to four participants. The ordered-support search and the clause-tree certificate use different normalizations. The anonymous-model attribution is retained.

Fixing a positive-probability view of $`t-3`$ players leaves privacy for a further pair and reconstruction for a further triple. In the residual supports, test each occurring pair in both directions. Requiring all conceivable pair values would strengthen the hypothesis. Deletion alone cannot transfer the six-player exclusion to four.

The clause tree excludes the ordinary ternary model with four participants. The older construction and the anonymous lower bound concern distinct claims.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [158 · An exhaustive support obstruction for threshold sharing](papers/ternary-obstruction/main.pdf)

[TeX source](papers/ternary-obstruction/main.tex)

[Lines 86 to 97](papers/ternary-obstruction/main.tex#L86-L97)  
Matching a pair forces both other symbols to differ. Thus each privacy clause has exactly four alternatives, and the two normalized words can be fixed simultaneously. There are 729 conflicts and 972 privacy clauses before the units. The leaf rule and both child extensions give an induction on the certificate.

[Lines 99 to 103](papers/ternary-obstruction/main.tex#L99-L103)  
Two distinct field elements give an invertible evaluation matrix for the random coefficients. Conditioning on t-3 fixed shares uses only common support. Two binary flips compose to a third, contradicting unique determination.

## Boundary of the claim

Bogdanov and Chen, Theorem 1, give the four-symbol upper bound. Here the exclusion uses ordered supports without anonymity. Equal supports do not require equal probabilities. We claim no priority.

## Scope of the verification

The four-symbol upper bound is prior work. For the lower bound use ordered supports, two branches at each split and all projection clauses. The malformed-data controls test rejection as well as acceptance.

## Model and boundary checks

The lower bound needs the full ternary impossibility tree and the upper bound needs the four-symbol interpolation. Fixing the first shares leaves the four surviving players with the required lower threshold. The anonymous lower bound of Bogdanov and Chen has a separate domain.

## Additional checks

For any fixed pair of coordinates the other two digits must both change in an opposite witness. The four possibilities give the implication in each direction. With three fixed symbols there is no opposite witness. In the general restriction use t minus three common conditioned shares and four remaining parties.

An independent count of the constraints gives 81 choices of an initial word and nine opposite words at distance zero or one. For each of two secrets, six choices of a retained pair and 81 words, one implication lists four distance-two witnesses. Adding two symmetry clauses yields 729 + 972 + 2 = 1,703. The normalized second support word has ternary position 1 + 3 = 4, so its one-based variable is 81 + 4 + 1 = 86. The two symmetry clauses have compatible normalizations. The verified 164 splits have 165 leaves, as required for a full binary proof tree.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C003 | sharing | Routine | Pass | [Replay](repro/receipts/sharing/verify-wp-ternary.py.txt) |
| S018 | [Program](repro/sharing/support_search.py) | Supplementary | Pass | [Replay](repro/receipts/sharing/support_search.py.txt) |

The supplementary run also checks five damaged copies of the proof data and requires the expected rejection of each. Only temporary copies are changed.

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Comparison with the full preprint

The [source comparison](COMPARISON.md) identifies the applicable theorems and the direction of the restriction argument. The [independent ordered search](repro/sharing/support_search.py) and [its output](repro/receipts/sharing/support_search.py.txt) supplement the proof-tree verification. Both computations are explained in the [technical manuscript](papers/ternary-obstruction/main.pdf#page=2).
