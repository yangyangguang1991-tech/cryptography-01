# CRY-01-Q03 · Evidence and page map

The [reading copy](Q03.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](Q03.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–8](Q03.pdf#page=3) | [089 · The exact level-two threshold for anticommuting encodings](papers/level-two/main.pdf) | [TeX](papers/level-two/main.tex) |
| [9–12](Q03.pdf#page=9) | [069 · Exact monogamy values through forty anticommuting tests via a level-three certificate](papers/forty-tests/main.pdf) | [TeX](papers/forty-tests/main.tex) |
| [13–18](Q03.pdf#page=13) | [088 · Integer certificates for a strict level-three gap in anticommuting encodings from 41 labels onward](papers/level-three-gap/main.pdf) | [TeX](papers/level-three-gap/main.tex) |
| [19–22](Q03.pdf#page=19) | [140 · A length-four certificate and recovery of both sign registers for seventy anticommuting tests](papers/seventy-tests/main.pdf) | [TeX](papers/seventy-tests/main.tex) |
| [23–25](Q03.pdf#page=23) | [058 · The first strict gap at level four occurs at seventy-one keys](papers/first-gap/main.pdf) | [TeX](papers/first-gap/main.tex) |
| [26–31](Q03.pdf#page=26) | [087 · The exact threshold at level four for the signed moment relaxation of the anticommuting game](papers/level-four/main.pdf) | [TeX](papers/level-four/main.tex) |
| [32–36](Q03.pdf#page=32) | [149 · Exact Certificates Through Sixteen Observables and a Strict Level-Two NPA Gap at Seventeen](papers/sixteen-observables/main.pdf) | [TeX](papers/sixteen-observables/main.tex) |

## Exact thresholds for moment relaxations at levels two through four

[Statement and model](Q03.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [The exact level-two threshold for anticommuting encodings](papers/level-two/main.pdf) · [Source](papers/level-two/main.tex)

   [1 Statement and comparison](Q03.pdf#page=3) · [2 Building the certificate matrices](Q03.pdf#page=4) · [3 Proof by exact certificates](Q03.pdf#page=6) · [4 A direct check on all 868 words at K = 17](Q03.pdf#page=7)

2. [Exact monogamy values through forty anticommuting tests via a level-three certificate](papers/forty-tests/main.pdf) · [Source](papers/forty-tests/main.tex)

   [1 Statement and relation to the physical games](Q03.pdf#page=9) · [2 Positive matrices from the moment constraints](Q03.pdf#page=10) · [3 Working on the face of the elementary strategy](Q03.pdf#page=10) · [4 Removing the final error exactly](Q03.pdf#page=11)

3. [Integer certificates for a strict level-three gap in anticommuting encodings from 41 labels onward](papers/level-three-gap/main.pdf) · [Source](papers/level-three-gap/main.tex)

   [1 The precise level](Q03.pdf#page=13) · [2 A complete block test without irreducible representations](Q03.pdf#page=14) · [3 Restriction and the infinite blocks](Q03.pdf#page=15) · [4 Exact primal witnesses](Q03.pdf#page=16) · [5 A certified twelve-place value at infinity](Q03.pdf#page=17)

4. [A length-four certificate and recovery of both sign registers for seventy anticommuting tests](papers/seventy-tests/main.pdf) · [Source](papers/seventy-tests/main.tex)

   [1 Physical score and moment levels](Q03.pdf#page=19) · [2 An exact calculation in the universal algebra](Q03.pdf#page=20) · [3 From disagreement to a coherent local record](Q03.pdf#page=21) · [4 Reproducing the calculation](Q03.pdf#page=22)

5. [The first strict gap at level four occurs at seventy-one keys](papers/first-gap/main.pdf) · [Source](papers/first-gap/main.tex)

   [1 A strict lower witness](Q03.pdf#page=23) · [2 The five full tests](Q03.pdf#page=23) · [3 A second verification and the search](Q03.pdf#page=25)

6. [The exact threshold at level four for the signed moment relaxation of the anticommuting game](papers/level-four/main.pdf) · [Source](papers/level-four/main.tex)

   [1 The cutoff](Q03.pdf#page=26) · [2 Seventeen rational inputs](Q03.pdf#page=26) · [3 Two checks of positivity](Q03.pdf#page=27) · [4 Covering all larger integers](Q03.pdf#page=28) · [5 How the thirteen inputs were found](Q03.pdf#page=30)

7. [Exact Certificates Through Sixteen Observables and a Strict Level-Two NPA Gap at Seventeen](papers/sixteen-observables/main.pdf) · [Source](papers/sixteen-observables/main.tex)

   [1 Algebra, game and relaxation](Q03.pdf#page=32) · [2 Exact upper bounds for 8 ≤ K ≤ 16](Q03.pdf#page=33) · [3 A strict level-two gap at K=17](Q03.pdf#page=34) · [4 Reproduction, comparison and limits](Q03.pdf#page=35)

## Verification

[S023](proofs/reserve.py) · Both modified agreement blocks for every count from 41 to 70. The subtraction is $`10^{-16}`$ for 41 through 69 and $`10^{-10}`$ for 70. This checks the diagonal reserve after congruence. Use the separate polynomial tests for the identities.

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations. Add `--deep` to include the extended reconstructions.

- [`seventy`](repro/seventy/) · [Saved output](repro/receipts/seventy/)
- [`forty`](repro/forty/) · [Saved output](repro/receipts/forty/)
- [`level-two`](repro/level-two/) · [Saved output](repro/receipts/level-two/)
- [`three-gap`](repro/three-gap/) · [Saved output](repro/receipts/three-gap/)
- [`four-gap`](repro/four-gap/) · [Saved output](repro/receipts/four-gap/)
- [`tail`](repro/tail/) · [Saved output](repro/receipts/tail/)
- [`benchmark`](repro/benchmark/) · [Saved output](repro/receipts/benchmark/)
- [`levels-audit`](repro/levels-audit/) · [Saved output](repro/receipts/levels-audit/)
- [`extra-gap`](repro/extra-gap/) · [Saved output](repro/receipts/extra-gap/)
- [`face-audit`](repro/face-audit/) · [Saved output](repro/receipts/face-audit/)

## Scope

Feasible truncated moments need not have a quantum realization. The first relaxation gap cannot identify the first physical counterexample. The bounds quoted here refer to the particular normalization in the papers.
