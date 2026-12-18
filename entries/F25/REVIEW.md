# F25 / Mathematical review

Linear question length for Hamming balls of fixed radius

[Statement](F25.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Intersections of binary balls agree with the affine test in the stated construction. For radius one in dimension three the 255 nonempty families give a small exhaustive check. The asymptotic estimate holds at fixed radius.

At radius one the minimum column dimension is four for lengths two and three. Convert to question bits by multiplying by the extension degree. For length at least four the interval is five to seven. The three-bit proof checks every affine intersection over binary extensions by row reduction. A bounded dimension still requires a growing number of bits.

The minimum four counts coordinates over the extension field. The question bit length is the dimension times the extension degree.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [003 · Compressing a hidden subset test without changing its value](papers/affine-games/main.pdf)

[TeX source](papers/affine-games/main.tex)

[Lines 76 to 116](papers/affine-games/main.tex#L76-L116)  
The trace pairing converts the multiplier into a row-span condition. Normalizing by the nonzero answer frequency gives affine membership. A uniform violating subfamily witnesses necessity.

[Lines 118 to 136](papers/affine-games/main.tex#L118-L136)  
A relation below twice the size bound admits a split with nonzero subtotal. At equality every allowed subtotal can vanish only for equal coefficients and even size.

[Lines 138 to 191](papers/affine-games/main.tex#L138-L191)  
Apply the cited Helly result with radius strictly less than word length. Specialization makes the product of selected minors nonzero. Pairwise injectivity suffices to lift a common point. Connectedness of the disjointness graph requires the stated extra two dimensions of the cube.

[Lines 193 to 217](papers/affine-games/main.tex#L193-L217)  
In the quotient the top term cannot identify two representatives on a proper union. For distant centers uniqueness in the direct sum forces equal affine factors.

Further derivation in this text  
[Line 73](papers/affine-games/main.tex#L73) · [Lines 220 to 221](papers/affine-games/main.tex#L220-L221)

## [156 · Two exchanges for private verification of distribution farness](papers/staged-test/main.pdf)

[TeX source](papers/staged-test/main.tex)

[Lines 63 to 101](papers/staged-test/main.tex#L63-L101)  
For every nontrivial character at least one table coordinate has nonzero frequency. Parseval bounds the vector coefficients even with entanglement.

[Lines 103 to 147](papers/staged-test/main.tex#L103-L147)  
The geometric grid and tiny ties each lose at most half the resolution. The unique true prefix tag is randomly shifted and the remaining pads mask all other sums.

[Lines 149 to 177](papers/staged-test/main.tex#L149-L177)  
Revealing both split addresses for soundness leaves the conditional hidden-label law unchanged. The two pad lists have exactly one intersection. This provides a coupling for the full transcript including flags.

[Lines 178 to 195](papers/staged-test/main.tex#L178-L195)  
The second exchange has two questions and two replies of table length, explaining the exponential dependence on sample count.

Further derivation in this text  
[Lines 188 to 193](papers/staged-test/main.tex#L188-L193)

## Boundary of the claim

The matrix may be chosen separately for each length. This is a nonuniform statement with constants depending on the radius. For $`m\ge4`$ at radius one the exact minimum is left undetermined. The minimum four counts coordinates over the extension field. The question bit length is the dimension times the extension degree.

## Model and boundary checks

The short-witness argument includes radius zero and short lengths. For a three-bit ball check all nonempty subfamilies of the eight equations. Binary elimination transports the ranks to characteristic two. At larger lengths the radius-one bounds still leave a gap.

## Additional checks

The four-dimensional construction at length three is verified on all 255 nonempty subfamilies. At greater lengths the construction selects matrices separately for each length.

### [affine-games](papers/affine-games/main.tex)

After normalizing the nonzero character by division, the condition is an affine hull condition. Under the full intersection criterion, a relation supported on twice the set size has equal coefficients by exchange. Extra labels destroy the exception. The radius-one map separately checks injectivity on the relevant pairs.

### [staged-test](papers/staged-test/main.tex)

In the character expansion a nonzero answer frequency requires a nonempty matched support. Parseval is applied to the product of the selected response operators in the commuting model. Independent stages do not justify adding arbitrary side information.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C040 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/staged-test.cjs.txt) |
| C053 | affine | Routine | Pass | [Replay](repro/receipts/affine/verify_affine.py.txt) |
| S037 | [Program](proofs/planes.py) | Supplementary | Pass | [Replay](repro/receipts/S037-recalculation.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
