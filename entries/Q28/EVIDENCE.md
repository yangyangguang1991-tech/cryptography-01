# CRY-01-Q28 · Evidence and page map

The [reading copy](Q28.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](Q28.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–8](Q28.pdf#page=3) | [026 · Two complementary sources give a joint guessing probability of 17/32 for Clifford encryption](papers/complementary-labels/main.pdf) | [TeX](papers/complementary-labels/main.tex) |
| [9–13](Q28.pdf#page=9) | [045 · Exact optimality for complementary helper states with arbitrary shared entanglement](papers/exact-optimum/main.pdf) | [TeX](papers/exact-optimum/main.tex) |
| [14–17](Q28.pdf#page=14) | [133 · Equality conditions, real measurements and biased branches for complementary helper states](papers/rigidity/main.pdf) | [TeX](papers/rigidity/main.tex) |

## Optimality of 17/32 for a fixed pair of complementary sources

[Statement and model](Q28.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Two complementary sources give a joint guessing probability of 17/32 for Clifford encryption](papers/complementary-labels/main.pdf) · [Source](papers/complementary-labels/main.tex)

   [1 Statement](Q28.pdf#page=3) · [2 A small guessing problem](Q28.pdf#page=4) · [3 Many peripheral systems](Q28.pdf#page=5) · [4 A stronger finite-size estimate](Q28.pdf#page=6) · [5 Legal channel and operator witness](Q28.pdf#page=7)

2. [Exact optimality for complementary helper states with arbitrary shared entanglement](papers/exact-optimum/main.pdf) · [Source](papers/exact-optimum/main.tex)

   [1 Setting and result](Q28.pdf#page=9) · [2 An inequality for two coupled output blocks](Q28.pdf#page=10) · [3 The six-by-six contractions](Q28.pdf#page=11) · [4 Charging the joint moment](Q28.pdf#page=12) · [5 Attainment and scope](Q28.pdf#page=13)

3. [Equality conditions, real measurements and biased branches for complementary helper states](papers/rigidity/main.pdf) · [Source](papers/rigidity/main.tex)

   [1 Necessary conditions for equality without shared ancillas](Q28.pdf#page=14) · [2 A gap for real measurements without shared auxiliary systems](Q28.pdf#page=15) · [3 One shared pair suffices for realification](Q28.pdf#page=16) · [4 Nonuniform branch probabilities](Q28.pdf#page=16) · [5 All branch biases without a shared auxiliary state](Q28.pdf#page=17)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`basis`](repro/basis/) · [Saved output](repro/receipts/basis/)
- [`optimality`](repro/optimality/) · [Saved output](repro/receipts/optimality/)

## Scope

The helper sources are fixed. Modifying their state or allowing a different cross-register construction changes the feasible set. This value is not an unrestricted upper bound on the original encryption game.
