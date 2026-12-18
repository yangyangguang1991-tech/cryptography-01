# CRY-01-F22 · Evidence and page map

The [reading copy](F22.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](F22.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–7](F22.pdf#page=3) | [169 · Statistical zero knowledge for farness by a hidden subset test](papers/two-stage/main.pdf) | [TeX](papers/two-stage/main.tex) |
| [8–10](F22.pdf#page=8) | [024 · Linear private simultaneous comparison with perfect transcript privacy](papers/comparison/main.pdf) | [TeX](papers/comparison/main.tex) |
| [11–16](F22.pdf#page=11) | [156 · Two exchanges for private verification of distribution farness](papers/staged-test/main.pdf) | [TeX](papers/staged-test/main.tex) |
| [17–23](F22.pdf#page=17) | [115 · Polynomial communication for private verification of distribution farness with entangled soundness](papers/polynomial-table/main.pdf) | [TeX](papers/polynomial-table/main.tex) |

## Additional communication in two-stage farness verification

[Statement and model](F22.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Statistical zero knowledge for farness by a hidden subset test](papers/two-stage/main.pdf) · [Source](papers/two-stage/main.tex)

   [1 Model and result](F22.pdf#page=3) · [2 The subset test](F22.pdf#page=3) · [3 Applying the test to two distributions](F22.pdf#page=5) · [4 More general tests and boundaries](F22.pdf#page=7)

2. [Linear private simultaneous comparison with perfect transcript privacy](papers/comparison/main.pdf) · [Source](papers/comparison/main.tex)

   [1 The comparison experiment](F22.pdf#page=8) · [2 Hidden branches](F22.pdf#page=8) · [3 Hiding the unused leaves](F22.pdf#page=9) · [4 Lower bounds](F22.pdf#page=10)

3. [Two exchanges for private verification of distribution farness](papers/staged-test/main.pdf) · [Source](papers/staged-test/main.tex)

   [1 Model and result](F22.pdf#page=11) · [2 A table game with an exact value](F22.pdf#page=12) · [3 Hidden labels and quantisation](F22.pdf#page=12) · [4 First answers: a masked comparison](F22.pdf#page=13) · [5 Second exchange: opening one intersection](F22.pdf#page=14) · [6 Completeness, soundness and privacy](F22.pdf#page=15) · [7 Costs and limits](F22.pdf#page=16)

4. [Polynomial communication for private verification of distribution farness with entangled soundness](papers/polynomial-table/main.pdf) · [Source](papers/polynomial-table/main.tex)

   [1 Statement and conventions](F22.pdf#page=17) · [2 Samples and a masked comparison](F22.pdf#page=17) · [3 An encoding of a secret threshold](F22.pdf#page=18) · [4 Messages and honest simulation](F22.pdf#page=19) · [5 Soundness with entangled provers](F22.pdf#page=20) · [6 Resources and scope](F22.pdf#page=22)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`protocol`](repro/protocol/) · [Saved output](repro/receipts/protocol/)
- [`comparison`](repro/comparison/) · [Saved output](repro/receipts/comparison/)
- [`manuscript-tests`](repro/manuscript-tests/) · [Saved output](repro/receipts/manuscript-tests/)

## Scope

The comparison is accompanied by a table whose length is exponential in the fixed sample count. The argument uses two stages. It does not give the same overhead for a single simultaneous exchange. Individual simulation is for a specified role. A common simulator is given the role explicitly.
