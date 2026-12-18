# CRY-01-K08 · Eliminating private randomness across all blocklengths

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Reduction**

For any finite independent-copy source, vanishing intrinsic information after every deterministic bit pair at every blocklength is equivalent to the same property allowing independent local coins. The pair is fixed before the channel is chosen. A deterministic realization may increase the blocklength.

## Scope

The blocklength changes. The equivalence is consistent with strict separation at a given length.

## Relation to prior work

Renner and Wolf introduced the four-letter candidate. We use the all-length formulation motivated by Khesin, Tung and Vedula. The conversion between private randomization and deterministic outputs uses additional independent copies. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](K08.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](K08.pdf) with 4 pages. The [first technical paper](K08.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Eliminating private randomness across all blocklengths*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-K08](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/K08), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
