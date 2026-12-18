# Q15 / Mathematical review

Signed prediction regions for a single receiver

[Statement](Q15.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

At Schmidt-number budget two a free marginal permits a single qubit. Fixing the marginal can require a flag. The four-generator obstruction does not apply to three Pauli tests. The phase average gives the further necessary bound $`3r/2`$.

For $`K\ge3`$ the squared target coordinates can be increased to a diagonal of total three with entries at most one. Scaling a compressed observable by $`c_i/h_i`$ has norm $`|c_i|/\sqrt{h_i}\le1`$. When $`h_i=0`$ take the zero contraction. Smaller key counts use a smaller Pauli family.

The one-receiver bias ball and the fixed mixed reference constraint are different. The no-signalling construction proves a marginal statement only.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [119 · Two sharp bias regions for anticommuting measurements](papers/prediction-balls/main.pdf)

[TeX source](papers/prediction-balls/main.tex)

[Lines 81 to 113](papers/prediction-balls/main.tex#L81-L113)  
In the realified Hilbert space Bessel costs two except for diagonal matrix elements, where the imaginary part vanishes. Reversing each diagonal merge by a plane rotation is legitimate because the extremal row has no off-diagonal entries. The central triple product removes all generators outside the plane on compression. The transposed observables are contractions, including the separately treated zero case.

[Lines 115 to 132](papers/prediction-balls/main.tex#L115-L132)  
Distinct keys must be assigned to distinct receivers for the ball constraint. Removing the last occurrence of a key sums two signs, whereas removing a duplicate forces a unique answer. Both give the correct marginal, proving the full extension.

## Boundary of the claim

The dimension of the full output and the Schmidt number impose different constraints. To preserve the maximally mixed marginal, mix the orthogonal Pauli planes with their dimension weights and send the plane index. The bias region is marginal and gives no product formula for joint success.

## Scope of the verification

A single plane suffices for a free referee. Mixing a full plane decomposition restores the uniform marginal at fixed Schmidt number. A qubit alone cannot realize the four-generator example with three perfect biases.

## Model and boundary checks

Mixing the two chiral sectors restores the maximally mixed reference marginal. In the four-generator example with three unit biases, eight independent monomials obstruct a single-qubit implementation. Removing the plane label would change the construction.

## Additional checks

For rank two the squared-bias budget is three. A projection diagonal with that sum gives the rotated Pauli plane. The local contraction has norm $`\lvert c_i\rvert/\sqrt{h_i}`$ at positive $`h_i`$ and zero is valid at $`h_i=0`$.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C167 | weighted | Routine | Pass | [Replay](repro/receipts/weighted/verify-local-graph.py.txt) |
| C168 | weighted | Routine | Pass | [Replay](repro/receipts/weighted/verify-weighted-axes.py.txt) |
| C169 | weighted | Routine | Pass | [Replay](repro/receipts/weighted/verify-weighted-graph.py.txt) |
| C176 | graphs | Routine | Pass | [Replay](repro/receipts/graphs/verify-graph.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
