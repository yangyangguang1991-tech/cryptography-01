# CRY-01-Q04 · Evidence and page map

The [reading copy](Q04.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](Q04.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–5](Q04.pdf#page=3) | [129 · Sharp stability exponents for reference marginal correction in Clifford splitting](papers/reference-marginal/main.pdf) | [TeX](papers/reference-marginal/main.tex) |
| [6–9](Q04.pdf#page=6) | [140 · A length-four certificate and recovery of both sign registers for seventy anticommuting tests](papers/seventy-tests/main.pdf) | [TeX](papers/seventy-tests/main.tex) |
| [10–13](Q04.pdf#page=10) | [153 · Spectral Stability of Sharp Clifford Overlap and a Three-Dimensional Memory Obstruction](papers/spectral-stability/main.pdf) | [TeX](papers/spectral-stability/main.tex) |
| [14–17](Q04.pdf#page=14) | [069 · Exact monogamy values through forty anticommuting tests via a level-three certificate](papers/forty-tests/main.pdf) | [TeX](papers/forty-tests/main.tex) |
| [18–23](Q04.pdf#page=18) | [089 · The exact level-two threshold for anticommuting encodings](papers/level-two/main.pdf) | [TeX](papers/level-two/main.tex) |

## Structure of optimal strategies and robust recovery

[Statement and model](Q04.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

The reference marginal argument supplies the channel reduction and sharp exponents. The finite-key arguments and agreement calculations supply the required rigidity inputs.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Sharp stability exponents for reference marginal correction in Clifford splitting](papers/reference-marginal/main.pdf) · [Source](papers/reference-marginal/main.tex)

   [1 The constraint and the metric](Q04.pdf#page=3) · [2 Positive completion on the reference](Q04.pdf#page=3) · [3 Distances](Q04.pdf#page=4) · [4 A sharp three-branch example](Q04.pdf#page=4) · [5 From score to exact channels](Q04.pdf#page=5)

2. [A length-four certificate and recovery of both sign registers for seventy anticommuting tests](papers/seventy-tests/main.pdf) · [Source](papers/seventy-tests/main.tex)

   [1 Physical score and moment levels](Q04.pdf#page=6) · [2 An exact calculation in the universal algebra](Q04.pdf#page=7) · [3 From disagreement to a coherent local record](Q04.pdf#page=8) · [4 Reproducing the calculation](Q04.pdf#page=9)

3. [Spectral Stability of Sharp Clifford Overlap and a Three-Dimensional Memory Obstruction](papers/spectral-stability/main.pdf) · [Source](papers/spectral-stability/main.tex)

   [1 Statement and scope](Q04.pdf#page=10) · [2 Two overlap identities](Q04.pdf#page=10) · [3 A sharp largest-eigenvalue bound](Q04.pdf#page=11) · [4 Quantitative rank-two stability](Q04.pdf#page=11) · [5 An exact obstruction from a three-dimensional memory](Q04.pdf#page=12) · [6 Validation and remaining questions](Q04.pdf#page=13)

4. [Exact monogamy values through forty anticommuting tests via a level-three certificate](papers/forty-tests/main.pdf) · [Source](papers/forty-tests/main.tex)

   [1 Statement and relation to the physical games](Q04.pdf#page=14) · [2 Positive matrices from the moment constraints](Q04.pdf#page=15) · [3 Working on the face of the elementary strategy](Q04.pdf#page=15) · [4 Removing the final error exactly](Q04.pdf#page=16)

5. [The exact level-two threshold for anticommuting encodings](papers/level-two/main.pdf) · [Source](papers/level-two/main.tex)

   [1 Statement and comparison](Q04.pdf#page=18) · [2 Building the certificate matrices](Q04.pdf#page=19) · [3 Proof by exact certificates](Q04.pdf#page=21) · [4 A direct check on all 868 words at K = 17](Q04.pdf#page=22)

## Verification

[S019](proofs/reserve.py) · Both modified agreement blocks for every count from 41 to 70. The subtraction is $`10^{-16}`$ for 41 through 69 and $`10^{-10}`$ for 70. This checks the diagonal reserve after congruence. Use the separate polynomial tests for the identities.

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations. Add `--deep` to include the extended reconstructions.

- [`seventy`](repro/seventy/) · [Saved output](repro/receipts/seventy/)
- [`forty`](repro/forty/) · [Saved output](repro/receipts/forty/)
- [`level-two`](repro/level-two/) · [Saved output](repro/receipts/level-two/)
- [`levels-audit`](repro/levels-audit/) · [Saved output](repro/receipts/levels-audit/)
- [`stability`](repro/stability/) · [Saved output](repro/receipts/stability/)
- [`face-audit`](repro/face-audit/) · [Saved output](repro/receipts/face-audit/)

## Scope

Constants can depend on $`K`$. These are Choi-state comparisons in the stated models. The finite reserve check alone gives neither optimality of the exponents nor a worst-input channel norm bound. Sharpness requires the reverse examples.
