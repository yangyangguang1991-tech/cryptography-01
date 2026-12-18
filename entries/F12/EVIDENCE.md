# CRY-01-F12 · Evidence and page map

The [reading copy](F12.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](F12.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–8](F12.pdf#page=2) | [061 · Five-Round Honest-Verifier Statistical Zero Knowledge for General Tolerant Farness Verification](papers/five-rounds/main.pdf) | [TeX](papers/five-rounds/main.tex) |
| [9–15](F12.pdf#page=9) | [011 · General Tolerant Farness Verification with Both Verifier and Prover Privacy](papers/both-privacy/main.pdf) | [TeX](papers/both-privacy/main.tex) |
| [16–22](F12.pdf#page=16) | [067 · One-Round Statistical Zero Knowledge for Farness of Flat Distributions](papers/flat-inputs/main.pdf) | [TeX](papers/flat-inputs/main.tex) |

## Constant-round protocols for arbitrary tolerance and error

[Statement and model](F12.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Five-Round Honest-Verifier Statistical Zero Knowledge for General Tolerant Farness Verification](papers/five-rounds/main.pdf) · [Source](papers/five-rounds/main.tex)

   [1 Statement and model](F12.pdf#page=2) · [2 Source guessing with arbitrary joint strategies](F12.pdf#page=3) · [3 A finite-context commitment lemma](F12.pdf#page=3) · [4 The virtual computation and its complete privacy proof](F12.pdf#page=4) · [5 Five-round protocol](F12.pdf#page=5) · [6 Correctness and soundness](F12.pdf#page=6) · [7 Full-view statistical zero knowledge](F12.pdf#page=7) · [8 Resources, scope, and audit evidence](F12.pdf#page=7)

2. [General Tolerant Farness Verification with Both Verifier and Prover Privacy](papers/both-privacy/main.pdf) · [Source](papers/both-privacy/main.tex)

   [1 Statement and dependence on the base proof](F12.pdf#page=9) · [2 Small-alphabet quantization and masked comparison](F12.pdf#page=10) · [3 Private preprocessing using the existing three parties](F12.pdf#page=10) · [4 The complete message schedule](F12.pdf#page=11) · [5 Correctness and soundness](F12.pdf#page=12) · [6 Full-view simulation for Arthur](F12.pdf#page=13) · [7 Perfect HIPO simulation](F12.pdf#page=13) · [8 Resources and audit boundaries](F12.pdf#page=14) · [9 Sharp sample dependence up to universal factors](F12.pdf#page=14)

3. [One-Round Statistical Zero Knowledge for Farness of Flat Distributions](papers/flat-inputs/main.pdf) · [Source](papers/flat-inputs/main.tex)

   [1 Problem and precise scope](F12.pdf#page=16) · [2 Three elementary ingredients](F12.pdf#page=17) · [3 The one-round protocol](F12.pdf#page=18) · [4 Security and resource proofs](F12.pdf#page=18) · [5 One-round tolerant flat farness and non-flat equality testing](F12.pdf#page=19) · [6 A tolerant extension with efficient two-round simulation](F12.pdf#page=20) · [7 Audit, reproducibility, and remaining scope](F12.pdf#page=22)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`origin-proof`](repro/origin-proof/) · [Saved output](repro/receipts/origin-proof/)

## Scope

The dependence on a narrowing threshold gap must be retained. The one-round fixed-error result has different quantifiers. No uniform communication optimum is inferred. Individual simulation is for a specified role. A common simulator is given the role explicitly.
