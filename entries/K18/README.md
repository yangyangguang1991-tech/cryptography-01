# CRY-01-K18 · Approximation error with a common channel

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Bounds**

For the four-letter XOR source ($`q=2`$) with $`x\ge1`$, fix a channel before selecting the two binary rules. The minimax normalized conditional covariance lies between $`1/[6(x+1)]`$ and $`1/[2(x+1)]`$. The minimax conditional total variation from independence lies between $`1/[16(x+1)]`$ and $`1/[4(x+1)]`$. The bounds are uniform over blocklengths.

## Scope

The metrics measure approximate independence using a fixed processing. They are distinct from the rank-one decomposition loss $`C_n`$. A decaying upper bound at increasing noise does not give an exact zero at finite noise. The normalized covariance bounds apply to four letters and nonconstant rules. The denominator uses unconditional standard deviations.

## Relation to prior work

Renner and Wolf introduced the four-letter candidate. Khesin, Tung and Vedula ask for exact erasure. We quantify the error of a single channel that is required to apply to multiple rules. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](K18.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](K18.pdf) with 4 pages. The [first technical paper](K18.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Approximation error with a common channel*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-K18](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/K18), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
