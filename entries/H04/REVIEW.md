# H04 / Mathematical review

Adaptive lists for one hidden anomaly position

[Statement](H04.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The list objective uses a known prior and one exceptional location. Extending first-message equality to full simulation requires the correct-branch submeasure to be dominated by the target law.

At zero queries the binomial tail retains exactly the largest $`d`$ masses. At $`d=m`$ it retains every mass for every budget. A failure removes the queried weight, whereas a success multiplies it by $`1/q`$ before renormalization. Ties in sorted weights leave the value unchanged.

Equality of total variations after projection requires domination of the correct submeasure. Conditional distributions may differ.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [126 · Adaptive lists for a single forced port](papers/ranked-lists/main.pdf)

[TeX source](papers/ranked-lists/main.tex)

[Lines 82 to 93](papers/ranked-lists/main.tex#L82-L93)  
The change of measure is valid only for 0<q<1. On failure the mass is removed, and on success only the intervening ranks shift.

[Lines 94 to 98](papers/ranked-lists/main.tex#L94-L98)  
Replacing the subtracted weights by the queried weight gives $`(1-q)w_k(a_l-1)`$. Rank one attains zero. The finite maximum over deterministic policies handles both endpoints.

[Lines 100 to 105](papers/ranked-lists/main.tex#L100-L105)  
Uniform relabeling gives the minimax hit rate. Total variation for the designated first message equals the miss probability. This gives a lower bound on total variation for any larger view. The model has exactly one exceptional port.

## Boundary of the claim

For a message reporting the sole exceptional index, the optimal simulation distance is one minus the value at $`d=1`$. This equality concerns that first message. Additional messages can carry further distinguishing information.

## Scope of the verification

The rank update telescopes under the maximizing query rule. The distance identity concerns the prescribed first message.

## Model and boundary checks

The dynamic program uses unnormalized surviving masses. It remains valid at zero priors and ties. For each true index the first-message distance equals the full distance exactly when the simulated subprobability measure on the correct first-message event is dominated by the target law there. Matching conditional laws when defined is sufficient but is not necessary.

## Additional checks

The rank update deletes weight on a failure and multiplies by the reciprocal background probability on success. The maximal query remains maximal on success. The stated total variation identity uses the reported anomalous index alone.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C063 | lists | Routine | Pass | [Replay](repro/receipts/lists/verify-lists.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Finite scope check

Run `python -I -B proofs/scope.py` in this entry folder. The [calculation](proofs/scope.py) uses only the Python standard library. Compare its output with the [reference values](proofs/scope.json). This check illustrates a condition in the argument. The claim and proof are in the local papers.
