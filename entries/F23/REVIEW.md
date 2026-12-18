# F23 / Mathematical review

Private simultaneous comparison with perfect transcript privacy

[Statement](F23.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The first unequal bit supplies a pivot. The equality case is separate. Conditioning on the height data leaves the required masking bits independent under the shared secret tape convention.

The directional matching expression simplifies to $`1/D-1/(2D^2)`$, which is below $`1/8`$ for $`D\ge8`$. Randomization across levels has to remain independent along the true path. The entropy lower bound conditions on a prefix, which is why the reduction uses augmented indexing.

At a given height, marginal collision probabilities can coincide and events can be dependent. The true path visits only one node per height.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [024 · Linear private simultaneous comparison with perfect transcript privacy](papers/comparison/main.pdf)

[TeX source](papers/comparison/main.tex)

[Lines 72 to 108](papers/comparison/main.tex#L72-L108)  
The appended unequal bits handle a tie. Each unequal half hashes to equality with probability reciprocal to D. Substitution gives the same flip probability in both directions. Condition on height data and invert the four fresh masks at each gate, parent first. Only one true-path node per height is needed.

[Lines 110 to 135](papers/comparison/main.tex#L110-L135)  
Prior to the first mismatch use the local gamma bit. After it use the new lag coefficient. Independent pads hide one side. A wrong leaf contributes half an error. The height costs form a summable series after normalization.

[Lines 137 to 148](papers/comparison/main.tex#L137-L148)  
The two suffix choices recover one input bit in either direction. Privacy at the all-ones second input also forces the tape entropy bound.

## Boundary of the claim

Perfect transcript privacy coexists with nonzero decoding error. Ball, Podolskii and Prior, arXiv:2612.15483v1, consider a different multiparty one-bit-input setting. No zero-error optimum is asserted.

## Scope of the verification

Exact privacy and decoding reliability are distinct requirements. The random masks are exposed only through the prescribed triangular transformation.

## Model and boundary checks

Padding gives a first differing position even on equal words. Independence is required across depths. The triangular pivot after divergence is fresh on each relevant path, so independence between all nodes at one depth is unnecessary.

## Additional checks

At a given height any fixed pair of unequal left halves collides with probability 1/D. Same-height collisions may be perfectly correlated. The two exact directions have equal flip probabilities. Gate masks and the triangular leaf transformation establish transcript privacy.

For branching parameter D, multiplying the equation for the two conditional error probabilities by twice D cubed gives 2 D squared plus D minus one on the right after collecting the unknown terms. This factors as (2 D minus one) times (D plus one), which yields the prescribed error (2 D minus one)/(2 D squared). The argument requires independent randomness between levels.

### [comparison](papers/comparison/main.tex)

For branching parameter D, the collision equation is (1-delta)/D + (1-1/D)/(2D squared) = delta. Fresh pivots give the triangular conditional distribution. Prefix conditioning is needed in the entropy lower bound.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C051 | comparison | Routine | Pass | [Replay](repro/receipts/comparison/compare.py.txt) |
| C052 | comparison | Routine | Pass | [Replay](repro/receipts/comparison/verify_comparison.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Finite scope check

Run `python -I -B proofs/scope.py` in this entry folder. The [calculation](proofs/scope.py) uses only the Python standard library. Compare its output with the [reference values](proofs/scope.json). This check illustrates a condition in the argument. The claim and proof are in the local papers.
