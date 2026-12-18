# Q13 / Mathematical review

Local bipartite graphs, grouping and tree constructions

[Statement](Q13.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Bipartiteness is required separately on each open neighborhood. A two-coloring of the entire graph is a stronger assumption. The finite graph examples illustrate the neighborhood argument.

In a proper three-coloring, an open neighborhood uses at most the other two colors. In a triangle-free graph it has no edges. These are two sufficient examples of the local hypothesis. Optimizing over the menu class leaves open the value of a prescribed menu.

Isolated vertices inside a neighborhood contribute their squared weights. Sharpness over a class need not imply sharpness for every fixed graph.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [091 · A locally bipartite anticommutation graph](papers/local-neighborhoods/main.pdf)

[TeX source](papers/local-neighborhoods/main.tex)

[Lines 82 to 104](papers/local-neighborhoods/main.tex#L82-L104)  
The auxiliary pair preserves scores and interchanges edges and nonedges in the commutation test. The simultaneous update maps the box to itself because $`L^2-Q\ge\lambda(\lambda+2S)`$. Conjugation inverts the positive rational operator on the correct range.

[Lines 106 to 117](papers/local-neighborhoods/main.tex#L106-L117)  
The upper secant bound for the reciprocal gives the ordered edge sum. Doubling the unordered edges is exactly the cross term of W squared.

[Lines 118 to 129](papers/local-neighborhoods/main.tex#L118-L129)  
Substitution gives Q(lambda+1+u) <= (1+u)S(lambda+S). At a nonisolated neighbor the two lower weights add to one since lambda squared equals 4K. Isolates add only their squared weights. The two endpoints of the concave quadratic are positive. The broadcasting strategy has commuting readouts.

## Boundary of the claim

The hypothesis concerns the open neighborhoods of the anticommutation graph of one menu. A fixed menu can have a smaller value than the optimum over the entire class.

## Scope of the verification

A color class consists of commuting receiver reflections. After tensoring with the corresponding referee generators the terms anticommute. The empty graph suffices for attainment over the class.

## Model and boundary checks

The receiver reflections commute inside a color class. Only after multiplying by the referee generators do the summands anticommute. Isolated vertices require their own squared weights. The empty graph witnesses attainment over the graph class.

## Additional checks

The relevant subgraph is the open neighborhood of the measured vertex. It has no internal edges for a triangle-free graph and uses at most two colors in a three-coloring. The lower example optimizes over a menu class.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C172 | networks | Routine | Pass | [Replay](repro/receipts/networks/verify-local-rows.py.txt) |
| C173 | networks | Routine | Pass | [Replay](repro/receipts/networks/verify-moments.py.txt) |
| C174 | networks | Routine | Pass | [Replay](repro/receipts/networks/verify-tree-parity.py.txt) |
| C175 | networks | Routine | Pass | [Replay](repro/receipts/networks/verify-parity-coupling.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
