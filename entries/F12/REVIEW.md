# F12 / Mathematical review

Constant-round protocols for arbitrary tolerance and error

[Statement](F12.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

Fix the observed prover before simulation. Swapping full-support input laws and observed roles preserves the local input but changes who receives a binding challenge. Finite port samples alone cannot identify the role perfectly.

Write $`h=e-a`$. The condition $`h\le1-a`$ ensures that the linear part of a bounded-variable tail estimate does not dominate the variance scale used here. At $`e=1`$ the claimed sample order becomes $`\log(1/\delta)/(1-a)`$. A two-letter witness is necessary for the lower bound.

Some pair witnesses a bad record. Random sampling has a detection probability, and independent repetitions are required to bound missed detections.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [061 · Five-Round Honest-Verifier Statistical Zero Knowledge for General Tolerant Farness Verification](papers/five-rounds/main.pdf)

[TeX source](papers/five-rounds/main.tex)

[Lines 73 to 171](papers/five-rounds/main.tex#L73-L171)  
The ceiling in the decision corresponds exactly to a strict lower-tail event. A joint guess may depend on the entire batch, but conditional on that batch the hidden bits are independent.

[Lines 173 to 229](papers/five-rounds/main.tex#L173-L229)  
One conflicting opening fixes a full challenge vector. Compare postcommitments only at the same label string. Extract the earlier values over all contexts before invoking the label bound.

[Lines 231 to 314](papers/five-rounds/main.tex#L231-L314)  
The nonbit filter vanishes off the binary subfield. Two visible evaluations determine the slope translation and the full output polynomial is fixed using its constant term.

[Lines 316 to 407](papers/five-rounds/main.tex#L316-L407)  
All passing pairs imply one consistent virtual computation. The independent queries act on fixed extracted data.

[Lines 409 to 488](papers/five-rounds/main.tex#L409-L488)  
Uniform replies and forced opening pads preserve the joint view conditional on a successful true guess. The relay does disclose information to the provers.

## [011 · General Tolerant Farness Verification with Both Verifier and Prover Privacy](papers/both-privacy/main.pdf)

[TeX source](papers/both-privacy/main.tex)

[Lines 73 to 135](papers/both-privacy/main.tex#L73-L135)  
Replacing the preparation leaves the base decision and binding lemmas in force. Tiny masses and rank rounding together lose at most one eighth of the gap.

[Lines 137 to 246](papers/both-privacy/main.tex#L137-L246)  
The opposite orientations use distinct pads and the same verifier bit. The affine sharing simulation preserves one evaluation by an invertible translation. The other prover's private coin string stays uniform even given the observed shared tape.

[Lines 249 to 354](papers/both-privacy/main.tex#L249-L354)  
Enumerate contexts before revealing the actual labels. Preinput masks must be common across contexts. End relaying before binding. If binding holds and every extracted guess fails the threshold, each repetition has a rejecting pair in its fixed records. Each independent check finds a rejecting pair with probability at least $`1/16`$. The probability that all $`R`$ checks pass is at most $`(15/16)^R`$.

[Lines 356 to 436](papers/both-privacy/main.tex#L356-L436)  
Keep the observed parties' coins and all unused samples. A dummy zero guess can be reconciled with any output via the independent field masks.

[Lines 438 to 521](papers/both-privacy/main.tex#L438-L521)  
The variance-sensitive Bernstein and Chernoff bounds agree in order with the relative entropy converse, including disjointness.

## [067 · One-Round Statistical Zero Knowledge for Farness of Flat Distributions](papers/flat-inputs/main.pdf)

[TeX source](papers/flat-inputs/main.tex)

[Lines 83 to 219](papers/flat-inputs/main.tex#L83-L219)  
Flat supports make the overlap of tensor powers an exact power. Index masking is a bijection. The grid inflation raised to the tuple length stays below two, including ties and zero likelihoods.

[Lines 221 to 319](papers/flat-inputs/main.tex#L221-L319)  
Conditional on both lists and all private coins the simulator substitutes the true source bits for the honest guesses. The first disclosure uses a fresh uniform vector. Its partner is then determined by the XOR constraint.

[Lines 321 to 424](papers/flat-inputs/main.tex#L321-L424)  
The best centralized guess for the full bit vector factors by maximization on a product. For general equality testing use affinity and a small dyadic floor on tensor likelihoods.

[Lines 426 to 572](papers/flat-inputs/main.tex#L426-L572)  
Flatness establishes the starting squared gap. XOR raises distance to a power. The intervening tensor product separates the promises. The relay allows exact likelihoods but discloses membership bits to the second prover.

## Boundary of the claim

The dependence on a narrowing threshold gap must be retained. The one-round fixed-error result has different quantifiers. No uniform communication optimum is inferred. Individual simulation is for a specified role. A common simulator is given the role explicitly.

## Scope of the verification

On symmetric binary inputs the per-draw comparison is invariant under adaptive source choice. The full privacy conclusions require the complete construction. Individual privacy is given for each specified role. An unlabelled common simulator is outside this claim.

## Model and boundary checks

Use divergence in the far-to-near direction. At the disjoint endpoint the near law still has full support. For simulations without explicit roles, public origin labels and sample names have to be generated jointly.

## Additional checks

The threshold in failure coordinates leaves a gap of at least one eighth of the distance separation. The per-trial failure variance is bounded by a multiple of one minus the near threshold. The two-point lower bound has a nonempty far side only for alphabets of size at least two.

### [five-rounds](papers/five-rounds/main.tex)

All ten pairs must check local shares and consistent broadcasts to force the same quadratic reconstruction. Four bits reduced modulo ten give every pair probability at least one sixteenth. The extraction argument fixes the relevant views before the final disclosure.

### [both-privacy](papers/both-privacy/main.tex)

The XOR mask is fresh for each label context. In failure coordinates Bernstein applies above the honest far mean and the lower binomial tail applies below the near mean. The inequality between the gap and twice the baseline failure parameter holds also at the disjoint endpoint.

### [flat-inputs](papers/flat-inputs/main.tex)

Drawing from both ports doubles the selected slot count. Flatness gives the initial exact tensor-overlap formula. The XOR identity holds for arbitrary component laws. Extending the complete protocol to unrestricted distributions would require another reduction.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C035 | origin-proof | Routine | Pass | [Replay](repro/receipts/origin-proof/verify-farness-bgw.py.txt) |
| C036 | origin-proof | Routine | Pass | [Replay](repro/receipts/origin-proof/verify-flat-polarization.py.txt) |
| C037 | origin-proof | Routine | Pass | [Replay](repro/receipts/origin-proof/verify-flat-psm-independent.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Finite scope check

Run `python -I -B proofs/scope.py` in this entry folder. The [calculation](proofs/scope.py) uses only the Python standard library. Compare its output with the [reference values](proofs/scope.json). This check illustrates a condition in the argument. The claim and proof are in the local papers.
