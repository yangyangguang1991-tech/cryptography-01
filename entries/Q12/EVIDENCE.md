# CRY-01-Q12 · Evidence and page map

The [reading copy](Q12.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](Q12.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–4](Q12.pdf#page=3) | [144 · Fixed signs and an exact cone program](papers/signed-menus/main.pdf) | [TeX](papers/signed-menus/main.tex) |
| [5–12](Q12.pdf#page=5) | [124 · Clifford monogamy with a qubit receiver and bounds in arbitrary Clifford rank](papers/qubit-receiver/main.pdf) | [TeX](papers/qubit-receiver/main.tex) |

## Finite optimization for arbitrary sign graphs on one side

[Statement and model](Q12.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Fixed signs and an exact cone program](papers/signed-menus/main.pdf) · [Source](papers/signed-menus/main.tex)

   [1 Finite reduction](Q12.pdf#page=3) · [2 Complete multipartite anticommutation graph](Q12.pdf#page=3)

2. [Clifford monogamy with a qubit receiver and bounds in arbitrary Clifford rank](papers/qubit-receiver/main.pdf) · [Source](papers/qubit-receiver/main.tex)

   [1 Setup](Q12.pdf#page=5) · [2 Sparse case](Q12.pdf#page=6) · [3 An unrestricted nonlinear trial](Q12.pdf#page=6) · [4 Clifford directions on Bob](Q12.pdf#page=7) · [5 Three directions for every K](Q12.pdf#page=8) · [6 A spectral-gap criterion for arbitrary Bob tuples](Q12.pdf#page=8) · [7 Exact check for the scalar estimates](Q12.pdf#page=9) · [8 A nearly sharp bound in arbitrary Clifford rank](Q12.pdf#page=10) · [9 Literature and scope](Q12.pdf#page=12)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`weighted`](repro/weighted/) · [Saved output](repro/receipts/weighted/)
- [`cones`](repro/cones/) · [Saved output](repro/receipts/cones/)
- [`manuscript-tests`](repro/manuscript-tests/) · [Saved output](repro/receipts/manuscript-tests/)

## Scope

The graph signs are part of the input to this reduction. The special multipartite formula uses uniformity inside parts. This supplies no finite-dimensional algorithm for unrestricted pairs of menus.
