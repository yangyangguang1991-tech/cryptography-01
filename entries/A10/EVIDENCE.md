# CRY-01-A10 · Evidence and page map

The [reading copy](A10.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](A10.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–7](A10.pdf#page=3) | [029 · Constant fields and the weighted splitting probability in the conjectures of Bogdanov and Chen](papers/constant-fields/main.pdf) | [TeX](papers/constant-fields/main.tex) |

## The constant-field conjecture in the secret-sharing appendix

[Statement and model](A10.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

The example lifts every root through degree six in the series variable for all monic polynomials at three specified prime and degree pairs. The proof treats arbitrary series order.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Constant fields and the weighted splitting probability in the conjectures of Bogdanov and Chen](papers/constant-fields/main.pdf) · [Source](papers/constant-fields/main.tex)

   [1 Question and scope](A10.pdf#page=3) · [2 Two elementary local facts](A10.pdf#page=3) · [3 The constant-field theorem](A10.pdf#page=4) · [4 A uniform count of split translates](A10.pdf#page=5) · [5 From distinct roots to ordered arrangements](A10.pdf#page=6) · [6 Relation to earlier proofs](A10.pdf#page=6)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`example`](repro/example/) · [Saved output](repro/receipts/example/)

## Scope

This deduction uses Adams and Hyde, Proposition 6.1, and Micheli, Propositions 3.1 and 3.3. The weighted bound applies to sufficiently large primes at fixed degree. We claim no priority.

## Two conclusions

See the [constant-field theorem](papers/constant-fields/main.pdf#page=2) and the [conversion from distinct roots to ordered arrangements](papers/constant-fields/main.pdf#page=4). The [comparison](REVIEW.md#counting-the-ordered-arrangements) explains why earlier estimates suffice.
