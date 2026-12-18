# CRY-01-K19 · Evidence and page map

The [reading copy](K19.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](K19.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–8](K19.pdf#page=3) | [001 · An exponential obstruction to absolute covariance bounds for the four-letter source](papers/absolute-covariance/main.pdf) | [TeX](papers/absolute-covariance/main.tex) |
| [9–16](K19.pdf#page=9) | [032 · A partial-transpose proof of covariance domination for all powers of a four-letter source](papers/covariance/main.pdf) | [TeX](papers/covariance/main.tex) |
| [17–21](K19.pdf#page=17) | [093 · A logarithmic inequality at one site and its limits for the four-letter source](papers/logarithmic-test/main.pdf) | [TeX](papers/logarithmic-test/main.tex) |
| [22–25](K19.pdf#page=22) | [090 · A Lipschitz bound for all tensor powers of the four-letter source](papers/lipschitz/main.pdf) | [TeX](papers/lipschitz/main.tex) |
| [26–30](K19.pdf#page=26) | [075 · A sharp tensor remainder and a harmonic test for the four-letter source](papers/harmonic-remainder/main.pdf) | [TeX](papers/harmonic-remainder/main.tex) |

## Optimal constants for comparing posterior covariances

[Statement and model](K19.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [An exponential obstruction to absolute covariance bounds for the four-letter source](papers/absolute-covariance/main.pdf) · [Source](papers/absolute-covariance/main.tex)

   [1 Records and statement](K19.pdf#page=3) · [2 Single-site facts](K19.pdf#page=4) · [3 Two frequencies on a block](K19.pdf#page=4) · [4 Choosing the frequencies uniformly in the reveal probabilities](K19.pdf#page=5) · [5 A single rule for both refinements and the full observation](K19.pdf#page=6)

2. [A partial-transpose proof of covariance domination for all powers of a four-letter source](papers/covariance/main.pdf) · [Source](papers/covariance/main.tex)

   [1 Setup and result](K19.pdf#page=9) · [2 The local calculation](K19.pdf#page=10) · [3 Proof for arbitrary powers](K19.pdf#page=11) · [4 A sum of squares for the raw labels](K19.pdf#page=12) · [5 Noise on the light signs](K19.pdf#page=13) · [6 An application to the shortest class-parity suffix](K19.pdf#page=14)

3. [A logarithmic inequality at one site and its limits for the four-letter source](papers/logarithmic-test/main.pdf) · [Source](papers/logarithmic-test/main.tex)

   [1 Model and test](K19.pdf#page=17) · [2 Proof of the logarithmic inequality](K19.pdf#page=17) · [3 Positive products and a failed tensorization](K19.pdf#page=19) · [4 Every smaller positive exponent fails](K19.pdf#page=20)

4. [A Lipschitz bound for all tensor powers of the four-letter source](papers/lipschitz/main.pdf) · [Source](papers/lipschitz/main.tex)

   Contrasts in an observable record · Revealing one side at a time · Two trials

5. [A sharp tensor remainder and a harmonic test for the four-letter source](papers/harmonic-remainder/main.pdf) · [Source](papers/harmonic-remainder/main.tex)

   [1 The harmonic test](K19.pdf#page=26) · [2 A stronger matrix comparison](K19.pdf#page=27) · [3 Application to the harmonic test](K19.pdf#page=30)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`surrogate`](repro/surrogate/) · [Saved output](repro/receipts/surrogate/)
- [`global`](repro/global/) · [Saved output](repro/receipts/global/)
- [`manuscript-tests`](repro/manuscript-tests/) · [Saved output](repro/receipts/manuscript-tests/)

## Scope

The comparison has a fixed direction between the posterior statistics defined in the proof. Taking absolute values changes the functional and can incur an exponential loss.
