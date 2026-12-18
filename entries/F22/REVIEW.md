# F22 / Mathematical review

Additional communication in two-stage farness verification

[Statement](F22.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The comparison uses two stages with fixed sample parameters. The cost of the intermediate table can be exponential in the sample count. The PDF links give the two related arguments.

The comparison cost grows with the alphabet size. The second-stage table contributes another $`2(2^m+1)t`$ bits, constant only for fixed protocol parameters. The verifier simulator conditions on the comparison result. The two local simulators use different masking equations.

Repetitions use the same target mask with fresh internal coins. The fresh table follows a fixed first response. The comparison of buckets is strict.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [169 · Statistical zero knowledge for farness by a hidden subset test](papers/two-stage/main.pdf)

[TeX source](papers/two-stage/main.tex)

[Lines 72 to 129](papers/two-stage/main.tex#L72-L129)  
For each nonzero answer character the two frequencies must match and sum over coordinates to that character. The support lies in the winning set. Normalizing second effects on their first-effect supports preserves commutation and the conditional probabilities.

[Lines 132 to 177](papers/two-stage/main.tex#L132-L177)  
The elementary comparison uses four independently recoverable masks. Fix the sample tuple and first replies before applying the posterior mode bound. Coupling the rounded comparisons loses at most twice the grid precision per guess.

[Lines 179 to 190](papers/two-stage/main.tex#L179-L190)  
Conditional on the entire tape the second answer pair is uniform on passing pairs on the good event. Repeated shorter comparisons must share the target mask.

## [024 · Linear private simultaneous comparison with perfect transcript privacy](papers/comparison/main.pdf)

[TeX source](papers/comparison/main.tex)

[Lines 72 to 108](papers/comparison/main.tex#L72-L108)  
The appended unequal bits handle a tie. Each unequal half hashes to equality with probability reciprocal to D. Substitution gives the same flip probability in both directions. Condition on height data and invert the four fresh masks at each gate, parent first. Only one true-path node per height is needed.

[Lines 110 to 135](papers/comparison/main.tex#L110-L135)  
Prior to the first mismatch use the local gamma bit. After it use the new lag coefficient. Independent pads hide one side. A wrong leaf contributes half an error. The height costs form a summable series after normalization.

[Lines 137 to 148](papers/comparison/main.tex#L137-L148)  
The two suffix choices recover one input bit in either direction. Privacy at the all-ones second input also forces the tape entropy bound.

## [156 · Two exchanges for private verification of distribution farness](papers/staged-test/main.pdf)

[TeX source](papers/staged-test/main.tex)

[Lines 63 to 101](papers/staged-test/main.tex#L63-L101)  
For every nontrivial character at least one table coordinate has nonzero frequency. Parseval bounds the vector coefficients even with entanglement.

[Lines 103 to 147](papers/staged-test/main.tex#L103-L147)  
The geometric grid and tiny ties each lose at most half the resolution. The unique true prefix tag is randomly shifted and the remaining pads mask all other sums.

[Lines 149 to 177](papers/staged-test/main.tex#L149-L177)  
Revealing both split addresses for soundness leaves the conditional hidden-label law unchanged. The two pad lists have exactly one intersection. This provides a coupling for the full transcript including flags.

[Lines 178 to 195](papers/staged-test/main.tex#L178-L195)  
The second exchange has two questions and two replies of table length, explaining the exponential dependence on sample count.

Further derivation in this text  
[Lines 188 to 193](papers/staged-test/main.tex#L188-L193)

## [115 · Polynomial communication for private verification of distribution farness with entangled soundness](papers/polynomial-table/main.pdf)

[TeX source](papers/polynomial-table/main.tex)

[Lines 64 to 108](papers/polynomial-table/main.tex#L64-L108)  
Each independent origin is drawn fairly. A coordinatewise mode maximizes the upper-tail event. The loss from tied bins splits between tiny and positive probabilities. Exactly one genuine key collision exists before the uniform shift, and the comparison pad hides its outcome.

[Lines 110 to 146](papers/polynomial-table/main.tex#L110-L146)  
The commutator reads exactly the score coordinate. The masked prefix determines all interior masks. A missing position leaves one independent pad.

[Lines 148 to 171](papers/polynomial-table/main.tex#L148-L171)  
First key replies are uniform. On the second side the unused key is independent even given the tape, and each hash is surjective.

[Lines 174 to 229](papers/polynomial-table/main.tex#L174-L229)  
Normalize on the support before using Parseval. The systematic prefix identifies a unique frequency and the first nonzero coordinate yields independent fresh tail bits.

[Lines 231 to 252](papers/polynomial-table/main.tex#L231-L252)  
A path coefficient may be negative. Replacing its complement by uniform masks bounds the total negative mass by the reciprocal token count times the path count.

## Boundary of the claim

The comparison is accompanied by a table whose length is exponential in the fixed sample count. The argument uses two stages. It does not give the same overhead for a single simultaneous exchange. Individual simulation is for a specified role. A common simulator is given the role explicitly.

## Model and boundary checks

Compare bucket numbers strictly. Repeated encodings of a coordinate share a target mask but use fresh encoding coins. Commit to the first answers before exposing the next table. The table overhead is constant only in a fixed sample regime.

## Additional checks

The second stage uses conditional independence of the hidden set after the first stage. The table has exponentially many labels in the budget. Individual privacy is given for each specified role. An unlabelled common simulator is outside this claim.

### [two-stage](papers/two-stage/main.tex)

Sending the two lists of sample names is charged explicitly. The comparison cost is linear in the bit length of the rounded index and the number of comparison contexts can be exponential in the sample count. The result fixes that count before taking the alphabet limit.

### [comparison](papers/comparison/main.tex)

For branching parameter D, the collision equation is (1-delta)/D + (1-1/D)/(2D squared) = delta. Fresh pivots give the triangular conditional distribution. Prefix conditioning is needed in the entropy lower bound.

### [staged-test](papers/staged-test/main.tex)

In the character expansion a nonzero answer frequency requires a nonempty matched support. Parseval is applied to the product of the selected response operators in the commuting model. Independent stages do not justify adding arbitrary side information.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C025 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/polynomial-table.cjs.txt) |
| C040 | manuscript-tests | Routine | Pass | [Replay](repro/receipts/manuscript-tests/staged-test.cjs.txt) |
| C049 | protocol | Routine | Pass | [Replay](repro/receipts/protocol/verify_protocol.py.txt) |
| C050 | protocol | Routine | Pass | [Replay](repro/receipts/protocol/verify_subset.py.txt) |
| C051 | comparison | Routine | Pass | [Replay](repro/receipts/comparison/compare.py.txt) |
| C052 | comparison | Routine | Pass | [Replay](repro/receipts/comparison/verify_comparison.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
