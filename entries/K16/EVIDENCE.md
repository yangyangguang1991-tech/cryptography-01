# CRY-01-K16 · Evidence and page map

The [reading copy](K16.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](K16.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–7](K16.pdf#page=2) | [014 · Exact erasure by a class parity in the four-letter source](papers/class-parity/main.pdf) | [TeX](papers/class-parity/main.tex) |
| [8–15](K16.pdf#page=8) | [032 · A partial-transpose proof of covariance domination for all powers of a four-letter source](papers/covariance/main.pdf) | [TeX](papers/covariance/main.tex) |
| [16–20](K16.pdf#page=16) | [075 · A sharp tensor remainder and a harmonic test for the four-letter source](papers/harmonic-remainder/main.pdf) | [TeX](papers/harmonic-remainder/main.tex) |

## Exact decorrelation by an appended parity block

[Statement and model](K16.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Exact erasure by a class parity in the four-letter source](papers/class-parity/main.pdf) · [Source](papers/class-parity/main.tex)

   [1 Model](K16.pdf#page=2) · [2 A direct uniform construction](K16.pdf#page=2) · [3 How many suffix letters are needed?](K16.pdf#page=3) · [4 One bit for the exponential obstruction](K16.pdf#page=5) · [5 Reducing the search over groups](K16.pdf#page=6)

2. [A partial-transpose proof of covariance domination for all powers of a four-letter source](papers/covariance/main.pdf) · [Source](papers/covariance/main.tex)

   [1 Setup and result](K16.pdf#page=8) · [2 The local calculation](K16.pdf#page=9) · [3 Proof for arbitrary powers](K16.pdf#page=10) · [4 A sum of squares for the raw labels](K16.pdf#page=11) · [5 Noise on the light signs](K16.pdf#page=12) · [6 An application to the shortest class-parity suffix](K16.pdf#page=13)

3. [A sharp tensor remainder and a harmonic test for the four-letter source](papers/harmonic-remainder/main.pdf) · [Source](papers/harmonic-remainder/main.tex)

   [1 The harmonic test](K16.pdf#page=16) · [2 A stronger matrix comparison](K16.pdf#page=17) · [3 Application to the harmonic test](K16.pdf#page=20)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`raw`](repro/raw/) · [Saved output](repro/receipts/raw/)
- [`global`](repro/global/) · [Saved output](repro/receipts/global/)

## Scope

The suffix changes the functions being binarized. Ignoring extra samples does not confer the same benefit.
