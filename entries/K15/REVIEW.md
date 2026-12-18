# K15 / Mathematical review

Parity posteriors under conditional independence of all classes

[Statement](K15.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The two-point record satisfies the stated first two moments by direct substitution. The endpoint comparison concerns the specified strategies and leaves open optimization over a wider sequential class.

At $`k=1`$ the two expressions coincide. For $`k\ge2`$ and $`0<\lambda<1`$, the strict inequality $`\lambda^k<\lambda`$ makes the joint denominator smaller. The admissibility condition involves the complete class words. Independence of the output signs alone gives a different optimization.

The sequential bound assumes conditional independence for the complete class word and no revisiting. The final site fixes the orientation.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [007 · All attainable parity posteriors and sharp confidence bounds under conditional class independence](papers/attainable-posteriors/main.pdf)

[TeX source](papers/attainable-posteriors/main.tex)

[Lines 65 to 128](papers/attainable-posteriors/main.tex#L65-L128)  
The flipped convention for Bob gives positive correlation lambda. Conditional independence fixes all separate degrees at most two.

[Lines 130 to 212](papers/attainable-posteriors/main.tex#L130-L212)  
Continuing the thinning after stopping gives the exact product moments. The case z=0 allows repeated retention probabilities. Mean-preserving two-point mixtures and a conditional sign draw implement every admissible scalar law.

[Lines 214 to 266](papers/attainable-posteriors/main.tex#L214-L266)  
The middle quadratic is tight at both endpoints and y. Products of the majorants are valid only for disjoint sets. The last sequential site must certify the specified residual sign. Strict advantage requires x>1 and at least two selected sites.

## [040 · Sharp disclosure bounds under conditional independence of the two class words](papers/disclosure/main.pdf)

[TeX source](papers/disclosure/main.tex)

[Lines 64 to 105](papers/disclosure/main.tex#L64-L105)  
Separate swap invariance plus independence of the two words forces each conditional coordinate to be independent of its complement. Sampling the proposed parameters given the coarse orientation record uses only information available to Eve.

[Lines 107 to 141](papers/disclosure/main.tex#L107-L141)  
The Schur bound applies to all certified subsets but the attaining flag construction is for faces.

[Lines 143 to 183](papers/disclosure/main.tex#L143-L183)  
The Hermite polynomial dominates even for nonintegral powers, by continuity at zero. Dummy signs preserve class posteriors while making the orientation-magnitude estimate tight.

## Boundary of the claim

Independence of complete class words implies independence of any specified pair of local functions of those classes. This implication does not extend to functions that use further letter information. The envelope here cannot upper bound general pair-dependent processing without that restriction.

## Scope of the verification

Posterior independence is imposed on the two complete class words. The strict comparison requires $`x>1`$ and at least two selected coordinates.

## Model and boundary checks

Posterior independence of the words must be combined with coordinatewise swap symmetry before factoring across positions. The sequential argument uses a single visit per coordinate and no later access to its original hidden label.

## Additional checks

Compare the two denominators at k=1 and k at least two. For 0<lambda<1 the joint success strictly exceeds the sequential value at k at least two. This comparison requires independence of the full class words.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C090 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/attainable-posteriors.cjs.txt) |
| C091 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/disclosure.cjs.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
