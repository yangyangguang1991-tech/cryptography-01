# CRY-01-F15 · Cheating beyond entanglement and hidden positions

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Limitation**

For each target error choose a finite verifier budget, then hold it fixed over alphabet sizes. Sampling precedes the questions. At each size $`2N`$ one full-view simulator must work on every far input using $`o(\sqrt N)`$ samples. For fixed thresholds $`0\le a<e\le1`$, the one-round region for arbitrarily small constant errors against pooled or nonsignalling answers is $`a<e^2`$. The construction has fixed sample budgets independent of alphabet size. For $`a\ge e^2`$, fixed verifier budget and one simulator using $`o(\sqrt N)`$ samples on alphabets of size $`2N`$, the completeness and nonsignalling soundness probabilities satisfy $`c-s\le5\sqrt{13\eta}+o(1)`$ at uniform full-view error $`\eta`$. A time-ordered nonsignalling response also defeats one specified staged test.

## Scope

These are distinct adversarial models. The sparse-support bound permits hidden positions and extra draws for a fixed verifier budget. It gives no corresponding impossibility for ordinary classical or entangled cheaters, or for arbitrary growth of the verifier budget with the domain. The exhibited response is specific to its original protocol.

## Relation to prior work

Canonne et al. formulate the distribution farness problem. The result here depends on the adversarial model. In particular, a nonsignalling strategy need not have a quantum realization. Goldreich, Herman and Rothblum consider a different access model with a single prover. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](F15.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](F15.pdf) with 51 pages. The [first technical paper](F15.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Cheating beyond entanglement and hidden positions*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-F15](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/F15), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
