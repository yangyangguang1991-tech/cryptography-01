# CRY-01-Q14 · Evidence and page map

The [reading copy](Q14.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](Q14.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–5](Q14.pdf#page=3) | [177 · Weighted moment optima and the exact scope of a square comparison](papers/weighted-squares/main.pdf) | [TeX](papers/weighted-squares/main.tex) |
| [6–9](Q14.pdf#page=6) | [056 · Finite-key and nonuniform bounds for anticommuting encodings by interpolation of moment certificates](papers/finite-priors/main.pdf) | [TeX](papers/finite-priors/main.tex) |
| [10–12](Q14.pdf#page=10) | [176 · Two-key compression and an exact weighted value for anticommuting receiver measurements](papers/weighted-pair/main.pdf) | [TeX](papers/weighted-pair/main.tex) |

## Nonuniform keys and collision parameters

[Statement and model](Q14.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

Use the weighted square paper for the first-level formula, its equality regime and collision-only optimization. Keep the prior interpolation bound distinct from the physical equality test.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Weighted moment optima and the exact scope of a square comparison](papers/weighted-squares/main.pdf) · [Source](papers/weighted-squares/main.tex)

   [1 The first moment matrix](Q14.pdf#page=3) · [2 Sharp operator criterion](Q14.pdf#page=4) · [3 The adverse prior at fixed collision probability](Q14.pdf#page=4) · [4 A conjugate pair giving a physical obstruction](Q14.pdf#page=5)

2. [Finite-key and nonuniform bounds for anticommuting encodings by interpolation of moment certificates](papers/finite-priors/main.pdf) · [Source](papers/finite-priors/main.tex)

   [1 Statement](Q14.pdf#page=6) · [2 An affine family of Gram matrices](Q14.pdf#page=6) · [3 Finite verification and mixtures](Q14.pdf#page=8)

3. [Two-key compression and an exact weighted value for anticommuting receiver measurements](papers/weighted-pair/main.pdf) · [Source](papers/weighted-pair/main.tex)

   A sufficient condition in the unrestricted model · Keys with central receiver observables

## Verification

[S039](proofs/flag.py) · Verify the conditional-state restriction in the classical flag example.

[S027](proofs/example.py) · A two-key example uses real Pauli matrices and prior weights three and four. The calculation evaluates the Born probabilities of both signs and compares the copied measurement output with constant guesses. This finite example tests the stated boundary and has no force beyond it.

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations. Add `--deep` to include the extended reconstructions.

- [`priors`](repro/priors/) · [Saved output](repro/receipts/priors/)
- [`orbit-upper`](repro/orbit-upper/) · [Saved output](repro/receipts/orbit-upper/)

## Scope

A shared collision probability does not give a classification of all physical values. Pairwise restrictions on the receiver measurements give a separate optimization. A moment upper bound requires an attaining strategy for equality. Failure of the criterion establishes a gap only in the relaxation. The classical-flag extension requires conditional fairness and the original ciphertext at each supported key, sign and flag.
