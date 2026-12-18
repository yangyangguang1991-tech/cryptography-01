# CRY-01-L04 · Evidence and page map

The [reading copy](L04.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](L04.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–4](L04.pdf#page=2) | [107 · Simultaneous parity guesses with classical and quantum signals](papers/parity-cutoffs/main.pdf) | [TeX](papers/parity-cutoffs/main.tex) |

## Finite cutoffs under general classical noise

[Statement and model](L04.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Simultaneous parity guesses with classical and quantum signals](papers/parity-cutoffs/main.pdf) · [Source](papers/parity-cutoffs/main.tex)

   [1 Binary coupling](L04.pdf#page=2) · [2 Additive noise](L04.pdf#page=2) · [3 Arbitrary finite classical observations](L04.pdf#page=3) · [4 Full-rank joint quantum states](L04.pdf#page=3)

## Verification

[S032](proofs/example.py) · Both players observe the same fair bit, independent of a fair target sign. Enumerate up to five copies and maximize unanimous success at each observed string of the disconnected example. This finite example tests the stated boundary and has no force beyond it.

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`signals`](repro/signals/) · [Saved output](repro/receipts/signals/)

## Scope

Under the stated support assumptions the eventual success equals one half exactly when $`\mathbb E[S\mid C]=0`$ almost surely. Indeed $`\mathbb E|\mathbb E[S\mid C]|`$ vanishes exactly then. If both players observe the same fair bit independent of the fair target, there are two components and the success is one half for every length. Deterministic components can instead be handled by conditioning on their locations.
