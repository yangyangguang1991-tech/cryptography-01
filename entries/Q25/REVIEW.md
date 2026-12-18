# Q25 / Mathematical review

A partial-transpose criterion for assisted Bell guessing

[Statement](Q25.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The probability of a successful trigger divided by the trigger probability is $`(10/1764)/(19/1764)=10/19`$. The cut for source separability is $`RA:FB`$. A complete decision rule also specifies what happens without a trigger.

The rank-two test must apply to the partial transpose of each joint helper effect. Taking the maximum negative part over all outcomes then gives zero, and separability permits Schmidt number one after partial transposition. A single successful heralded branch leaves the unconditional average undetermined.

The optimized quantity is weighted excess. A conditional probability must retain its trigger probability when converted to unconditional success.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [110 · Partial transpose and Schmidt-rank-two tests for Bell guessing](papers/partial-transpose/main.pdf)

[TeX source](papers/partial-transpose/main.tex)

[Lines 67 to 116](papers/partial-transpose/main.tex#L67-L116)  
An antisymmetric reference vector has Schmidt rank two. Contracting it against a rank r source gives rank at most twice r. Summation over the entire target basis gives the factor d minus one.

[Lines 120 to 186](papers/partial-transpose/main.tex#L120-L186)  
The flipped-report argument uses the smallest transition probability for an incorrect pair. The heralded excess is weighted by the success of the filter.

[Lines 190 to 235](papers/partial-transpose/main.tex#L190-L235)  
The diagonal terms 18 and 20 with the negative interference yield a herald rate of 19 over 1764 and joint success 10 over 1764.

[Lines 237 to 256](papers/partial-transpose/main.tex#L237-L256)  
Grouping reports needs a common source cut and distinct references.

## Boundary of the claim

The score $`10/19`$ in the postselected example is conditional. The herald probability and a rule on failure would be needed for an unconditional comparison.

## Scope of the verification

The helper test applies outcome by outcome to the partial transpose. The largest negative part is taken after the rank-two comparison.

## Model and boundary checks

A rank restriction must be tested on a joint effect. Two effects passing separately can give the joint value $`-1/882`$. The conditional success $`10/19`$ divides by the trigger probability and cannot be used as the unconditional value.

## Additional checks

Move the transpose on the specified subsystem after decomposing into product summands. The interference test involves rank at most two there. The heralded value cannot be substituted for an average including failure.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C201 | ppt | Routine | Pass | [Replay](repro/receipts/ppt/check.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
