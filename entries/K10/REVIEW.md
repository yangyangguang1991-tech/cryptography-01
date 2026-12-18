# K10 / Mathematical review

The 512 deterministic binary maps of a three-letter source

[Statement](K10.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Transporting the tables requires separate permutations of inputs and output complements. The 22 integer representatives generate 512 distinct tables. Each resulting channel is normalized column by column.

There are $`2^9=512`$ Boolean tables. The 36 transformations need not act freely. Count distinct images of each representative, then check disjoint coverage. For each channel, stochastic column sums and independence of every output slice are separate identities. This leaves stochastic rules undecided.

Different deterministic rules use different channels. Convex combinations do not automatically supply the stochastic result.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [104 · Two copies of the three-letter source under every deterministic binary map](papers/paired-channels/main.pdf)

[TeX source](papers/paired-channels/main.tex)

[Lines 61 to 116](papers/paired-channels/main.tex#L61-L116)  
The two cyclic translations, swap and bit complement act by 36 symmetries. Stabilizers explain why orbit sizes vary. The integer column sums give stochastic channels on 49 input labels. The zero residual test remains defined at empty rows. The largest denominator of a target grid is nine, giving ten outputs.

[Lines 169 to 171](papers/paired-channels/main.tex#L169-L171)  
The product extension uses independent coordinates and separate final acceptance. Randomizing over two-copy rules would require a joint choice of the erasing channel.

Further derivation in this text  
[Line 171](papers/paired-channels/main.tex#L171)

## Boundary of the claim

The calculation permits those deterministic two-copy maps. Taking convex combinations of rules with different channels need not give one channel for every stochastic rule.

## Scope of the verification

The cyclic, exchange and complement symmetries expand 22 recorded representatives to 512 rules. Each representative may require its own processing channel.

## Model and boundary checks

The source is the relabelled and transposed specialization at parameter four of Example 3 of Gisin and Wolf. The 512 maps are deterministic. Random local rules and protocols that allow rejection would require separate arguments.

## Additional checks

Independent three-cycles on each coordinate, the copy swap and complementation give 36 actions. The 22 orbit sizes sum to 512. Integer row identities include empty rows. The singleton construction uses reciprocal off-diagonal products equal to four.

The verifier reads the same source as the [paired channels manuscript](papers/paired-channels/main.tex). Its [local input](repro/paired/main.tex) includes the same 22 certificate records.

An independent orbit count follows from Burnside's lemma. A complemented permutation fixes no binary word because nine positions force an odd cycle. Among the ordinary translations on the three-by-three grid, the identity fixes 512 words and the eight nonidentity translations each have three cycles and fix eight words. A translated swap sends (x, y) to (y + a, x + b) modulo three. If a + b vanishes, it has three fixed cells and three transpositions. Each of these three operations fixes 64 words. Otherwise its square is a nonzero translation, so the cycles have lengths three or six. Its cube is an involution with three fixed points, forcing one cycle of each length. Each of those six operations fixes four words. The average is (512 + 8 times 8 + 3 times 64 + 6 times 4)/36 = 22. This confirms the number of representatives independently of the channel feasibility calculation.

### [paired-channels](papers/paired-channels/main.tex)

At the least feasible singleton threshold a positive row is tight. A zero row has slack from a negative column, and a negative row remains feasible locally. The pair-product equality converts tightness to enough capacity for every reversed negative row separately.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C081 | paired | Routine | Pass | [Replay](repro/receipts/paired/check.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
