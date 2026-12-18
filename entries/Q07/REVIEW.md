# Q07 / Mathematical review

Exclusion and modification of a fixed resource at 179 keys

[Statement](Q07.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The 40,000 comparisons concern the excluded state. The other integer score belongs to a different construction and supplies an attainable lower bound. The two checks have separate inputs.

For a rational endpoint $`a/b>1/2`$, compare $`179(2a-b)^2`$ with $`b^2`$. The two endpoints give opposite signs. The exclusion covers $`40^2\times25=40000`$ coefficients for one state on a prescribed box. The physical lower witness changes both the state and the readout.

The original box is excluded by 40000 coefficient comparisons. The replacement strategy uses a different resource and requires its own score check.

[Botteron](https://arxiv.org/abs/2612.27196v1) establishes violations from 205 keys in Theorem 4.2. Our fixed-resource comparison at 179 keys and the exclusion for the original box have separate hypotheses.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [065 · Two-sided bounds for collective measurements and a test at 179 anticommuting keys](papers/fixed-resource/main.pdf)

[TeX source](papers/fixed-resource/main.tex)

[Lines 64 to 128](papers/fixed-resource/main.tex#L64-L128)  
The joint spectral estimate retains the cubic terms and loses at most 13 times the fourth moment on the scale of 32 times success. Weighted Hermitian pairings give both Rayleigh bounds.

[Lines 130 to 158](papers/fixed-resource/main.tex#L130-L158)  
There are at most seven falling-factorial degrees and four action degrees. The domain keeps both common modes positive.

[Lines 160 to 204](papers/fixed-resource/main.tex#L160-L204)  
Conditional sampling of endpoints gives the Bernstein coefficients on each subcell. Their maximum bounds a continuum, not just the grid. The result fixes both resources and the square of scales.

Further derivation in this text  
[Line 65](papers/fixed-resource/main.tex#L65) · [Line 161](papers/fixed-resource/main.tex#L161)

## [033 · A cubic measurement and a physical violation at 179 anticommuting keys](papers/cubic-measurement/main.pdf)

[TeX source](papers/cubic-measurement/main.tex)

[Lines 73 to 148](papers/cubic-measurement/main.tex#L73-L148)  
Squaring cancels the first two orders in the squared correction. The two-party remainder uses a nuclear-norm bound on a two by two matrix and the scalar estimate is valid also on zero eigenspaces.

[Lines 150 to 195](papers/cubic-measurement/main.tex#L150-L195)  
The two anticommutations cancel between parties and right multiplication fixes the controlled-word signs.

[Lines 197 to 233](papers/cubic-measurement/main.tex#L197-L233)  
Distinguish the mixed quartic pairing from the absolute fourth-moment loss. The local matrix appendix derives the occupation signs, repeated-mark cancellations, multiplicities and integer pairings used for every key.

Further derivation in this text  
[Line 71](papers/cubic-measurement/main.tex#L71) · [Lines 235 to 308](papers/cubic-measurement/main.tex#L235-L308)

## Boundary of the claim

The exclusion concerns the fixed resource, family and box. The new witness changes the state and measurement. Both computations were run from their own inputs. The floating-point cross-check is diagnostic.

## Scope of the verification

The old-state exclusion uses the independent coefficient grid with 40,000 comparisons. The new-state score uses a different input and a separate integer comparison with the benchmark.

## Model and boundary checks

The 40,000 integer comparisons cover the old resource on the indicated box. The extremal Bernstein index is $`(4,4,2,3)`$. For the replacement resource the sign of the mixed term determines the direction of rounding. Its moment calculation needs its own certificate.

## Additional checks

The old-state bound covers 1600 cells with 25 Bernstein coefficients per cell. The new state uses a different polynomial and operator readout. The two score comparisons must be made separately with the positive branch of the square root.

In the denominator of 10 to the power 15, the rounded old-state upper value is 537312762906904 and the new-state lower value is 537376682259633. They straddle the benchmark for 179 keys. The two calculations use different input states.

For an independent calculation, the [nodal verifier](proofs/grid.py) evaluates the exact polynomial on 25,921 shared grid nodes. On each cell let V be the Bernstein basis evaluation matrix at 0, 1/4, 1/2, 3/4 and 1. It is nonsingular since a polynomial of degree at most four that vanishes there is zero. For the nodal matrix E, the tensor coefficients are V inverse times E times the transpose of V inverse. This recovers all 40,000 coefficients without using the blossom routine. The maximum occurs at (4, 4, 2, 3).

### [fixed-resource](papers/fixed-resource/main.tex)

The total loss coefficient after multiplying by eight is 9+4=13. Moving the operators onto one side leaves at most four steps of degree one and the row weight has degree at most seven. The interpolation requires fixed data and at most five exceptions.

### [cubic-measurement](papers/cubic-measurement/main.tex)

Verified the active-index phases and the right-action order. Projection precedes appending the generator on the right. Duplicate marked target symbols cancel under exchange of positions. The target multiplicity counts preimages per ordered string. The Frobenius error coefficient is below 1/25 before taking the square root.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C120 | cubic | Routine | Pass | [Replay](repro/receipts/cubic/algebra.py.txt) |
| C158 | spectator | Routine | Pass | [Replay](repro/receipts/spectator/domain.py.txt) |
| D001 | cubic | Extended | Pass | [Replay](repro/receipts/D001-recalculation.txt) · [Reference](repro/cubic/integer.txt) |
| D002 | floating | Extended | Pass | [Replay](repro/receipts/floating/numeric.py.txt) |
| D028 | spectator | Extended | Pass | [Replay](repro/receipts/D028-recalculation.txt) · [Reference](repro/spectator/box.log) |
| S015 | [Program](repro/spectator/orthobox.py) | Supplementary | Pass | [Replay](repro/receipts/S015-recalculation.txt) · [Reference](repro/spectator/orthobox.log) |
| S016 | [Program](proofs/grid.py) | Supplementary | Pass | [Replay](repro/receipts/grid.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
