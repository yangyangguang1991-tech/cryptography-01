# R07 / Mathematical review

Computability of the critical noise for a fixed number of words

[Statement](R07.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The square root variable is nonnegative. The missing-letter deletion argument starts only at $`\sqrt2`$. A separate single-coordinate witness handles lower noise, including support sizes two and three.

The lifted variables representing square roots must be constrained to be nonnegative. Otherwise the polynomial description would admit unintended branches. The finite length reduction precedes elimination for each fixed support cap. A supremum over all caps need not inherit algebraicity or computability.

For a one-coordinate witness the actual letters are zero and two. The surjective four-way partition count is used only on the other side of the split.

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

The finite reduction is needed before elimination. The unrestricted endpoint is $`\sup_m\xi_m`$, since any finite witness uses finitely many words. Computability or algebraicity of the supremum does not follow.

## Model and boundary checks

At support size two and parameter one a light and a heavy letter with the same label give a strict one-coordinate witness, although the partition count is zero. The separate low-noise branch is therefore necessary.

## Additional checks

Below $`\sqrt 2`$ a one-coordinate test already separates the laws. Only at or above this threshold does the deletion argument bound length by $`S(m,4)`$. This distinction matters when $`m=2`$ or $`3`$.

### [positive-rectangles](papers/positive-rectangles/main.tex)

Checked the necessity bound by replacing total mass by matched mass in the negative term. The two opposite matched laws give a symmetric tilted likelihood ratio on their common support. A zero variance causes no extra loss in the concentration step. The strict overlap inequality remains necessary, including when the crossed mass vanishes.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C214 | compress | Routine | Pass | [Replay](repro/receipts/compress/compression-checks.py.txt) |
| C215 | compress | Routine | Pass | [Replay](repro/receipts/compress/complement-checks.py.txt) |
| C216 | affine | Routine | Pass | [Replay](repro/receipts/affine/verify-affine.py.txt) |
| D034 | books | Extended | Pass | [Replay](repro/receipts/books/verify-books.py.txt) |
| D035 | five | Extended | Pass | [Replay](repro/receipts/five/verify-five.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Exact example

Check the two-symbol witness below the critical point even with zero surjective partitions. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.
