# CRY-01-Q02 · Evidence and page map

The [reading copy](Q02.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](Q02.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–8](Q02.pdf#page=3) | [042 · An Exact Sum-of-Squares Proof for the Eight-Observable Anticommuting Monogamy-of-Entanglement Game](papers/eight-observables/main.pdf) | [TeX](papers/eight-observables/main.tex) |
| [9–12](Q02.pdf#page=9) | [098 · An Exact Rational Certificate for the Nine-Observable Anticommuting Monogamy-of-Entanglement Game](papers/nine-observables/main.pdf) | [TeX](papers/nine-observables/main.tex) |
| [13–17](Q02.pdf#page=13) | [149 · Exact Certificates Through Sixteen Observables and a Strict Level-Two NPA Gap at Seventeen](papers/sixteen-observables/main.pdf) | [TeX](papers/sixteen-observables/main.tex) |
| [18–21](Q02.pdf#page=18) | [069 · Exact monogamy values through forty anticommuting tests via a level-three certificate](papers/forty-tests/main.pdf) | [TeX](papers/forty-tests/main.tex) |
| [22–25](Q02.pdf#page=22) | [140 · A length-four certificate and recovery of both sign registers for seventy anticommuting tests](papers/seventy-tests/main.pdf) | [TeX](papers/seventy-tests/main.tex) |
| [26–31](Q02.pdf#page=26) | [089 · The exact level-two threshold for anticommuting encodings](papers/level-two/main.pdf) | [TeX](papers/level-two/main.tex) |

## Unrestricted physical success probabilities for finitely many keys

[Statement and model](Q02.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [An Exact Sum-of-Squares Proof for the Eight-Observable Anticommuting Monogamy-of-Entanglement Game](papers/eight-observables/main.pdf) · [Source](papers/eight-observables/main.tex)

   [1 The game and the result](Q02.pdf#page=3) · [2 Reduction to a dimension-independent operator inequality](Q02.pdf#page=4) · [3 Definitions and basic identities for the certificate](Q02.pdf#page=4) · [4 Four explicit auxiliary sum-of-squares identities](Q02.pdf#page=5) · [5 The final certificate and the upper bound](Q02.pdf#page=6) · [6 An explicit attaining strategy](Q02.pdf#page=7) · [7 Verification, prior work, and the scope of the conclusion](Q02.pdf#page=7)

2. [An Exact Rational Certificate for the Nine-Observable Anticommuting Monogamy-of-Entanglement Game](papers/nine-observables/main.pdf) · [Source](papers/nine-observables/main.tex)

   [1 Statement and physical scope](Q02.pdf#page=9) · [2 Exact Gram identity](Q02.pdf#page=10) · [3 Exact positivity certificate](Q02.pdf#page=10) · [4 Reproducibility and status](Q02.pdf#page=11) · [5 Relation to the literature and limitations](Q02.pdf#page=12)

3. [Exact Certificates Through Sixteen Observables and a Strict Level-Two NPA Gap at Seventeen](papers/sixteen-observables/main.pdf) · [Source](papers/sixteen-observables/main.tex)

   [1 Algebra, game and relaxation](Q02.pdf#page=13) · [2 Exact upper bounds for 8 ≤ K ≤ 16](Q02.pdf#page=14) · [3 A strict level-two gap at K=17](Q02.pdf#page=15) · [4 Reproduction, comparison and limits](Q02.pdf#page=16)

4. [Exact monogamy values through forty anticommuting tests via a level-three certificate](papers/forty-tests/main.pdf) · [Source](papers/forty-tests/main.tex)

   [1 Statement and relation to the physical games](Q02.pdf#page=18) · [2 Positive matrices from the moment constraints](Q02.pdf#page=19) · [3 Working on the face of the elementary strategy](Q02.pdf#page=19) · [4 Removing the final error exactly](Q02.pdf#page=20)

5. [A length-four certificate and recovery of both sign registers for seventy anticommuting tests](papers/seventy-tests/main.pdf) · [Source](papers/seventy-tests/main.tex)

   [1 Physical score and moment levels](Q02.pdf#page=22) · [2 An exact calculation in the universal algebra](Q02.pdf#page=23) · [3 From disagreement to a coherent local record](Q02.pdf#page=24) · [4 Reproducing the calculation](Q02.pdf#page=25)

6. [The exact level-two threshold for anticommuting encodings](papers/level-two/main.pdf) · [Source](papers/level-two/main.tex)

   [1 Statement and comparison](Q02.pdf#page=26) · [2 Building the certificate matrices](Q02.pdf#page=27) · [3 Proof by exact certificates](Q02.pdf#page=29) · [4 A direct check on all 868 words at K = 17](Q02.pdf#page=30)

## Verification

[S022](proofs/reserve.py) · Both modified agreement blocks for every count from 41 to 70. The subtraction is $`10^{-16}`$ for 41 through 69 and $`10^{-10}`$ for 70. This checks the diagonal reserve after congruence. Use the separate polynomial tests for the identities.

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations. Add `--deep` to include the extended reconstructions.

- [`seventy`](repro/seventy/) · [Saved output](repro/receipts/seventy/)
- [`forty`](repro/forty/) · [Saved output](repro/receipts/forty/)
- [`four-gap`](repro/four-gap/) · [Saved output](repro/receipts/four-gap/)
- [`nine`](repro/nine/) · [Saved output](repro/receipts/nine/)
- [`level-two`](repro/level-two/) · [Saved output](repro/receipts/level-two/)
- [`nine-audit`](repro/nine-audit/) · [Saved output](repro/receipts/nine-audit/)
- [`levels-audit`](repro/levels-audit/) · [Saved output](repro/receipts/levels-audit/)
- [`face-audit`](repro/face-audit/) · [Saved output](repro/receipts/face-audit/)

## Scope

The fourth-level gap at 71 marks the end of this proof of physical equality. It supplies no physical violation at 71. At degree five Botteron proves equality through 76. The comparison leaves 77 through 178 unsettled. The trivial one-key case is treated separately.
