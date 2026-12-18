# CRY-01-K16 · Exact decorrelation by an appended parity block

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Construction**

In the four-letter XOR source with $`x>1`$, fix prefix scores $`F,G`$ and append class parities. The minimum positive suffix length admitting erasure differs from the first length that passes the necessary test by at most a constant depending only on $`x`$. The test itself depends on $`F,G`$.

## Scope

The suffix changes the functions being binarized. Ignoring extra samples does not confer the same benefit.

## Relation to prior work

Renner and Wolf introduced the four-letter candidate. We work in the binarization framework of Khesin, Tung and Vedula. Appending a parity block changes the tested output and the required length. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](K16.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](K16.pdf) with 20 pages. The [first technical paper](K16.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Exact decorrelation by an appended parity block*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-K16](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/K16), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
