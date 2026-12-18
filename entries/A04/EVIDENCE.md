# CRY-01-A04 · Evidence and page map

The [reading copy](A04.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](A04.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–5](A04.pdf#page=3) | [050 · Erasure envelopes by ordered Boolean tables](papers/face-envelopes/main.pdf) | [TeX](papers/face-envelopes/main.tex) |

## Erasure prediction curves for fair secrets on seven and eight bits

[Statement and model](A04.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

The face enumeration and orbit reduction establish the upper bounds. Check seven and eight bits separately, then isolate crossings and test ties. The independent face sum for row B establishes attainment only.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Erasure envelopes by ordered Boolean tables](papers/face-envelopes/main.pdf) · [Source](papers/face-envelopes/main.tex)

   [1 A coefficientwise monotone reduction](A04.pdf#page=3) · [2 Finite theorem and its proof](A04.pdf#page=4)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`seven`](repro/seven/) · [Saved output](repro/receipts/seven/)
- [`eight`](repro/eight/) · [Saved output](repro/receipts/eight/)
- [`crossings`](repro/crossings/) · [Saved output](repro/receipts/crossings/)

## Scope

The nine coefficients of B can also be obtained directly from weights $`(9,8,7,6,6,5,4,4)`$. That calculation only establishes attainment. The sorting reduction and the exhaustive envelope checks establish the upper bound. Ivanisvili and Xie already gave a five-bit counterexample at $`p=0.40`$. This result uses a different dimension and an entire interval.
