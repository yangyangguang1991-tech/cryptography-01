# CRY-01-Q10 · Evidence and page map

The [reading copy](Q10.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](Q10.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–9](Q10.pdf#page=2) | [161 · Clifford sums controlled by the trace of their coefficient squares](papers/trace-control/main.pdf) | [TeX](papers/trace-control/main.tex) |
| [10–14](Q10.pdf#page=10) | [037 · A gap-free estimate for anticommuting monogamy with one finite-dimensional receiver](papers/dimension-bound/main.pdf) | [TeX](papers/dimension-bound/main.tex) |
| [15–19](Q10.pdf#page=15) | [044 · Entropy along a random unitary semigroup and a cubic logarithmic dimension bound for monogamy](papers/entropy-bound/main.pdf) | [TeX](papers/entropy-bound/main.tex) |
| [20–22](Q10.pdf#page=20) | [138 · Sequential measurements and sharp leading bounds for the Clifford monogamy game](papers/sequential-entropy/main.pdf) | [TeX](papers/sequential-entropy/main.tex) |

## Asymptotically optimal bounds with a dimension constraint on one side

[Statement and model](Q10.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

The exact example verifies the trace bound for 125 noncommuting matrix tuples by rational Schur complements. For the dimension asymptotics use the entropy and semigroup proofs.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Clifford sums controlled by the trace of their coefficient squares](papers/trace-control/main.pdf) · [Source](papers/trace-control/main.tex)

   [1 Statement](Q10.pdf#page=2) · [2 A CAR matrix estimate](Q10.pdf#page=2) · [3 An estimate for two copies](Q10.pdf#page=3) · [4 Compression and a bound with state weights](Q10.pdf#page=4) · [5 Proof of Theorem 1](Q10.pdf#page=5) · [6 A stronger exponent by compression with random phases](Q10.pdf#page=6) · [7 An application to the anticommuting monogamy game](Q10.pdf#page=8)

2. [A gap-free estimate for anticommuting monogamy with one finite-dimensional receiver](papers/dimension-bound/main.pdf) · [Source](papers/dimension-bound/main.tex)

   [1 Game and quantitative statements](Q10.pdf#page=10) · [2 A trial using a conjugation semigroup](Q10.pdf#page=11) · [3 Controlling different averaging times](Q10.pdf#page=11) · [4 The two bounds](Q10.pdf#page=12) · [5 Extension to diffuse priors](Q10.pdf#page=13) · [6 A faster rate by retaining the contraction defect](Q10.pdf#page=13)

3. [Entropy along a random unitary semigroup and a cubic logarithmic dimension bound for monogamy](papers/entropy-bound/main.pdf) · [Source](papers/entropy-bound/main.tex)

   [1 A discrete operator square function](Q10.pdf#page=15) · [2 The application](Q10.pdf#page=16) · [3 A fourth moment bound removes two logarithmic losses](Q10.pdf#page=17) · [4 Sixth moments and the improved compression estimate](Q10.pdf#page=19)

4. [Sequential measurements and sharp leading bounds for the Clifford monogamy game](papers/sequential-entropy/main.pdf) · [Source](papers/sequential-entropy/main.tex)

   [1 An operator bound with arbitrary coefficients](Q10.pdf#page=20) · [2 A compatible approximation from sequential observations](Q10.pdf#page=21) · [3 Dimension-dependent estimates](Q10.pdf#page=22) · [4 A bound in terms of the physical state](Q10.pdf#page=22)

## Verification

[S026](proofs/example.py) · With a fair bit and no stored information, enumerate the four deterministic decoders for two keys. A common constant answer attains one half. The analytic proof treats every key count. This finite example tests the stated boundary and has no force beyond it.

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`example`](repro/example/) · [Saved output](repro/receipts/example/)

## Scope

The upper bound also holds with a free referee state. In that model a top eigenstate and constant answers attain the benchmark even at dimension one. In encryption, any input-dependent classical flag contributes to the dimension. Dimension counts every readable flag. In the scalar fair-input case optimal bias vanishes even though deliberately opposite answers have negative bias.
