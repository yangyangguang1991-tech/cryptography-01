# Q28 / Mathematical review

Optimality of 17/32 for a fixed pair of complementary sources

[Statement](Q28.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Polar decomposition places the two absolute values on opposite corners. The products within each algebra retain their order. The rigidity conclusion keeps the source fixed and excludes additional shared assistance.

The additional state may be entangled but is independent of the input labels. The same state must appear in the off-diagonal coherence terms. Replacing those terms by separate optimized states would change the feasible set. The value concerns the fixed pair of helper sources.

The fixed-source upper bound permits input-independent shared entanglement and controls both product orders. The real-measurement gap has a narrower scope.

The $`17/32`$ achievement also appears in [Botteron](https://arxiv.org/abs/2612.27196v1)'s Theorem 3.1. See the comparison of the local tables with his Appendix A. The upper bound here fixes both helper sources and allows additional input-independent entanglement.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [026 · Two complementary sources give a joint guessing probability of 17/32 for Clifford encryption](papers/complementary-labels/main.pdf)

[TeX source](papers/complementary-labels/main.tex)

[Lines 78 to 133](papers/complementary-labels/main.tex#L78-L133)  
Check the orthogonal three by three blocks and the two imaginary signs. The joint matrix has entry sum three for each fixed bit pair.

[Lines 135 to 185](papers/complementary-labels/main.tex#L135-L185)  
Different peripheral factors can be contracted separately despite the shared center. Orthogonality of the one-leaf perturbations kills all off-diagonal terms. Dropping the remaining positive projection gives the claimed gain.

[Lines 186 to 232](papers/complementary-labels/main.tex#L186-L232)  
The string reflections implement right multiplication. Complex conjugation on the entangled input and separate summands realize the identical-tuple convention.

## [045 · Exact optimality for complementary helper states with arbitrary shared entanglement](papers/exact-optimum/main.pdf)

[TeX source](papers/exact-optimum/main.tex)

[Lines 84 to 125](papers/exact-optimum/main.tex#L84-L125)  
Two different orderings of Cauchy--Schwarz control nontracial auxiliary expectations. The polar factor pairs the first diagonal with the modulus of y and the second with the modulus of its adjoint.

[Lines 128 to 200](papers/exact-optimum/main.tex#L128-L200)  
Taking the adjoint reverses sector order for the second Charlie entry. The multiplicity table leaves two middle pairs for the coupled estimate and charges at most seven otherwise including their quadratic budgets.

[Lines 203 to 226](papers/exact-optimum/main.tex#L203-L226)  
The unitary blocks give the required nine scaled moment units. The swap example rules out a shortcut through trace positivity.

## [133 · Equality conditions, real measurements and biased branches for complementary helper states](papers/rigidity/main.pdf)

[TeX source](papers/rigidity/main.tex)

[Lines 65 to 101](papers/rigidity/main.tex#L65-L101)  
Strictly positive prices force unitary contractions. Singular-value clipping fixes the two middle blocks. The rank-one defect spaces exclude residual couplings to the last sector.

[Lines 103 to 118](papers/rigidity/main.tex#L103-L118)  
Removing the real scalar zero-sector contribution gives the strict gap, while a shared pair restores the imaginary cross term.

[Lines 120 to 172](papers/rigidity/main.tex#L120-L172)  
Scaling the two prices separately is valid with auxiliaries. Combining them for opposite biases uses scalar entries and the contraction of the threshold map.

## Boundary of the claim

The helper sources are fixed. Modifying their state or allowing a different cross-register construction changes the feasible set. This value is not an unrestricted upper bound on the original encryption game.

## Scope of the verification

Shared auxiliary entanglement must be independent of the encoded labels and must enter the off-diagonal terms consistently.

## Model and boundary checks

An ancillary state need not define a trace. Only operators from commuting algebras may be reordered. The two cross terms exchange their row and column weights on taking adjoints. The rigidity statement uses the unassisted model.

## Additional checks

The upper argument keeps the auxiliary state fixed across all coherent label pairs. Dropping the off-diagonal terms would change the optimization. The attaining readouts are for the prescribed pair of sources.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C123 | basis | Routine | Pass | [Replay](repro/receipts/basis/verify.py.txt) |
| C205 | optimality | Routine | Pass | [Replay](repro/receipts/optimality/verify_optimality.py.txt) |
| C206 | optimality | Routine | Pass | [Replay](repro/receipts/optimality/verify_rigidity.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
