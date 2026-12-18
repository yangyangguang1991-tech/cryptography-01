# L02 / Mathematical review

Optimal certificates and robustness for binary simultaneous guessing

[Statement](L02.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The invariant perturbation problem allows averaging joint linear-program variables. Simultaneous input symmetry need not allow either party to discard its own local letter. This distinction leaves the exact nonsignalling orbit argument intact.

Cutting all source arcs costs at most one. Thus a capacity-two conflict arc cannot cross a minimum cut. Flow decomposition charges each endpoint up to its mass. Zero-probability questions may be completed arbitrarily and cannot change the certificate.

Multiple endpoint arcs may be cut. Capacity-two conflict arcs cannot occur in a minimum cut. Averaging must respect both the prior and all constraints.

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

The local marginal perturbation problem uses its own linear constraints, with averaging over orbits of joint linear-program variables when the constraints and prior are invariant. General multi-label conflict graphs need not be bipartite.

## Scope of the verification

Only a minimum cut is guaranteed to avoid an internal arc of capacity two. Cutting the source arcs costs at most one. The perturbation estimate controls individual marginals.

## Model and boundary checks

Cutting source arcs costs at most one, while an internal arc costs two. Arbitrary finite cuts can include an internal arc. The capacity comparison is valid for minimum cuts. Symmetry reductions act on joint variables.

## Additional checks

Every minimum cut avoids internal arcs. Cutting all source arcs costs at most one, whereas any internal arc costs two. Decompose any maximum flow on the observation vertices and sum the opposing-event inequalities with the residual vertex masses.

### [binary-guesses](papers/binary-guesses/main.tex)

The deterministic components can be discarded only after conditioning on their positions. The remaining joint law is a product of the noisy conditional source. Binomial weighting includes the empty string with bias one. Short strings require the exact cut value, even at large total length.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C114 | cuts | Routine | Pass | [Replay](repro/receipts/cuts/verify-binary.py.txt) |
| C115 | cuts | Routine | Pass | [Replay](repro/receipts/cuts/verify-full-ns.py.txt) |
| C116 | cuts | Routine | Pass | [Replay](repro/receipts/cuts/verify-robust.py.txt) |
| S031 | [Program](proofs/example.py) | Supplementary | Pass | [Replay](repro/receipts/S031-recalculation.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Exact example

Enumerate all cuts of the single-tuple conflict path. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.
