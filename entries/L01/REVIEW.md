# L01 / Mathematical review

Binary local simultaneous state discrimination for any number of players

[Statement](L01.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

A common threshold simultaneously attains the two feasible unanimous masses. Averaging and then fixing the threshold uses one common binary target with resources independent of the input.

If the local probabilities of one are $`p_j`$, the two joint probabilities are bounded by $`\min_j p_j`$ and $`1-\max_j p_j`$. Thresholding a single uniform random variable attains both bounds in the same strategy. This uses a binary target and requires the local marginal to depend only on its own question.

The quantum product-state extension requires common finite-dimensional supports. The classical finite-question theorem does not invoke an infinite-dimensional likelihood bound.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [009 · Binary local simultaneous state discrimination for any number of players](papers/binary-guesses/main.pdf)

[TeX source](papers/binary-guesses/main.tex)

[Lines 63 to 104](papers/binary-guesses/main.tex#L63-L104)  
One common threshold realizes both unanimous extremal probabilities for a binary target. Fixing a threshold depends on the source. An endpoint cut costs at most one, so no capacity-two arc is cut. Flow splitting across several shared questions still charges each atom only once.

[Lines 105 to 176](papers/binary-guesses/main.tex#L105-L176)  
A single balanced conflict hides the parity from one identified player. The relaxation retains unit cost on identical tuples. The orbit argument still works with dependent noise because the translation fixes the secret parity.

[Lines 178 to 231](papers/binary-guesses/main.tex#L178-L231)  
Centered tensor sectors retain the gap. Deterministic components can be removed by conditioning and simulating their observations independently. Arbitrary partially revealing components are outside that extension.

[Lines 233 to 263](papers/binary-guesses/main.tex#L233-L263)  
The independent preparation seeds have the prescribed marginals. The inverse coefficients give a positive lower bound lambda/2. In the entangled example the antisymmetric partial-transpose eigenvalue is 0.086472 minus 0.1148.

Further derivation in this text  
[Line 201](papers/binary-guesses/main.tex#L201)

## Boundary of the claim

Candidate answer to the arbitrary-player question in Section 1.2 of the cited work. For each fixed answer the players' threshold intervals are nested. The two unanimous outcomes are disjoint. The argument requires one common binary target and classical questions.

## Scope of the verification

A common uniform threshold attains both binary marginal extrema. Fixing it uses the specified prior. There is no general quantum-input conclusion.

## Model and boundary checks

A shared random threshold simultaneously reaches the two all-agree inequalities pointwise. Fixing the threshold preserves the prior-weighted guarantee. The reduction assumes a common binary target and the stated independence of resources.

## Additional checks

Couple the one-player success events by one uniform threshold. The same coupling makes both unanimous tails attain their marginal upper bounds, including ties and missing atoms.

### [binary-guesses](papers/binary-guesses/main.tex)

The deterministic components can be discarded only after conditioning on their positions. The remaining joint law is a product of the noisy conditional source. Binomial weighting includes the empty string with bias one. Short strings require the exact cut value, even at large total length.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C114 | cuts | Routine | Pass | [Replay](repro/receipts/cuts/verify-binary.py.txt) |
| C115 | cuts | Routine | Pass | [Replay](repro/receipts/cuts/verify-full-ns.py.txt) |
| C116 | cuts | Routine | Pass | [Replay](repro/receipts/cuts/verify-robust.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
