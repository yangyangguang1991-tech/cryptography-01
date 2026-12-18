# Q08 / Mathematical review

Separating formal moments from physical values at 100 keys

[Statement](Q08.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Twelve partition tails in two parities account for the 24 vertex sectors. Replacing slot 11 by slot 10 leaves the ranks and dimension total unchanged but loses the negative sector of shape $`(2,1)`$. The coverage test rejects that copy before the positivity calculation.

In units of $`10^{-11}`$ the difference is $`55414587000-55414177593`$ $`=409407`$. Strictness comes from the physical inequality. Matrix positivity for the distance-eight functional and the upper bound on physical strategies are logically independent checks.

Only the empty tail stores both mixed signs. The extra block is equivalent to its neighbor. A formal positive point need not have a physical realization.

[Botteron](https://arxiv.org/abs/2612.27196v1)'s Theorem 4.1 resolves physical equality through 76 keys. The lower witness in this entry concerns a formal functional at 100 keys. It has no implication of physical attainability.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [041 · A strict separation at one hundred keys](papers/distance-eight/main.pdf)

[TeX source](papers/distance-eight/main.tex)

[Lines 81 to 93](papers/distance-eight/main.tex#L81-L93)  
Reduction signs cancel in deleted pairs. The gap numerator is 55414587000 minus 55414177593.

[Lines 95 to 108](papers/distance-eight/main.tex#L95-L108)  
In the product-tree center argument, the cross pair with larger second-tree sum bounds the first-tree bridge. Helly after half subdivision gives a vertex ball or four corners. A lone midpoint rounds without exceeding the integral radius.

[Lines 110 to 126](papers/distance-eight/main.tex#L110-L126)  
A Young symmetrizer tests one copy of the multiplicity form. Positivity gives independence and the sector dimension totals preclude omitted types. The anticommuting anchors exchange sectors.

[Lines 128 to 136](papers/distance-eight/main.tex#L128-L136)  
Subtracting the remaining order at each integer floor step bounds the operator error. In the physical direction positivity of the displayed squares alone suffices.

[Lines 138 to 147](papers/distance-eight/main.tex#L138-L147)  
The cap u precedes polynomial inversion and the derivative is positive throughout the capped spectrum. The formal moment is never used as a physical state.

## [058 · The first strict gap at level four occurs at seventy-one keys](papers/first-gap/main.pdf)

[TeX source](papers/first-gap/main.tex)

[Lines 64 to 82](papers/first-gap/main.tex#L64-L82)  
The signed reduction is compatible with reversal, exchange and cancellation. The positive numerator must be checked before squaring.

[Lines 84 to 117](papers/first-gap/main.tex#L84-L117)  
Zero-marginal tuple arrays eliminate incomplete matchings. Every reordering of the marks is tested, which is essential for the regular representation argument. The integer lower Schur matrix remains below the exact complement by strict diagonal dominance, including negative entries before flooring.

[Lines 119 to 129](papers/first-gap/main.tex#L119-L129)  
The second test uses different coordinates. The separate point at 72 does not require monotonicity of a strict gap.

## [087 · The exact threshold at level four for the signed moment relaxation of the anticommuting game](papers/level-four/main.pdf)

[TeX source](papers/level-four/main.tex)

[Lines 64 to 103](papers/level-four/main.tex#L64-L103)  
The seventeen inputs separate the strict finite comparisons from the two interval constructions.

[Lines 105 to 139](papers/level-four/main.tex#L105-L139)  
Alternating all mark orders is sufficient by the tuple decomposition. The independent representation check needs the full multiplicity count. Flooring before subtracting the diagonal safety term preserves a lower Schur bound.

[Lines 141 to 192](papers/level-four/main.tex#L141-L192)  
The auxiliary generators preserve the signed relations, and the entrywise Gram product proves positivity under extension. Positive signs before both squarings are needed. The last interval overlaps the elementary construction.

[Lines 194 to 214](papers/level-four/main.tex#L194-L214)  
Search interpolation is separate from acceptance.

## Boundary of the claim

This separates a formal feasible point from the physical supremum at the same key count. No physical strategy is obtained from that point. The independent fourth-level examples in the tail suite serve a different comparison. Only the empty tail stores both mixed signs. The extra block is equivalent to its neighbor. A formal positive point need not have a physical realization.

## Scope of the verification

The finite moment and physical estimates are one-sided. The strict numerical gap follows after subtraction on a common integer scale.

## Model and boundary checks

The archive contains 53 blocks for 52 inequivalent tests, including an extra block of order 29. The separation needs the spectral point at score 0.55414587. The tail point at 0.55414 cannot be substituted into that comparison.

## Additional checks

At scale $`10^{11}`$ the formal value is 55414587000 and the physical cap is 55414177593. Strictness of the latter gives a separation greater than 409407 units. The positive congruences pertain to the formal point only.

The archive with 53 polynomial blocks is used for the physical bound and a direct congruence check of the formal point. The separate sector reconstruction of that point uses 52 inequivalent tests.

The two rounded Schur tests in the attached proofs place the floor at different points. In sectors.py a pivot step on the remaining m rows floors the Schur entries and subtracts m on the diagonal. The exact matrix exceeds the computed one by m times the identity plus a symmetric remainder with entries of magnitude below one. In the marked calculation the product is floored before subtraction, so the remainder has the other sign. In each case the absolute row sum of the remainder is below m (or below the larger diagonal subtraction). Each step therefore gives a valid lower bound in quadratic-form order. The pivot argument proves positivity backwards. It still requires the separate representation and dimension count to cover the full space. The rank lists locate the one extra archived block. At the equal-anchor empty tail there are four rank-29 blocks in the archive and three in the inequivalent list. All other equal-anchor tails have three blocks each. Together with 24 vertex blocks and seven distinct-anchor blocks this gives 53 and 52. For the physical upper bound, the derivative of the quadratic on the certified interval is at least 0.867264. Direct rational substitution gives a negative difference between f(h - 0.000000000001) and the stated upper fraction, and a positive difference at h. The resulting strict comparison holds at the spectral supremum by continuity.

### [level-four](papers/level-four/main.tex)

Only the strict lower direction uses the finite feasible inputs beyond 70. Reconstruction must test the full rounded blocks. Search interpolation at five consecutive sizes concerns a polynomial of degree at most four after clearing the row factor.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C138 | four-gap | Routine | Pass | [Replay](repro/receipts/four-gap/check.py.txt) |
| C139 | four-gap | Routine | Pass | [Replay](repro/receipts/four-gap/young.py.txt) |
| C152 | tail | Routine | Pass | [Replay](repro/receipts/tail/tail.py.txt) |
| C159 | spectral | Routine | Pass | [Replay](repro/receipts/spectral/dec01b-strong-gram.py.txt) |
| C160 | spectral | Routine | Pass | [Replay](repro/receipts/spectral/dec01b-cut-audit.py.txt) |
| D005 | tail | Extended | Pass | [Replay](repro/receipts/tail/marked.txt) |
| D006 | tail | Extended | Pass | [Replay](repro/receipts/tail/young-71.txt) |
| D007 | tail | Extended | Pass | [Replay](repro/receipts/tail/young-72.txt) |
| D008 | tail | Extended | Pass | [Replay](repro/receipts/tail/young-73.txt) |
| D009 | tail | Extended | Pass | [Replay](repro/receipts/tail/young-74.txt) |
| D010 | tail | Extended | Pass | [Replay](repro/receipts/tail/young-75.txt) |
| D011 | tail | Extended | Pass | [Replay](repro/receipts/tail/young-76.txt) |
| D012 | tail | Extended | Pass | [Replay](repro/receipts/tail/young-77.txt) |
| D013 | tail | Extended | Pass | [Replay](repro/receipts/tail/young-78.txt) |
| D014 | tail | Extended | Pass | [Replay](repro/receipts/tail/young-79.txt) |
| D015 | tail | Extended | Pass | [Replay](repro/receipts/tail/young-80.txt) |
| D016 | tail | Extended | Pass | [Replay](repro/receipts/tail/young-81.txt) |
| D017 | tail | Extended | Pass | [Replay](repro/receipts/tail/young-82.txt) |
| D018 | tail | Extended | Pass | [Replay](repro/receipts/tail/young-83.txt) |
| D019 | tail | Extended | Pass | [Replay](repro/receipts/tail/young-84.txt) |
| D020 | tail | Extended | Pass | [Replay](repro/receipts/tail/young-85.txt) |
| D021 | tail | Extended | Pass | [Replay](repro/receipts/tail/young-100.txt) |
| D022 | tail | Extended | Pass | [Replay](repro/receipts/tail/young-177.txt) |
| D023 | extra-gap | Extended | Pass | [Replay](repro/receipts/extra-gap/extend.py.txt) |
| D029 | spectral | Extended | Pass | [Replay](repro/receipts/spectral/dec01b-rebuild-word-tables.py.txt) |
| D030 | spectral | Extended | Pass | [Replay](repro/receipts/spectral/sectors.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Exact example

Match both 100-key witnesses by word and recompute their scores. This checks the identities of the inputs. The block tests certify positivity separately. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.
