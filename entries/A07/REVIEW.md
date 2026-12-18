# A07 / Mathematical review

Critical perturbations of Gaussian stability for majority

[Statement](A07.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The odd-level spectral formula and the fixed-correlation asymptotics have different quantifiers. The floating-correlation estimate uses the natural logarithm. Endpoints must be handled before taking a ratio.

Holding the correlation fixed before sending the odd dimension to infinity gives a different normalization from minimizing first. The monotone fixed-correlation constant tends to $`1/8`$ at zero, whereas the unrestricted constant tends to zero. A uniform small-correlation argument is essential for the logarithmic factor.

The erasure consequence needs independent reveals and a positive margin in the limiting radius.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [094 · Sharp distances from majority for noise stability](papers/majority-radii/main.pdf)

[TeX source](papers/majority-radii/main.tex)

[Lines 96 to 111](papers/majority-radii/main.tex#L96-L111)  
The tie-layer derivative gives the stated spectrum. In the ratio test the sign is that of h(1-4/pi)+1-3/pi. The fixed-degree limit is j+1/2. Keeping finitely many positive terms before sending J to infinity handles the intermediate approach to correlation one.

[Lines 113 to 138](papers/majority-radii/main.tex#L113-L138)  
The cross term uses the antipodal middle layers as the starting point. The squared edit contribution is negligible for fixed interior correlation. In the variable regime the two-sided normal tail constant is $`\exp(-\gamma/2)/\sqrt{\pi}`$, and the derivative cost is $`8c/\sqrt{\pi}`$.

[Lines 140 to 151](papers/majority-radii/main.tex#L140-L151)  
Coordinate sorting preserves balance and improves the exposed-face objective. The even-level residual needs mean zero, supplied by balance. The small-p split and the influence bound close the two boundary regimes separately.

[Lines 153 to 159](papers/majority-radii/main.tex#L153-L159)  
The prefix construction has two forced sets, each contributing half its mass to edits. The first-level and bivariate limits give precisely the two monotone constants.

## Boundary of the claim

The limiting statements are research claims. The local calculations test the spectrum, margins and constructions at finite dimensions. They cannot establish uniformity in a moving correlation or sharpness of the separate erasure radius.

## Scope of the verification

The moving-correlation estimates involve a different limit from the fixed-correlation calculation. The erasure result provides a guaranteed radius.

## Model and boundary checks

For majority of three, revealing exactly one uniformly chosen coordinate gives bias one half. The marginal retention probability is one third, yet the independent-erasure estimate cannot be applied to this mask law. The fixed and varying correlation limits are separate.

## Additional checks

For fixed positive correlation the editable and monotone limits differ by the factor pi over twice the arcsine. Taking correlation towards zero before the dimension limit changes the unrestricted scale. The monotone construction, small-correlation bound and separate balanced erasure radius must be read with their own quantifiers.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C013 | radii | Routine | Pass | [Replay](repro/receipts/radii/verify-radii.py.txt) |
| C014 | radii | Routine | Pass | [Replay](repro/receipts/radii/verify-margins.py.txt) |
| C015 | radii | Routine | Pass | [Replay](repro/receipts/radii/verify-examples.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Exact example

Compare independent and fixed-size revealing masks for three-bit majority. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.
