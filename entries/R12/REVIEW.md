# R12 / Mathematical review

A directed-cycle criterion for asymmetric flags

[Statement](R12.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

First check zero error cells on two-cycles before taking logarithms. The potential argument handles all cycles for the stated equivalence. Positive key from a violation is asserted for lengths two and three.

The common match flag forces identical fractions of every diagonal mass in each output slice. Multiply around a cycle within each slice, then sum by Hölder's inequality. A single partial diagonal is insufficient.

Rank-one separability follows from the cited twirl results. Classical intrinsic information and the short-cycle key implication are separate statements.

The separability equivalence follows also from [Tomar](https://www.mefyi.com/papers/ppt2-qutrit-twirls/), Lemmas 6.3 and 7.4, in coherence rank one. We give the specialization explicitly in the directed-cycles paper. Zero intrinsic information and positive key for short violations require the separate classical arguments.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [039 · Cycle products for a common match flag](papers/directed-cycles/main.pdf)

[TeX source](papers/directed-cycles/main.tex)

[Lines 95 to 115](papers/directed-cycles/main.tex#L95-L115)  
Shortest-path potentials have the required orientation. Cube-root phases remove the off-diagonal interference. The converse uses a rank-one diagonal projection in the quantum case and a fixed diagonal fraction in each degraded classical slice.

[Lines 117 to 122](papers/directed-cycles/main.tex#L117-L122)  
All two-cycles passing makes both products of a violating triple positive, with the reverse product larger than the matching mass. The two matched cosets have difference 2. Translation at the first match preserves the entire record.

[Lines 124 to 129](papers/directed-cycles/main.tex#L124-L129)  
Checked the ceiling in m, the one- and two-change terms and the remaining geometric bound. The four-cycle example is outside this proof.

## Boundary of the claim

On at most three symbols the short cycles exhaust simple cycles. On four cyclic labels take weights $`1,1/2,4,4`$ by displacement. All short tests pass and the forward four-cycle has product $`1/16`$. The longer-cycle positive-key question is left open. The equivalence uses one common matching flag and distinct ordered error flags. Other disclosures need a separate analysis.

## Model and boundary checks

Treat zero edges before taking ratios. Summing all rank-one slices with Hölder's inequality permits splitting the diagonal mass. The four-cycle obstruction alone excludes separability and zero intrinsic information, leaving distillability undecided.

## Additional checks

The criterion requires a common diagonal flag and an ordered flag on each error. Only the stated short violating cycles yield the positive-rate conclusion here.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C224 | cycles | Routine | Pass | [Replay](repro/receipts/cycles/verify-cycles.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Finite scope check

Run `python -I -B proofs/scope.py` in this entry folder. The [calculation](proofs/scope.py) uses only the Python standard library. Compare its output with the [reference values](proofs/scope.json). This check illustrates a condition in the argument. The claim and proof are in the local papers.
