# H03 / Mathematical review

Hit counts and fractional covers of hidden sets

[Statement](H03.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The comparison with two singleton alternatives and the separate one with three use different families. The strict comparison uses simulator caps. The general fixed-error estimate counts the sum of both budgets.

The audit requires a small miss probability for each fixed set. It does not require a small probability of missing at least one set. Dividing expected zero counts by $`1-s`$ covers every set separately. Simulator calls and the replay of its query list both consume budget.

The budget is the minimum sum of caps at specified error. The separate strict comparison uses three singleton alternatives and counts simulator calls.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [121 · Audits with isolated holders and with one prover](papers/private-audits/main.pdf)

[TeX source](papers/private-audits/main.tex)

[Lines 83 to 91](papers/private-audits/main.tex#L83-L91)  
The null simulation plus fresh replay uses at most T+v calls. On paths without a mark on S, the list is a positive-instance list, yielding the expectation bound even at q=0.

[Lines 93 to 101](papers/private-audits/main.tex#L93-L101)  
The first reply differences are supported outside the passing union. The field-size choice counts exceptional challenges. The last holder sees no challenge, so fixing shared coins retains the two separate response functions.

[Lines 103 to 130](papers/private-audits/main.tex#L103-L130)  
The two support witnesses can be combined only for 2T below the transversal number. The all-zero split protocol assumes positive background and hidden timing.

## Boundary of the claim

The cap formula concerns a single informed prover. One prover knows the entire member and sees only ordered messages, with the calls and their timing private. For $`0<q<1`$ and $`\tau\ge2`$, the minimum simulator cap achieving some worst-case null acceptance strictly below one is $`\lceil\tau/2\rceil`$. At $`\tau=1`$ it is zero. For two singleton alternatives with $`q=1/2`$, simulator cap one forces worst-case null acceptance at least $`1/2`$. Splitting the simulator law according to its query and applying weighted Cauchy--Schwarz yields this bound in the supporting paper. For a separate comparison, take three singleton alternatives at background probability one half. Strict soundness requires a simulator cap of two calls in the informed model. Isolation allows a simulator cap of one with worst null acceptance eleven twelfths. The budget is the minimum sum of caps at specified error. The separate strict comparison uses three singleton alternatives and counts simulator calls.

## Model and boundary checks

Weight the simulator's all-ones paths separately by the queried port. Their square-root overlap is at least the square root of the background probability. The null lower bound uses the common simulator and perfect completeness for both alternatives.

## Additional checks

For one informed prover the cap guarantees some error strictly below one. With two singleton alternatives, $`q=1/2`$ and simulator cap one, weighted Cauchy–Schwarz gives worst-case null acceptance at least $`1/2`$. Three isolated holders have a different information structure.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C062 | example | Routine | Pass | [Replay](repro/receipts/example/h03.py.txt) |
| S021 | [Program](proofs/masked.py) | Supplementary | Pass | [Replay](repro/receipts/S021-recalculation.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Exact example

Check the three component weights in the null-acceptance bound. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.
