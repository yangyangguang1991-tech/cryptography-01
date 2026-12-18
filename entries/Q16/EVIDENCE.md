# CRY-01-Q16 · Evidence and page map

The [reading copy](Q16.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](Q16.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–9](Q16.pdf#page=3) | [168 · A Clifford–Two-Qubit Correlation Inequality and Sharp Anticommuting MoE Bounds for All Binary Qubit Measurements](papers/two-qubits/main.pdf) | [TeX](papers/two-qubits/main.tex) |
| [10–13](Q16.pdf#page=10) | [153 · Spectral Stability of Sharp Clifford Overlap and a Three-Dimensional Memory Obstruction](papers/spectral-stability/main.pdf) | [TeX](papers/spectral-stability/main.tex) |

## Bessel inequalities and graph relaxations for two qubits

[Statement and model](Q16.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [A Clifford–Two-Qubit Correlation Inequality and Sharp Anticommuting MoE Bounds for All Binary Qubit Measurements](papers/two-qubits/main.pdf) · [Source](papers/two-qubits/main.tex)

   [1 Statement and scope](Q16.pdf#page=3) · [2 A real Bessel inequality](Q16.pdf#page=3) · [3 The two-qubit real form](Q16.pdf#page=4) · [4 An exact deficit identity](Q16.pdf#page=4) · [5 The MoE consequence](Q16.pdf#page=5) · [6 A uniform disagreement penalty in this model](Q16.pdf#page=5) · [7 Extension to all binary qubit measurements](Q16.pdf#page=6) · [8 Arbitrary key probabilities](Q16.pdf#page=7) · [9 Verification, earlier relaxations, and remaining work](Q16.pdf#page=8) · [10 The two graph certificates](Q16.pdf#page=8)

2. [Spectral Stability of Sharp Clifford Overlap and a Three-Dimensional Memory Obstruction](papers/spectral-stability/main.pdf) · [Source](papers/spectral-stability/main.tex)

   [1 Statement and scope](Q16.pdf#page=10) · [2 Two overlap identities](Q16.pdf#page=10) · [3 A sharp largest-eigenvalue bound](Q16.pdf#page=11) · [4 Quantitative rank-two stability](Q16.pdf#page=11) · [5 An exact obstruction from a three-dimensional memory](Q16.pdf#page=12) · [6 Validation and remaining questions](Q16.pdf#page=13)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`matrix`](repro/matrix/) · [Saved output](repro/receipts/matrix/)
- [`stability`](repro/stability/) · [Saved output](repro/receipts/stability/)
- [`correlation-audit`](repro/correlation-audit/) · [Saved output](repro/receipts/correlation-audit/)

## Scope

A counterexample using dimension three on one side cannot contradict a two-qubit result. Bounds for the graph relaxation, physical Bessel sum and density overlap concern three different optimizations.
