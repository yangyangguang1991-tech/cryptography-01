# CRY-01-Q27 · Design measurements and balanced bits

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Construction**

Given a fair sign conditional on each key, suppose both receivers obtain only the classical outcome of a weighted rank-one projective two-design measured before disclosure. Then the joint guessing value for balanced reflection bits is at most $`1/2+1/(2\sqrt{d+1})`$. For one balanced bit a finite weighted measurement attains equality in every even dimension.

## Scope

This is a finite weighted construction for a single prescribed bit. It does not establish existence of symmetric informationally complete measurements in general dimensions.

## Relation to prior work

The guessing objective follows Botteron et al. We apply the weighted projective two-design identity discussed by Scott. Our measurement precedes the key, and the equality statement concerns one balanced bit. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](Q27.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](Q27.pdf) with 2 pages. The [first technical paper](Q27.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Design measurements and balanced bits*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-Q27](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/Q27), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
