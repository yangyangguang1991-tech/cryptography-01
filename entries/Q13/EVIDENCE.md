# CRY-01-Q13 · Evidence and page map

The [reading copy](Q13.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](Q13.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–3](Q13.pdf#page=2) | [091 · A locally bipartite anticommutation graph](papers/local-neighborhoods/main.pdf) | [TeX](papers/local-neighborhoods/main.tex) |

## Local bipartite graphs, grouping and tree constructions

[Statement and model](Q13.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [A locally bipartite anticommutation graph](papers/local-neighborhoods/main.pdf) · [Source](papers/local-neighborhoods/main.tex)

   [Open the proof on page 2](Q13.pdf#page=2)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`networks`](repro/networks/) · [Saved output](repro/receipts/networks/)

## Scope

The hypothesis concerns the open neighborhoods of the anticommutation graph of one menu. A fixed menu can have a smaller value than the optimum over the entire class.
