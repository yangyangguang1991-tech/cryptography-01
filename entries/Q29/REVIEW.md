# Q29 / Mathematical review

Two parity representations and bounded-degree Majorana products

[Statement](Q29.pdf) · [Proof guide](EVIDENCE.md) · [Reproduction](REPRODUCE.md)

## Critical step and boundary cases

The two embeddings preserve the ordered products needed for scoring. Inserting the auxiliary vertex for odd lengths corrects the commutation sign. The embeddings need not be inverse unitary operators.

In exchanging ordered Majorana monomials, each pair of distinct indices contributes a minus sign and a common index contributes none. The exponent is the product of the two weights minus the intersection size. The representation preserves these signs. A uniform advantage uses a further weight bound.

The short-row contribution must have positive prior mass. A uniform-ciphertext interpretation also requires per-key tracelessness.

[Botteron](https://arxiv.org/abs/2612.27196v1)'s Appendix A gives equivalent local reflection data for the two-source score. The calculation here treats the graph-dependent sign relations and the resulting weighted score.

[Article and hypotheses](article.pdf) · [Source](article.tex) · [Execution record](CHECKS.json)

These are editorial checks of the arguments. Source links identify proof steps. The manuscripts and their finite certificates contain the proofs. This review is neither a formal verification nor an external referee report.

## [108 · An exact parity representation of the Pauli guessing game and a constant gap for bounded-degree Majorana products](papers/parity-representation/main.pdf)

[TeX source](papers/parity-representation/main.tex)

[Lines 62 to 115](papers/parity-representation/main.tex#L62-L115)  
Left and right insertions have different phases. The reversed order of the parity factors supplies the cross sign. Tracelessness is needed when converting to uniform ciphertexts.

[Lines 117 to 157](papers/parity-representation/main.tex#L117-L157)  
In the all-equal basis blocks both single moments come from diagonal labels. The cross terms give the extra gain only with the indicated phase convention.

[Lines 159 to 203](papers/parity-representation/main.tex#L159-L203)  
Appending one common vertex to odd words corrects the intersection rule. Tensoring the sign matrix with the identity and applying Cauchy--Schwarz gives the incidence obstruction.

## [026 · Two complementary sources give a joint guessing probability of 17/32 for Clifford encryption](papers/complementary-labels/main.pdf)

[TeX source](papers/complementary-labels/main.tex)

[Lines 78 to 133](papers/complementary-labels/main.tex#L78-L133)  
Check the orthogonal three by three blocks and the two imaginary signs. The joint matrix has entry sum three for each fixed bit pair.

[Lines 135 to 185](papers/complementary-labels/main.tex#L135-L185)  
Different peripheral factors can be contracted separately despite the shared center. Orthogonality of the one-leaf perturbations kills all off-diagonal terms. Dropping the remaining positive projection gives the claimed gain.

[Lines 186 to 232](papers/complementary-labels/main.tex#L186-L232)  
The string reflections implement right multiplication. Complex conjugation on the entangled input and separate summands realize the identical-tuple convention.

## Boundary of the claim

Algebraic representation does not alone control the row weights. The advantage claim requires that additional bound and does not classify every Pauli ensemble.

## Scope of the verification

Two distinct indices contribute a sign on exchange. An index in the intersection does not. The parity of the count controls the commutation relation.

## Model and boundary checks

Padding odd words with one common vertex restores the required intersection parity. The reverse isometry must retain the sign from exchanging the controls. Tracelessness is imposed at each positive-weight key.

## Additional checks

The phase on exchanging two ordered monomials follows from the binary commutation form. A parity-register representation preserves that form, while the readout gain needs the separate row-weight bound and the encryption application needs traceless generators.

### Execution record

Each distinct calculation ran in a fresh working directory with assertions enabled. Shared calculations have one identifier across entries. The [local record](CHECKS.json) gives the arguments, times, program hashes and output hashes. For instructions and scope, see [Reproduction](REPRODUCE.md).

| ID | Suite | Mode | Result | Output |
| --- | --- | --- | --- | --- |
| C123 | basis | Routine | Pass | [Replay](repro/receipts/basis/verify.py.txt) |
| C124 | incidence | Routine | Pass | [Replay](repro/receipts/incidence/check.py.txt) |

The mathematical assessment is an AI-assisted editorial review. The computations verify their specified tasks. They do not confer external peer review, certify general analytic arguments or establish priority.
