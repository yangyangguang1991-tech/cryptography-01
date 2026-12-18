# K09 / Mathematical review

Vanishing intrinsic information when one side is binary

[Statement](K09.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The moment representation uses a finite support reduction before the Hankel constraints. A floating-point approximation alone cannot decide whether an exact boundary determinant vanishes.

At a fixed posterior value any feasible direction is a nonnegative combination of extreme rays of the nonnegative kernel cone. Each extreme ray uses at most $`m+1`$ active columns. A cofactor then has degree at most $`m`$. Splitting the even and odd moment orders gives maximal block size $`\lfloor m/2\rfloor+1`$, which is two at the binary endpoint.

The support bound is for extreme rays. An arbitrary feasible direction can have larger support.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [008 · An exact conic test for vanishing intrinsic information with a binary terminal](papers/binary-cones/main.pdf)

[TeX source](papers/binary-cones/main.tex)

[Lines 65 to 121](papers/binary-cones/main.tex#L65-L121)  
The normalized kernel cross sections are compact, including the empty possibility. An extreme ray has nullity one on its support. Enumerating smaller supports catches rank drops, and interval endpoints are retained in both sign orientations.

[Lines 123 to 161](papers/binary-cones/main.tex#L123-L161)  
The even-polynomial substitution gives the stated two parity-dependent moment blocks. The two by two PSD constraint and endpoint bound recover the exact mean and variance, even at zero mass.

[Lines 162 to 223](papers/binary-cones/main.tex#L162-L223)  
Equality in the second-moment argument fixes all posterior weights. The two-label example requires irrational transitions. The separator checks all extrema of the retained degree-two pieces, rather than a sampling grid.

## Boundary of the claim

The test decides vanishing. It does not evaluate an arbitrary positive infimum. A rational input may require irrational transition probabilities.

## Scope of the verification

Support reduction and the interval moment cone require separate treatment at rank drops. Algebraic posterior values need not be rational.

## Model and boundary checks

Kernel extreme rays use at most one more label than the number of constraints. Include rank drops, isolated roots and interval endpoints. Rational inputs can force irrational posteriors, making a numerical tolerance insufficient for exact decisions.

## Additional checks

For a fixed posterior target an extreme nonnegative kernel ray needs at most m+1 columns. Polynomial cofactors of degree at most m give a univariate moment block of order at most floor(m/2)+1. Vanishing is the decision predicate here.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C080 | cones | Routine | Pass | [Replay](repro/receipts/cones/verify.cjs.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Finite scope check

Run `python -I -B proofs/scope.py` in this entry folder. The [calculation](proofs/scope.py) uses only the Python standard library. Compare its output with the [reference values](proofs/scope.json). This check illustrates a condition in the argument. The claim and proof are in the local papers.
