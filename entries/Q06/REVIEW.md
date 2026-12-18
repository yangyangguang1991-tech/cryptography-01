# Q06 / Mathematical review

Infinite-key limits of the second and third relaxations

[Statement](Q06.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The displayed outward enclosures have widths $`5.85\cdot10^{-10}`$ and $`3.29\cdot10^{-13}`$. These bound limiting relaxations at two fixed levels. Interchanging level and key limits would require a separate uniform argument.

Integer subtraction gives widths $`585\cdot10^{-12}`$ and $`329\cdot10^{-15}`$. A limit point of finite feasible matrices gives only one direction. An extension to admissible finite moment matrices is also required. Both intervals concern relaxations, with no inference of a physical realization.

The level stays fixed in the limit. Subsequence compactness handles one direction only. Inclusion and exclusion on shared labels are needed in the reverse direction.

The upper bound $`0.5437938734`$ in [Botteron](https://arxiv.org/abs/2612.27196v1)'s Theorem 5.2 concerns the physical limit. The two enclosures here take the number of keys to infinity at a fixed relaxation level.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [089 · The exact level-two threshold for anticommuting encodings](papers/level-two/main.pdf)

[TeX source](papers/level-two/main.tex)

[Lines 63 to 106](papers/level-two/main.tex#L63-L106)  
The first-level scalar calculation distinguishes the endpoint test from the strict gain after seven. The physical reduction includes both normalized ciphertexts and unrestricted states.

[Lines 107 to 136](papers/level-two/main.tex#L107-L136)  
Full matchings survive the zero-sum contraction. At order two both mark permutations are available, so positivity on the seed block suffices. Inclusion-exclusion reconstructs each finite matrix from the limiting tests.

[Lines 138 to 188](papers/level-two/main.tex#L138-L188)  
Congruences suffice for the dual. The primal intervals instead require full positivity and restriction from the upper anchor.

[Lines 190 to 232](papers/level-two/main.tex#L190-L232)  
Stabilizer averaging preserves a specified nonzero eigenvector coordinate.

Further derivation in this text  
[Lines 92 to 104](papers/level-two/main.tex#L92-L104)

## [088 · Integer certificates for a strict level-three gap in anticommuting encodings from 41 labels onward](papers/level-three-gap/main.pdf)

[TeX source](papers/level-three-gap/main.tex)

[Lines 65 to 140](papers/level-three-gap/main.tex#L65-L140)  
Private names must range over the full complement to make the tests sufficient. Reserved pairs alone do not give that conclusion.

[Lines 142 to 153](papers/level-three-gap/main.tex#L142-L153)  
Restriction preserves the symmetric objective. At infinity inclusion-exclusion reconstructs the entire finite matrix from the limiting blocks.

[Lines 155 to 187](papers/level-three-gap/main.tex#L155-L187)  
The intervals use the largest feasible anchor and compare to the benchmark at the smallest key count.

[Lines 190 to 219](papers/level-three-gap/main.tex#L190-L219)  
The dual uses positive congruences only, with the remaining coefficients charged at absolute value using the finite restrictions.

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

## [149 · Exact Certificates Through Sixteen Observables and a Strict Level-Two NPA Gap at Seventeen](papers/sixteen-observables/main.pdf)

[TeX source](papers/sixteen-observables/main.tex)

[Lines 76 to 141](papers/sixteen-observables/main.tex#L76-L141)  
The nineteen-coordinate model here is for the indicated larger key counts. Symmetrization is performed on the universal word algebra.

[Lines 143 to 205](papers/sixteen-observables/main.tex#L143-L205)  
Congruence positivity and all affine trace coefficients give the dual bound. Independent field sign tests avoid comparisons between rounded roots.

[Lines 207 to 298](papers/sixteen-observables/main.tex#L207-L298)  
Reconstruction of the identity as well as the moment matrix excludes a residual nullspace. Testing a sum of squares against this feasible functional rules out degree-two factors at 17.

## Boundary of the claim

The enclosures concern the two relaxations. They are neither closed forms nor confidence intervals for a limiting physical score.

## Scope of the verification

Check both directions of the limiting comparison. Taking a feasible subsequential limit is insufficient for the reverse implication.

## Model and boundary checks

First hold the level fixed. A subsequence gives limiting blocks, while inclusion and exclusion by shared labels recover finite Gram matrices in the other direction. Outward rounding is needed at both ends of each interval. The physical limit remains a separate question.

## Additional checks

Subtracting the endpoints as integers gives widths 585 units at scale $`10^{12}`$ and 329 units at scale $`10^{15}`$. The infinite-key cone needs both a subsequential necessity argument and an extension of a limiting assignment to finite matrices.

### [level-two](papers/level-two/main.tex)

The two family signs and the constant/centered label spaces give three Schur constraints. At t=1 the derivative is $`1-(K-2)/(2\sqrt K)`$. The one-key case is handled separately, and the channel reduction needs uniform conditional plaintext probabilities.

### [level-four](papers/level-four/main.tex)

Only the strict lower direction uses the finite feasible inputs beyond 70. Reconstruction must test the full rounded blocks. Search interpolation at five consecutive sizes concerns a polynomial of degree at most four after clearing the row factor.

### [sixteen-observables](papers/sixteen-observables/main.tex)

There are nineteen moment coordinates only once four distinct labels fit. For 17 the signed witness excludes a degree-two upper identity, and attaining degree three requires the separate upper certificate. Coincidence to four decimals cannot establish equality.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C142 | level-two | Routine | Pass | [Replay](repro/receipts/level-two/check.py.txt) |
| C143 | level-two | Routine | Pass | [Replay](repro/receipts/level-two/fixed.py.txt) |
| C146 | levels-audit | Routine | Pass | [Replay](repro/receipts/levels-audit/npa17_author_model_audit.py.txt) |
| C147 | levels-audit | Routine | Pass | [Replay](repro/receipts/levels-audit/npa17_full_reynolds.py.txt) |
| C148 | levels-audit | Routine | Pass | [Replay](repro/receipts/levels-audit/verify-moe8-16-duals-independent.py.txt) |
| C150 | three-gap | Routine | Pass | [Replay](repro/receipts/three-gap/check.py.txt) |
| C151 | three-gap | Routine | Pass | [Replay](repro/receipts/three-gap/upper.py.txt) |
| C152 | tail | Routine | Pass | [Replay](repro/receipts/tail/tail.py.txt) |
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

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Exact example

Match both 100-key witnesses by word and recompute their scores. This checks the identities of the inputs. The block tests certify positivity separately. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.

The [spectral comparison table](proofs/spectral100.json) is a local copy of the [CRY-01-Q08 input](https://github.com/yangyangguang1991-tech/cryptography-01/blob/main/entries/Q08/repro/spectral/dec01b-strong-point.json). The extension uses the [tail table](repro/tail/raw100.json).
