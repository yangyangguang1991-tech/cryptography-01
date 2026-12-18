# L04 / Mathematical review

Finite cutoffs under general classical noise

[Statement](L04.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Independent and identically distributed copies yield a binomial number of nondeterministic components. The mixture can give positive weight to lengths below the eventual cutoff. Conditioning on locations preserves this residual term.

Tag every observation by player before computing the connected components. Both signs must be possible at every visible vertex in the components to which the strict contraction applies.

Vertices carry party identifiers. Eventual stabilization is for a fixed source and need not be uniform over all laws of a fixed alphabet size.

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

Under the stated support assumptions the eventual success equals one half exactly when $`\mathbb E[S\mid C]=0`$ almost surely. Indeed $`\mathbb E|\mathbb E[S\mid C]|`$ vanishes exactly then. If both players observe the same fair bit independent of the fair target, there are two components and the success is one half for every length. Deterministic components can instead be handled by conditioning on their locations.

## Model and boundary checks

If the players see complementary fair bits, player labels give two components. A target agreeing with the first bit with probability three quarters gives six-copy success $`65/128`$. Merging identically named vertices would erase this advantage.

## Additional checks

Under the stated local support assumptions, eventual success is one half exactly when the target has zero conditional mean given the common component. A disconnected observation graph can satisfy this condition.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C118 | signals | Routine | Pass | [Replay](repro/receipts/signals/verify-cutoff.py.txt) |
| C119 | signals | Routine | Pass | [Replay](repro/receipts/signals/verify-joint.py.txt) |
| S032 | [Program](proofs/example.py) | Supplementary | Pass | [Replay](repro/receipts/S032-recalculation.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Exact example

Compare player-labelled components with the erroneous unlabelled merge. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.
