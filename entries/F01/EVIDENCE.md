# CRY-01-F01 · Evidence and page map

The [reading copy](F01.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](F01.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–9](F01.pdf#page=3) | [064 · Simultaneous proofs of distribution farness using fixed Hamming layers](papers/fixed-layers/main.pdf) | [TeX](papers/fixed-layers/main.tex) |
| [10–14](F01.pdf#page=10) | [020 · Private index selection with one common label and a bound on higher Fourier degrees](papers/common-label/main.pdf) | [TeX](papers/common-label/main.tex) |
| [15–24](F01.pdf#page=15) | [123 · One simultaneous round for private farness verification with commuting-operator soundness](papers/quantum-soundness/main.pdf) | [TeX](papers/quantum-soundness/main.tex) |
| [25–28](F01.pdf#page=25) | [102 · Exact optimal simulation error at finite sample budgets for positive near thresholds](papers/optimum-error/main.pdf) | [TeX](papers/optimum-error/main.tex) |
| [29–35](F01.pdf#page=29) | [174 · A variational formula and certified linear programs for optimal finite-sample zero-knowledge error](papers/variational-formula/main.pdf) | [TeX](papers/variational-formula/main.tex) |
| [36–41](F01.pdf#page=36) | [145 · Optimal simulation error for statistical zero knowledge in distribution farness verification](papers/simulation-exponents/main.pdf) | [TeX](papers/simulation-exponents/main.tex) |
| [42–48](F01.pdf#page=42) | [115 · Polynomial communication for private verification of distribution farness with entangled soundness](papers/polynomial-table/main.pdf) | [TeX](papers/polynomial-table/main.tex) |
| [49–51](F01.pdf#page=49) | [023 · Commuting-operator soundness and a separation for two-exchange farness verification](papers/commuting-soundness/main.pdf) | [TeX](papers/commuting-soundness/main.tex) |

## One-round statistical zero knowledge for farness of arbitrary distributions

[Statement and model](F01.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Simultaneous proofs of distribution farness using fixed Hamming layers](papers/fixed-layers/main.pdf) · [Source](papers/fixed-layers/main.tex)

   [1 Scope and result](F01.pdf#page=3) · [2 The hidden origin experiment](F01.pdf#page=3) · [3 A comparison with a unique common index](F01.pdf#page=4) · [4 Questions and answers](F01.pdf#page=5) · [5 Spectral estimates](F01.pdf#page=6) · [6 Soundness with arbitrary classical selection](F01.pdf#page=7) · [7 Finite tapes and communication](F01.pdf#page=8) · [8 A consequence for finite budgets](F01.pdf#page=9)

2. [Private index selection with one common label and a bound on higher Fourier degrees](papers/common-label/main.pdf) · [Source](papers/common-label/main.tex)

   [1 Questions, lists and privacy](F01.pdf#page=10) · [2 Nonnegative weights](F01.pdf#page=11) · [3 A bound uniform in the strategy](F01.pdf#page=12) · [4 An averaging lemma in the commutant](F01.pdf#page=13)

3. [One simultaneous round for private farness verification with commuting-operator soundness](papers/quantum-soundness/main.pdf) · [Source](papers/quantum-soundness/main.tex)

   [1 Model and results](F01.pdf#page=15) · [2 A test using signed strings](F01.pdf#page=15) · [3 A dimension-free estimate for the leading term](F01.pdf#page=17) · [4 Implementing the honest comparison](F01.pdf#page=19) · [5 An arbitrary hidden catalogue in one round](F01.pdf#page=21)

## Supporting derivations

These additional local papers supply arguments used by the primary proofs or their corollaries. Their hypotheses and conclusions are listed separately in the [mathematical review](REVIEW.md). Only the claims under the entry statement and scope are attributed to this entry.

- [Exact optimal simulation error at finite sample budgets for positive near thresholds](papers/optimum-error/main.pdf) · [TeX](papers/optimum-error/main.tex)

   [1 Model and statement](F01.pdf#page=25) · [2 A far family with hidden markers](F01.pdf#page=26) · [3 A test of the full view](F01.pdf#page=26) · [4 Matching construction and range](F01.pdf#page=27)

- [A variational formula and certified linear programs for optimal finite-sample zero-knowledge error](papers/variational-formula/main.pdf) · [TeX](papers/variational-formula/main.tex)

   [1 Scope and notation](F01.pdf#page=29) · [2 The game](F01.pdf#page=30) · [3 Lower bound from a hidden finite population](F01.pdf#page=31) · [4 Upper bound by a privately chosen table](F01.pdf#page=32) · [5 Certified finite linear programs](F01.pdf#page=34)

- [Optimal simulation error for statistical zero knowledge in distribution farness verification](papers/simulation-exponents/main.pdf) · [TeX](papers/simulation-exponents/main.tex)

   [1 Experiment and statements](F01.pdf#page=36) · [2 Converse by monotonicity of the simulator's score](F01.pdf#page=37) · [3 Attaining the bound to relative error tending to zero](F01.pdf#page=38) · [4 Joint exponents](F01.pdf#page=40)

- [Polynomial communication for private verification of distribution farness with entangled soundness](papers/polynomial-table/main.pdf) · [TeX](papers/polynomial-table/main.tex)

   [1 Statement and conventions](F01.pdf#page=42) · [2 Samples and a masked comparison](F01.pdf#page=42) · [3 An encoding of a secret threshold](F01.pdf#page=43) · [4 Messages and honest simulation](F01.pdf#page=44) · [5 Soundness with entangled provers](F01.pdf#page=45) · [6 Resources and scope](F01.pdf#page=47)

- [Commuting-operator soundness and a separation for two-exchange farness verification](papers/commuting-soundness/main.pdf) · [TeX](papers/commuting-soundness/main.tex)

   [1 The boundary of soundness for the polynomial protocol](F01.pdf#page=49)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`quantum`](repro/quantum/) · [Saved output](repro/receipts/quantum/)
- [`layers`](repro/layers/) · [Saved output](repro/receipts/layers/)
- [`weights`](repro/weights/) · [Saved output](repro/receipts/weights/)

## Scope

Candidate answer to Open Problem 4 on page 22 of arXiv:2611.26951v1. The ECCC numbering differs. Honest-verifier simulation includes all coins and samples. Malicious deviations are a separate question, numbered 2 in that version. The constants need not be uniform as the thresholds approach each other.
