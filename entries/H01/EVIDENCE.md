# CRY-01-H01 · Evidence and page map

The [reading copy](H01.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](H01.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–5](H01.pdf#page=3) | [077 · Private queries and saturated chains](papers/hidden-chains/main.pdf) | [TeX](papers/hidden-chains/main.tex) |
| [6–7](H01.pdf#page=6) | [139 · Exact simulation with four stopping rules](papers/sequential-experiments/main.pdf) | [TeX](papers/sequential-experiments/main.tex) |

## Optimal finite interaction for families of hidden anomaly sets

[Statement and model](H01.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Private queries and saturated chains](papers/hidden-chains/main.pdf) · [Source](papers/hidden-chains/main.tex)

   [1 Model and value](H01.pdf#page=3) · [2 A finite recursion and its symmetric specialization](H01.pdf#page=4)

2. [Exact simulation with four stopping rules](papers/sequential-experiments/main.pdf) · [Source](papers/sequential-experiments/main.tex)

   [1 Setting and statement](H01.pdf#page=6) · [2 Inverting a finite classification experiment](H01.pdf#page=6) · [3 Unbounded ratios and repeated trials](H01.pdf#page=7)

## Verification

[S033](proofs/example.py) · For two maximal sets sharing one forced port and fair background calls, enumerate every deterministic depth-three query tree. Accept exactly the leaves compatible with a positive instance. This finite example tests the stated boundary and has no force beyond it.

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`chains`](repro/chains/) · [Saved output](repro/receipts/chains/)
- [`asymptotic`](repro/asymptotic/) · [Saved output](repro/receipts/asymptotic/)

## Scope

Timing, port identities and private queries are hidden unless explicitly communicated. The infimum ranges over all finite caps, which may increase with the required accuracy. Several maximal members can still permit attainment. For $`\{1,2\}`$ and $`\{1,3\}`$ at common $`q`$, querying port one $`v`$ times and accepting only all ones gives a constant honest view and null acceptance $`q^v`$. This is optimal by the likelihood of the all-ones path, and simulation needs no calls. The bounded-simulation infimum ranges over all finite caps. A single prescribed cap can give a different value.
