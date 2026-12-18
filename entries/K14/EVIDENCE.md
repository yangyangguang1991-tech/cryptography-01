# CRY-01-K14 · Evidence and page map

The [reading copy](K14.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](K14.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–6](K14.pdf#page=2) | [082 · Joint Eve channels strictly outperform product channels for two stochastic bits on the four-letter source](papers/joint-channel/main.pdf) | [TeX](papers/joint-channel/main.tex) |
| [7–11](K14.pdf#page=7) | [072 · Growing block size is necessary for products of Eve channels on the four-letter Renner–Wolf source](papers/growing-blocks/main.pdf) | [TeX](papers/growing-blocks/main.tex) |
| [12–15](K14.pdf#page=12) | [002 · Adaptive class information and spectral erasure at all lengths](papers/adaptive-class/main.pdf) | [TeX](papers/adaptive-class/main.tex) |
| [16–19](K14.pdf#page=16) | [109 · A necessary and sufficient parity test against the full opposite word](papers/parity-test/main.pdf) | [TeX](papers/parity-test/main.tex) |

## Joint processing versus block products

[Statement and model](K14.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Joint Eve channels strictly outperform product channels for two stochastic bits on the four-letter source](papers/joint-channel/main.pdf) · [Source](papers/joint-channel/main.tex)

   A two-letter ingredient · From a word to one bit · A single witness for all real noise values above one

2. [Growing block size is necessary for products of Eve channels on the four-letter Renner–Wolf source](papers/growing-blocks/main.pdf) · [Source](papers/growing-blocks/main.tex)

   A rule involving every boundary · Linear constraints on a scalar Alice rule · Avoiding every small partition simultaneously

3. [Adaptive class information and spectral erasure at all lengths](papers/adaptive-class/main.pdf) · [Source](papers/adaptive-class/main.tex)

   The observation and its moments · A support test and its converse for generic coefficients · Examples beyond a fixed local choice

4. [A necessary and sufficient parity test against the full opposite word](papers/parity-test/main.pdf) · [Source](papers/parity-test/main.tex)

   The retained observations · A strict advantage over adaptive individual sign queries · A strict advantage over arbitrary product Eve channels

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`manuscript-tests`](repro/manuscript-tests/) · [Saved output](repro/receipts/manuscript-tests/)

## Scope

The product obstruction uses $`x>1`$. Joint processing in the examples works already for $`x\ge1`$. The length 26 is a sufficient construction length. The general estimate alone does not make it minimal. The obstruction uses the four-letter XOR source, positive integer block size and retained block outputs without further joint processing.
