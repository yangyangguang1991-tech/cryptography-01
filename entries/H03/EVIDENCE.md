# CRY-01-H03 · Evidence and page map

The [reading copy](H03.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](H03.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–5](H03.pdf#page=2) | [121 · Audits with isolated holders and with one prover](papers/private-audits/main.pdf) | [TeX](papers/private-audits/main.tex) |

## Hit counts and fractional covers of hidden sets

[Statement and model](H03.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

The example computes an adaptive null audit on three singleton alternatives by exact backward induction, checks its binomial formula and compares it to the fractional hitting bounds.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Audits with isolated holders and with one prover](papers/private-audits/main.pdf) · [Source](papers/private-audits/main.tex)

   [1 Experiments](H03.pdf#page=2) · [2 Single prover and strict soundness](H03.pdf#page=3)

## Verification

[S021](proofs/masked.py) · For three isolated holders at background probability one half the program compares all three simulated view laws and optimizes over 128 deterministic response tables. This separate model has worst null acceptance $`11/12`$.

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`example`](repro/example/) · [Saved output](repro/receipts/example/)

## Scope

The cap formula concerns a single informed prover. One prover knows the entire member and sees only ordered messages, with the calls and their timing private. For $`0<q<1`$ and $`\tau\ge2`$, the minimum simulator cap achieving some worst-case null acceptance strictly below one is $`\lceil\tau/2\rceil`$. At $`\tau=1`$ it is zero. For two singleton alternatives with $`q=1/2`$, simulator cap one forces worst-case null acceptance at least $`1/2`$. Splitting the simulator law according to its query and applying weighted Cauchy--Schwarz yields this bound in the supporting paper. For a separate comparison, take three singleton alternatives at background probability one half. Strict soundness requires a simulator cap of two calls in the informed model. Isolation allows a simulator cap of one with worst null acceptance eleven twelfths. The budget is the minimum sum of caps at specified error. The separate strict comparison uses three singleton alternatives and counts simulator calls.
