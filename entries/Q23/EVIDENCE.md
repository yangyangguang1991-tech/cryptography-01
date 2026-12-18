# CRY-01-Q23 · Evidence and page map

The [reading copy](Q23.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](Q23.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–4](Q23.pdf#page=3) | [092 · Subgame bounds, local changes and odd parity](papers/local-variations/main.pdf) | [TeX](papers/local-variations/main.tex) |
| [5–11](Q23.pdf#page=5) | [163 · Finite-key transfer and moment obstructions in anticommuting monogamy games](papers/transfer-moments/main.pdf) | [TeX](papers/transfer-moments/main.tex) |
| [12–16](Q23.pdf#page=12) | [103 · A Sharp Clifford Overlap Tradeoff and Bounds with One Bounded Quantum Memory](papers/overlap/main.pdf) | [TeX](papers/overlap/main.tex) |
| [17–21](Q23.pdf#page=17) | [108 · An exact parity representation of the Pauli guessing game and a constant gap for bounded-degree Majorana products](papers/parity-representation/main.pdf) | [TeX](papers/parity-representation/main.tex) |

## Local changes, transfer between subgames and disagreement bounds

[Statement and model](Q23.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

Read the variations and parity proof for the score comparison. The other papers give restricted tests in their own models.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Subgame bounds, local changes and odd parity](papers/local-variations/main.pdf) · [Source](papers/local-variations/main.tex)

   [1 Restrictions from local and joint changes](Q23.pdf#page=3) · [2 Combining subgames](Q23.pdf#page=3) · [3 Parity as a single anticommuting observable](Q23.pdf#page=3)

2. [Finite-key transfer and moment obstructions in anticommuting monogamy games](papers/transfer-moments/main.pdf) · [Source](papers/transfer-moments/main.tex)

   [Open the proof on page 5](Q23.pdf#page=5)

3. [A Sharp Clifford Overlap Tradeoff and Bounds with One Bounded Quantum Memory](papers/overlap/main.pdf) · [Source](papers/overlap/main.tex)

   [1 Statement](Q23.pdf#page=12) · [2 A complex Bessel inequality](Q23.pdf#page=12) · [3 Purification and the correlation budget](Q23.pdf#page=13) · [4 Guessing and a necessary memory size](Q23.pdf#page=13) · [5 A sharp, dimension-free overlap tradeoff](Q23.pdf#page=14) · [6 A stronger memory bound](Q23.pdf#page=15) · [7 Checks and limitations](Q23.pdf#page=16)

4. [An exact parity representation of the Pauli guessing game and a constant gap for bounded-degree Majorana products](papers/parity-representation/main.pdf) · [Source](papers/parity-representation/main.tex)

   [1 Exact transfer](Q23.pdf#page=17) · [2 Sparse incidence representations](Q23.pdf#page=19) · [3 Consequences and limits](Q23.pdf#page=20) · [4 A limit on sparse representations](Q23.pdf#page=21)

## Verification

[S020](proofs/endpoint.py) · The 4,096-key coefficient check is rerun on a temporary copy. The program checks the Gram extraction, seven positive pivots, the remaining zero block, strict concavity and both endpoint signs over the rationals.

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations. Add `--deep` to include the extended reconstructions.

- [`networks`](repro/networks/) · [Saved output](repro/receipts/networks/)
- [`rewire`](repro/rewire/) · [Saved output](repro/receipts/rewire/)
- [`incidence`](repro/incidence/) · [Saved output](repro/receipts/incidence/)
- [`memory-audit`](repro/memory-audit/) · [Saved output](repro/receipts/memory-audit/)
- [`sector-transfer`](repro/sector-transfer/) · [Saved output](repro/receipts/sector-transfer/)
- [`single-sos`](repro/single-sos/) · [Saved output](repro/receipts/single-sos/)

## Scope

These necessary conditions do not characterize global optimality. The parity sign is positive at even length. Numerical failure to improve a local strategy supplies no proof. Independent keys or a nonuniform law within a parity class require a separate argument.
