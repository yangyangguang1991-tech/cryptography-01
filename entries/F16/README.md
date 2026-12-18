# CRY-01-F16 · Lower degree of the test does not imply fewer samples

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Independent rederivation**

As in Wästlund's coin-flipping example, the degree of a success polynomial can be strictly smaller than its minimum number of Bernoulli trials. In particular $`z^3+(1-z)^3`$ needs three trials although its ordinary degree is two.

## Scope

This rules out inferring trial count solely from the degree of the averaged transcript. The additional origin-guessing analysis concerns posterior-optimal answers under its own mask.

## Relation to prior work

The polynomial gives the probability of the complement of the event in Wästlund, Example 4.2. Equation (8) there gives the finite-string counting criterion. We reproduce this example and explicitly allow independent randomization, for which the admissible coefficients need only lie in the unit interval. The separation itself is prior work. The Bernoulli factory originates with Keane and O'Brien. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](F16.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](F16.pdf) with 67 pages. The [first technical paper](F16.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Lower degree of the test does not imply fewer samples*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-F16](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/F16), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
