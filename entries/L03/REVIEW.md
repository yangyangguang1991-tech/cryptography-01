# L03 / Mathematical review

Simultaneous parity guessing for arbitrary player and copy counts

[Statement](L03.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The even-parity action has two local orbits. After reduction, constant outputs and shifted parity outputs require separate checks. The conclusion uses the specified noise symmetry and independence assumptions.

A simultaneous even translation leaves the target parity and the noise law unchanged. Any constant local rule gives a success ceiling of one half. Average over simultaneous even translations and couple the local marginals with a common threshold. Fixing the threshold leaves deterministic functions of local parity. If all these reduced functions are nonconstant then winning selects one joint parity-noise atom even for correlated noises.

A single noise atom describes success only after the parity reduction, the common threshold and the nonconstant-rule check at each party.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [107 · Simultaneous parity guesses with classical and quantum signals](papers/parity-cutoffs/main.pdf)

[TeX source](papers/parity-cutoffs/main.tex)

[Lines 81 to 91](papers/parity-cutoffs/main.tex#L81-L91)  
A common threshold simultaneously saturates the two unanimity constraints for a binary target. Translation removes all dependence beyond parity. The Fourier decay uses the translated support span, avoiding a periodic coset.

[Lines 93 to 110](papers/parity-cutoffs/main.tex#L93-L110)  
Centered tensor blocks retain the one-copy gap by domination on one factor. Cauchy-Schwarz gives variance at most (1-gamma) times one minus squared mean. Each disagreement costs at least 2/m, yielding the stated cutoff.

[Lines 112 to 124](papers/parity-cutoffs/main.tex#L112-L124)  
The numerator has positive lower bound. In its marginal the opposite coefficient is $`ab(a-b)-ab(a^2-b^2)=0`$. The intended coefficient is $`(a-b)(a^2+b^2)`$. The two selected halves of different pre-shared states are independent, as required for the cross term. Direct comparison at copies three and four confirms sharpness of the example.

## Boundary of the claim

For two players with independent flips of probability $`1/10`$, use $`\max(1/2,(1+(4/5)^n)^2/4)`$. The first exact half is at four copies. Guessing every individual bit is a different payoff.

## Scope of the verification

The parity formula permits correlated noise. The finite cutoff derived from the support dimension uses independent identically distributed columns.

## Model and boundary checks

Even translations reduce each response to the local parity. Correlated noise is allowed in the finite formula. The support-dimension cutoff concerns independent, identically distributed columns.

## Additional checks

The kernel of parity acts transitively on each local parity class even for correlated flips. A constant output caps success at one half. After the common threshold is fixed, winning selects one joint noise atom if every reduced local parity rule is nonconstant. At crossover 0.1 the third and fourth values straddle the cutoff.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C117 | orbit | Routine | Pass | [Replay](repro/receipts/orbit/verify-orbits.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Finite scope check

Run `python -I -B proofs/scope.py` in this entry folder. The [calculation](proofs/scope.py) uses only the Python standard library. Compare its output with the [reference values](proofs/scope.json). This check illustrates a condition in the argument. The claim and proof are in the local papers.
