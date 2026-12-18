# CRY-01-F13 · Evidence and page map

The [reading copy](F13.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](F13.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–5](F13.pdf#page=3) | [130 · Compiling a bounded sampling verifier by private reference tables](papers/reference-tables/main.pdf) | [TeX](papers/reference-tables/main.tex) |
| [6–12](F13.pdf#page=6) | [011 · General Tolerant Farness Verification with Both Verifier and Prover Privacy](papers/both-privacy/main.pdf) | [TeX](papers/both-privacy/main.tex) |
| [13–19](F13.pdf#page=13) | [061 · Five-Round Honest-Verifier Statistical Zero Knowledge for General Tolerant Farness Verification](papers/five-rounds/main.pdf) | [TeX](papers/five-rounds/main.tex) |
| [20–26](F13.pdf#page=20) | [067 · One-Round Statistical Zero Knowledge for Farness of Flat Distributions](papers/flat-inputs/main.pdf) | [TeX](papers/flat-inputs/main.tex) |

## A general transformation for malicious-verifier perfect zero knowledge

[Statement and model](F13.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

Use the reference-table paper for the bounded verifier, including the model of independent provers, finite precision and simulation. Other papers give distribution-specific protocols.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Compiling a bounded sampling verifier by private reference tables](papers/reference-tables/main.pdf) · [Source](papers/reference-tables/main.tex)

   [1 Promise and resources](F13.pdf#page=3) · [2 Reference table predicate](F13.pdf#page=3) · [3 Five virtual records](F13.pdf#page=4) · [4 Two real isolated provers](F13.pdf#page=4) · [5 Exact simulation under arbitrary scheduling](F13.pdf#page=5)

2. [General Tolerant Farness Verification with Both Verifier and Prover Privacy](papers/both-privacy/main.pdf) · [Source](papers/both-privacy/main.tex)

   [1 Statement and dependence on the base proof](F13.pdf#page=6) · [2 Small-alphabet quantization and masked comparison](F13.pdf#page=7) · [3 Private preprocessing using the existing three parties](F13.pdf#page=7) · [4 The complete message schedule](F13.pdf#page=8) · [5 Correctness and soundness](F13.pdf#page=9) · [6 Full-view simulation for Arthur](F13.pdf#page=10) · [7 Perfect HIPO simulation](F13.pdf#page=10) · [8 Resources and audit boundaries](F13.pdf#page=11) · [9 Sharp sample dependence up to universal factors](F13.pdf#page=11)

3. [Five-Round Honest-Verifier Statistical Zero Knowledge for General Tolerant Farness Verification](papers/five-rounds/main.pdf) · [Source](papers/five-rounds/main.tex)

   [1 Statement and model](F13.pdf#page=13) · [2 Source guessing with arbitrary joint strategies](F13.pdf#page=14) · [3 A finite-context commitment lemma](F13.pdf#page=14) · [4 The virtual computation and its complete privacy proof](F13.pdf#page=15) · [5 Five-round protocol](F13.pdf#page=16) · [6 Correctness and soundness](F13.pdf#page=17) · [7 Full-view statistical zero knowledge](F13.pdf#page=18) · [8 Resources, scope, and audit evidence](F13.pdf#page=18)

4. [One-Round Statistical Zero Knowledge for Farness of Flat Distributions](papers/flat-inputs/main.pdf) · [Source](papers/flat-inputs/main.tex)

   [1 Problem and precise scope](F13.pdf#page=20) · [2 Three elementary ingredients](F13.pdf#page=21) · [3 The one-round protocol](F13.pdf#page=22) · [4 Security and resource proofs](F13.pdf#page=22) · [5 One-round tolerant flat farness and non-flat equality testing](F13.pdf#page=23) · [6 A tolerant extension with efficient two-round simulation](F13.pdf#page=24) · [7 Audit, reproducibility, and remaining scope](F13.pdf#page=26)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`tables`](repro/tables/) · [Saved output](repro/receipts/tables/)
- [`origin-proof`](repro/origin-proof/) · [Saved output](repro/receipts/origin-proof/)

## Scope

The finite bounds must be effective. Exact simulation means zero statistical distance. The compilation permits increased sample, communication and computational costs. The first opening of each pair has a uniform masked vector. The partner is then fixed by the XOR constraint. Both masks need not remain independent.
