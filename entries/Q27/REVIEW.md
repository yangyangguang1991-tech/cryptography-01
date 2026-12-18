# Q27 / Mathematical review

Design measurements and balanced bits

[Statement](Q27.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The sign is fair at every supported key. Only the classical measurement result is retained for the later guesses. Equality of the moment bound restricts positive-prior keys and positive-weight outcomes.

For $`D^2=I`$ and $`\operatorname{Tr}D=0`$, the second-design moment is $`\tfrac{\operatorname{Tr}D^2+(\operatorname{Tr}D)^2}{d(d+1)}=\tfrac1{d+1}`$. Equality in Cauchy–Schwarz requires constant absolute expectation on the positive weights. The construction targets a single balanced bit.

Equality in the quadratic estimate must hold on the positive support for each positive-weight key. A design need not attain every absolute moment simultaneously.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [054 · A finite projective design attaining the balanced-bit bound](papers/finite-design/main.pdf)

[TeX source](papers/finite-design/main.tex)

[Lines 82 to 87](papers/finite-design/main.tex#L82-L87)  
Contraction of the swap term yields trace of the square, while the identity term vanishes by balance. Equality in the absolute-moment bound must hold separately at every supported key.

[Lines 89 to 95](papers/finite-design/main.tex#L89-L95)  
The phase multiplicity difference never exceeds two, so fourth roots suffice. Equal-index fourth moments receive an additional basis contribution. The two t moments match the intended two pairings, also in a one-dimensional eigenspace.

## Boundary of the claim

This is a finite weighted construction for a single prescribed bit. It does not establish existence of symmetric informationally complete measurements in general dimensions.

## Scope of the verification

A traceless involution has second design moment $`1/(d+1)`$ on pure states. A higher moment needs an additional hypothesis.

## Model and boundary checks

Equality in the second-moment argument requires constant absolute expectation on the positive-weight support for each supported key. A design attaining one designated bit need not attain all the requested coordinates at once.

## Additional checks

The two mixture weights have second moment (1+1/(d+1))/4. Relative fourth-root phases kill the unbalanced terms and each internal ensemble has the correct fourth moments. The absolute expectation saturates Cauchy for the chosen bit.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C204 | example | Routine | Pass | [Replay](repro/receipts/example/q27.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
