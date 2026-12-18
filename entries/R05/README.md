# CRY-01-R05 · Minimum size of a positive-rate witness at high noise

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Bounds**

For the uniform fourteen-cell critical source consider a witness with disjoint deterministic lists on one side and nonnegative filters on the other. We exclude such witnesses at one and two copies, and at arbitrary length when the two lists on the specified side contain at most five words in total.

## Scope

Both deterministic sides of a prospective witness must use at least six words and at least three copies under these exclusions. Neither a three-copy witness nor the same five-word exclusion for every weighted presentation follows. The case enumeration is included with its orbit data and verification code.

## Relation to prior work

Renner and Wolf introduced the four-letter example. We use the positivity framework of Gohari, Günlü and Kramer in the four-letter setting studied by Pauwels, Gisin and Renner. Exclusion of bounded supports leaves larger supports to be analyzed. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](R05.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](R05.pdf) with 8 pages. The [first technical paper](R05.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Minimum size of a positive-rate witness at high noise*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-R05](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/R05), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
