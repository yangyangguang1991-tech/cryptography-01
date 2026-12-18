# CRY-01-Q06 · Evidence and page map

The [reading copy](Q06.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](Q06.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–7](Q06.pdf#page=2) | [089 · The exact level-two threshold for anticommuting encodings](papers/level-two/main.pdf) | [TeX](papers/level-two/main.tex) |
| [8–13](Q06.pdf#page=8) | [088 · Integer certificates for a strict level-three gap in anticommuting encodings from 41 labels onward](papers/level-three-gap/main.pdf) | [TeX](papers/level-three-gap/main.tex) |
| [14–19](Q06.pdf#page=14) | [087 · The exact threshold at level four for the signed moment relaxation of the anticommuting game](papers/level-four/main.pdf) | [TeX](papers/level-four/main.tex) |
| [20–24](Q06.pdf#page=20) | [149 · Exact Certificates Through Sixteen Observables and a Strict Level-Two NPA Gap at Seventeen](papers/sixteen-observables/main.pdf) | [TeX](papers/sixteen-observables/main.tex) |

## Infinite-key limits of the second and third relaxations

[Statement and model](Q06.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [The exact level-two threshold for anticommuting encodings](papers/level-two/main.pdf) · [Source](papers/level-two/main.tex)

   [1 Statement and comparison](Q06.pdf#page=2) · [2 Building the certificate matrices](Q06.pdf#page=3) · [3 Proof by exact certificates](Q06.pdf#page=5) · [4 A direct check on all 868 words at K = 17](Q06.pdf#page=6)

2. [Integer certificates for a strict level-three gap in anticommuting encodings from 41 labels onward](papers/level-three-gap/main.pdf) · [Source](papers/level-three-gap/main.tex)

   [1 The precise level](Q06.pdf#page=8) · [2 A complete block test without irreducible representations](Q06.pdf#page=9) · [3 Restriction and the infinite blocks](Q06.pdf#page=10) · [4 Exact primal witnesses](Q06.pdf#page=11) · [5 A certified twelve-place value at infinity](Q06.pdf#page=12)

3. [The exact threshold at level four for the signed moment relaxation of the anticommuting game](papers/level-four/main.pdf) · [Source](papers/level-four/main.tex)

   [1 The cutoff](Q06.pdf#page=14) · [2 Seventeen rational inputs](Q06.pdf#page=14) · [3 Two checks of positivity](Q06.pdf#page=15) · [4 Covering all larger integers](Q06.pdf#page=16) · [5 How the thirteen inputs were found](Q06.pdf#page=18)

4. [Exact Certificates Through Sixteen Observables and a Strict Level-Two NPA Gap at Seventeen](papers/sixteen-observables/main.pdf) · [Source](papers/sixteen-observables/main.tex)

   [1 Algebra, game and relaxation](Q06.pdf#page=20) · [2 Exact upper bounds for 8 ≤ K ≤ 16](Q06.pdf#page=21) · [3 A strict level-two gap at K=17](Q06.pdf#page=22) · [4 Reproduction, comparison and limits](Q06.pdf#page=23)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations. Add `--deep` to include the extended reconstructions.

- [`level-two`](repro/level-two/) · [Saved output](repro/receipts/level-two/)
- [`three-gap`](repro/three-gap/) · [Saved output](repro/receipts/three-gap/)
- [`tail`](repro/tail/) · [Saved output](repro/receipts/tail/)
- [`levels-audit`](repro/levels-audit/) · [Saved output](repro/receipts/levels-audit/)

## Scope

The enclosures concern the two relaxations. They are neither closed forms nor confidence intervals for a limiting physical score.
