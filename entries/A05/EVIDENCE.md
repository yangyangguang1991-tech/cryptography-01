# CRY-01-A05 · Evidence and page map

The [reading copy](A05.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](A05.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–4](A05.pdf#page=3) | [167 · Breaking antipodal symmetry by two adjacent pairs](papers/two-pair-separation/main.pdf) | [TeX](papers/two-pair-separation/main.tex) |
| [5–7](A05.pdf#page=5) | [050 · Erasure envelopes by ordered Boolean tables](papers/face-envelopes/main.pdf) | [TeX](papers/face-envelopes/main.tex) |

## An infinite separation from odd functions and balanced halfspaces

[Statement and model](A05.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

Read both the pair separation and the face envelope. The pair comparison uses the actual envelope winners, so the enumeration is part of the dependency chain.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Breaking antipodal symmetry by two adjacent pairs](papers/two-pair-separation/main.pdf) · [Source](papers/two-pair-separation/main.tex)

   [Open the proof on page 3](A05.pdf#page=3)

2. [Erasure envelopes by ordered Boolean tables](papers/face-envelopes/main.pdf) · [Source](papers/face-envelopes/main.tex)

   [1 A coefficientwise monotone reduction](A05.pdf#page=5) · [2 Finite theorem and its proof](A05.pdf#page=6)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`seven`](repro/seven/) · [Saved output](repro/receipts/seven/)
- [`eight`](repro/eight/) · [Saved output](repro/receipts/eight/)
- [`crossings`](repro/crossings/) · [Saved output](repro/receipts/crossings/)
- [`pairs`](repro/pairs/) · [Saved output](repro/receipts/pairs/)

## Scope

The small interval shrinks with dimension. The two-pair finite tests and the eight-bit exhaustive proof have different roles. Earlier majority counterexamples alone do not give separation from every odd function.
