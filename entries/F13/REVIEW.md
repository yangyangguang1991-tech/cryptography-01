# F13 / Mathematical review

A general transformation for malicious-verifier perfect zero knowledge

[Statement](F13.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The additional sample cap is per port. The simulator also reproduces the deviating verifier's actual queries. The finite-tree construction uses exact sampling and mass comparisons and gives no polynomial running-time guarantee.

A bounded number of rounds does not by itself give an effective finite strategy table. The construction needs the finite branching information and exact sampling access stated in the model. The first revealed vector in a pair is uniform given the preceding view. Complete the second vector by the prescribed XOR.

The first opening of each pair has a uniform masked vector. The partner is then fixed by the XOR constraint. Both masks need not remain independent.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [130 · Compiling a bounded sampling verifier by private reference tables](papers/reference-tables/main.pdf)

[TeX source](papers/reference-tables/main.tex)

[Lines 83 to 90](papers/reference-tables/main.tex#L83-L90)  
The smoothed empirical law loses at most sk/N in verifier value. The pointwise comparison with the product law is needed for two separate closeness tests.

[Lines 93 to 97](papers/reference-tables/main.tex#L93-L97)  
Each pair sees two random evaluations of a quadratic, and two evaluations plus the public constant determine the final sharing.

[Lines 100 to 104](papers/reference-tables/main.tex#L100-L104)  
The commitments must bind all simultaneous openings to a fixed record before the question. Conditioning on both early challenges would invalidate the uniform bound for one mask.

[Lines 106 to 109](papers/reference-tables/main.tex#L106-L109)  
Clarified the conditional law when the second commitment is delayed, including malformed queries, first openings and arbitrary scheduling. The fixed-distance ordinary test is Theorem 1.2 of Diakonikolas et al. The verifier needs effective finite bounds for the enumeration.

Further derivation in this text  
[Line 85](papers/reference-tables/main.tex#L85) · [Line 93](papers/reference-tables/main.tex#L93) · [Line 107](papers/reference-tables/main.tex#L107)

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

The finite bounds must be effective. Exact simulation means zero statistical distance. The compilation permits increased sample, communication and computational costs. The first opening of each pair has a uniform masked vector. The partner is then fixed by the XOR constraint. Both masks need not remain independent.

## Scope of the verification

Finite enumeration, effective approximation of the game values and exact local sampling are required for the bounded classical compilation. Delayed openings preserve the relevant joint distributions.

## Model and boundary checks

For a fixed secret, a quadratic with two uniform masks gives two uniform evaluations because the determinant is the product of the two nonzero points and their difference. Revealing the secret and the two evaluations fixes the polynomial. The first request identifies possible overlaps only.

## Additional checks

The simulator must sample the verifier tree effectively. Delayed openings fix only the shares seen so far. Exact reconstruction of a completed view also requires independent coins at each unexposed branch.

### [reference-tables](papers/reference-tables/main.tex)

A first completed opening reveals a fresh uniform share conditional on the public view. A second opening of the same pair fixes its complement. For each fixed secret the two evaluations at distinct nonzero points are jointly uniform. The secret and both evaluations uniquely determine the quadratic polynomial. The intersection condition is needed for interleaved opening requests.

### [both-privacy](papers/both-privacy/main.tex)

The XOR mask is fresh for each label context. In failure coordinates Bernstein applies above the honest far mean and the lower binomial tail applies below the near mean. The inequality between the gap and twice the baseline failure parameter holds also at the disjoint endpoint.

### [five-rounds](papers/five-rounds/main.tex)

All ten pairs must check local shares and consistent broadcasts to force the same quadratic reconstruction. Four bits reduced modulo ten give every pair probability at least one sixteenth. The extraction argument fixes the relevant views before the final disclosure.

### [flat-inputs](papers/flat-inputs/main.tex)

Drawing from both ports doubles the selected slot count. Flatness gives the initial exact tensor-overlap formula. The XOR identity holds for arbitrary component laws. Extending the complete protocol to unrestricted distributions would require another reduction.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C027 | tables | Routine | Pass | [Replay](repro/receipts/tables/circuit.py.txt) |
| C028 | tables | Routine | Pass | [Replay](repro/receipts/tables/reference.py.txt) |
| C035 | origin-proof | Routine | Pass | [Replay](repro/receipts/origin-proof/verify-farness-bgw.py.txt) |
| C036 | origin-proof | Routine | Pass | [Replay](repro/receipts/origin-proof/verify-flat-polarization.py.txt) |
| C037 | origin-proof | Routine | Pass | [Replay](repro/receipts/origin-proof/verify-flat-psm-independent.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.

## Exact example

Check quadratic sharing over the field of eight elements for all secrets and pairs of nonzero evaluation points. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.
