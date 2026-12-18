# CRY-01-Q11 · Evidence and page map

The [reading copy](Q11.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](Q11.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–4](Q11.pdf#page=3) | [031 · Two disagreement bounds and a partial-transpose test](papers/correlation-tests/main.pdf) | [TeX](papers/correlation-tests/main.tex) |
| [5–9](Q11.pdf#page=5) | [103 · A Sharp Clifford Overlap Tradeoff and Bounds with One Bounded Quantum Memory](papers/overlap/main.pdf) | [TeX](papers/overlap/main.tex) |
| [10–13](Q11.pdf#page=10) | [153 · Spectral Stability of Sharp Clifford Overlap and a Three-Dimensional Memory Obstruction](papers/spectral-stability/main.pdf) | [TeX](papers/spectral-stability/main.tex) |
| [14–17](Q11.pdf#page=14) | [140 · A length-four certificate and recovery of both sign registers for seventy anticommuting tests](papers/seventy-tests/main.pdf) | [TeX](papers/seventy-tests/main.tex) |
| [18–21](Q11.pdf#page=18) | [069 · Exact monogamy values through forty anticommuting tests via a level-three certificate](papers/forty-tests/main.pdf) | [TeX](papers/forty-tests/main.tex) |
| [22–27](Q11.pdf#page=22) | [089 · The exact level-two threshold for anticommuting encodings](papers/level-two/main.pdf) | [TeX](papers/level-two/main.tex) |

## Schmidt number, fixed local dimensions and a three-dimensional receiver

[Statement and model](Q11.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

Use the correlation tests for the referee cut and the receiver dimension estimate. Use the finite-key proofs for the remaining small sizes.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Two disagreement bounds and a partial-transpose test](papers/correlation-tests/main.pdf) · [Source](papers/correlation-tests/main.tex)

   [1 The game](Q11.pdf#page=3) · [2 Referee support and local dimensions](Q11.pdf#page=3) · [3 A positive partial transpose on either marginal](Q11.pdf#page=4)

2. [A Sharp Clifford Overlap Tradeoff and Bounds with One Bounded Quantum Memory](papers/overlap/main.pdf) · [Source](papers/overlap/main.tex)

   [1 Statement](Q11.pdf#page=5) · [2 A complex Bessel inequality](Q11.pdf#page=5) · [3 Purification and the correlation budget](Q11.pdf#page=6) · [4 Guessing and a necessary memory size](Q11.pdf#page=6) · [5 A sharp, dimension-free overlap tradeoff](Q11.pdf#page=7) · [6 A stronger memory bound](Q11.pdf#page=8) · [7 Checks and limitations](Q11.pdf#page=9)

3. [Spectral Stability of Sharp Clifford Overlap and a Three-Dimensional Memory Obstruction](papers/spectral-stability/main.pdf) · [Source](papers/spectral-stability/main.tex)

   [1 Statement and scope](Q11.pdf#page=10) · [2 Two overlap identities](Q11.pdf#page=10) · [3 A sharp largest-eigenvalue bound](Q11.pdf#page=11) · [4 Quantitative rank-two stability](Q11.pdf#page=11) · [5 An exact obstruction from a three-dimensional memory](Q11.pdf#page=12) · [6 Validation and remaining questions](Q11.pdf#page=13)

4. [A length-four certificate and recovery of both sign registers for seventy anticommuting tests](papers/seventy-tests/main.pdf) · [Source](papers/seventy-tests/main.tex)

   [1 Physical score and moment levels](Q11.pdf#page=14) · [2 An exact calculation in the universal algebra](Q11.pdf#page=15) · [3 From disagreement to a coherent local record](Q11.pdf#page=16) · [4 Reproducing the calculation](Q11.pdf#page=17)

5. [Exact monogamy values through forty anticommuting tests via a level-three certificate](papers/forty-tests/main.pdf) · [Source](papers/forty-tests/main.tex)

   [1 Statement and relation to the physical games](Q11.pdf#page=18) · [2 Positive matrices from the moment constraints](Q11.pdf#page=19) · [3 Working on the face of the elementary strategy](Q11.pdf#page=19) · [4 Removing the final error exactly](Q11.pdf#page=20)

6. [The exact level-two threshold for anticommuting encodings](papers/level-two/main.pdf) · [Source](papers/level-two/main.tex)

   [1 Statement and comparison](Q11.pdf#page=22) · [2 Building the certificate matrices](Q11.pdf#page=23) · [3 Proof by exact certificates](Q11.pdf#page=25) · [4 A direct check on all 868 words at K = 17](Q11.pdf#page=26)

## Verification

[S024](proofs/reserve.py) · Both modified agreement blocks for every count from 41 to 70. The subtraction is $`10^{-16}`$ for 41 through 69 and $`10^{-10}`$ for 70. This checks the diagonal reserve after congruence. Use the separate polynomial tests for the identities.

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations. Add `--deep` to include the extended reconstructions.

- [`rank`](repro/rank/) · [Saved output](repro/receipts/rank/)
- [`memory-tests`](repro/memory-tests/) · [Saved output](repro/receipts/memory-tests/)
- [`forty`](repro/forty/) · [Saved output](repro/receipts/forty/)
- [`level-two`](repro/level-two/) · [Saved output](repro/receipts/level-two/)
- [`seventy`](repro/seventy/) · [Saved output](repro/receipts/seventy/)
- [`levels-audit`](repro/levels-audit/) · [Saved output](repro/receipts/levels-audit/)
- [`stability`](repro/stability/) · [Saved output](repro/receipts/stability/)
- [`memory-audit`](repro/memory-audit/) · [Saved output](repro/receipts/memory-audit/)
- [`face-audit`](repro/face-audit/) · [Saved output](repro/receipts/face-audit/)

## Scope

Mixed-state Schmidt number is a minimax over decompositions. It is neither the rank of a mixed marginal nor the pure-state rank between the two receivers. The program checks finite instances.
