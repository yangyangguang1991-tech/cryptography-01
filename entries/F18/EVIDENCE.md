# CRY-01-F18 · Evidence and page map

The [reading copy](F18.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](F18.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–5](F18.pdf#page=2) | [105 · What single-test acceptance probabilities determine in classical parallel verification](papers/parallel-outcomes/main.pdf) | [TeX](papers/parallel-outcomes/main.tex) |

## Exponential advantage of joint answers and the critical window

[Statement and model](F18.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [What single-test acceptance probabilities determine in classical parallel verification](papers/parallel-outcomes/main.pdf) · [Source](papers/parallel-outcomes/main.tex)

   [1 Outcomes of independent private-coin tests](F18.pdf#page=2) · [2 A density threshold for joint success](F18.pdf#page=3) · [3 An independently checkable 160-test example](F18.pdf#page=4)

## Verification

[S028](proofs/example.py) · Enumerate ternary faces on the constrained coordinates for one to three disjoint equality pairs. Unconstrained coordinates contribute a factor of one to success. This finite example tests the stated boundary and has no force beyond it.

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`payoffs`](repro/payoffs/) · [Saved output](repro/receipts/payoffs/)

## Scope

Failure refers to missing a joint acceptance set. It does not mean the union of single-test rejections. Coordinatewise increasing rewards have a different product law. For $`m=6r`$ and $`\alpha=1/3`$, require equality within $`r`$ disjoint pairs. The correct size holds, yet the coordinated value is $`(7/9)^r`$ since a pair fails precisely on opposite forced signs.
