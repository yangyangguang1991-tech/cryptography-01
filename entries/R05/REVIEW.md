# R05 / Mathematical review

Minimum size of a positive-rate witness at high noise

[Statement](R05.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The coordinate deletion step and the orbit count have different roles. The column inequalities still have to hold on every representative. The restriction to deterministic processing on the specified side is essential.

Selecting the two lists in order gives $`\binom{64}{2}\binom{62}{3}=76245120`$. The three category counts sum to exactly this integer. Assignment to the first applicable case matters when more than one test could apply. The bounded-list argument retains the deterministic-list condition.

The initial list on one side must be deterministic and disjoint. Merging weights after deleting coordinates does not allow arbitrary initial weights.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [178 · Word supports, exact column bounds and finite reductions](papers/word-filters/main.pdf)

[TeX source](papers/word-filters/main.tex)

[Lines 82 to 99](papers/word-filters/main.tex#L82-L99)  
Checked the factorization used to delete a coordinate, including missing light, missing heavy and repeated four-part partitions. A private component determines the row class in the repeated-partition argument.

[Lines 101 to 105](papers/word-filters/main.tex#L101-L105)  
The support count survives projections of the word lists. The elimination variables for square roots must be nonnegative.

[Lines 107 to 116](papers/word-filters/main.tex#L107-L116)  
The singleton proof uses a complete grid of compatible crossed cells at a fixed column.

[Lines 118 to 135](papers/word-filters/main.tex#L118-L135)  
A common column multiplier proves the bound for all opposite weights. Coverage of the five-word case requires integer mass after deletions, so it cannot be promoted to arbitrary weights on both sides. Distinguished the one-copy deterministic-list statement from a claim about all local filters.

## [118 · From positive rate to finite rectangles](papers/positive-rectangles/main.pdf)

[TeX source](papers/positive-rectangles/main.tex)

[Lines 84 to 105](papers/positive-rectangles/main.tex#L84-L105)  
Gohari, Gunlu and Kramer, Theorem 4(ii), uses disjoint sets and the strict Renyi comparison. Randomized weights are implemented locally with an explicit rejection symbol. Taylor expansion cancels the two first-order terms and leaves half the displayed gap.

[Lines 107 to 116](papers/positive-rectangles/main.tex#L107-L116)  
Pairing orders makes the tilted log ratio centered. Chebyshev gives the needed subexponential loss, also at variance zero.

[Lines 118 to 125](papers/positive-rectangles/main.tex#L118-L125)  
Public replacement at a higher cross weight has no added conditional information because its ordered mixed cell is already identified by Eve. Both filters at the critical point preserve positivity, not the numerical rate. Specified the correct heavy label for a Latin square with arbitrary indexing.

Further derivation in this text  
[Line 125](papers/positive-rectangles/main.tex#L125)

## Boundary of the claim

Both deterministic sides of a prospective witness must use at least six words and at least three copies under these exclusions. Neither a three-copy witness nor the same five-word exclusion for every weighted presentation follows. The case enumeration is included with its orbit data and verification code.

## Scope of the verification

Disjoint deterministic lists are required on the designated side. The one- and two-copy exclusions and the arbitrary-length five-word exclusion apply to the uniform fourteen-cell presentation.

## Model and boundary checks

Coordinate deletion may merge two different words. In the remaining four-word case the integer mass bound forces unit active entries if the tables overlap. The orbit count does not cover arbitrary long tables with real weights.

## Additional checks

The three disjoint counts sum to 76245120. The deletion argument tracks integer mass, which controls the overlapping four-row case. The argument for five surviving rows requires the original deterministic lists.

### [positive-rectangles](papers/positive-rectangles/main.tex)

Checked the necessity bound by replacing total mass by matched mass in the negative term. The two opposite matched laws give a symmetric tilted likelihood ratio on their common support. A zero variance causes no extra loss in the concentration step. The strict overlap inequality remains necessary, including when the crossed mass vanishes.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C213 | two-copy | Routine | Pass | [Replay](repro/receipts/two-copy/verify-symmetric-two.py.txt) |
| C214 | compress | Routine | Pass | [Replay](repro/receipts/compress/compression-checks.py.txt) |
| C215 | compress | Routine | Pass | [Replay](repro/receipts/compress/complement-checks.py.txt) |
| C216 | affine | Routine | Pass | [Replay](repro/receipts/affine/verify-affine.py.txt) |
| D034 | books | Extended | Pass | [Replay](repro/receipts/books/verify-books.py.txt) |
| D035 | five | Extended | Pass | [Replay](repro/receipts/five/verify-five.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
