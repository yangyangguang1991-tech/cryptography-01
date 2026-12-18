# CRY-01-K14 · Joint processing versus block products

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Limitation**

In the four-letter XOR model ($`q=2`$), for each $`n\ge26`$ there is a fixed pair of stochastic bit rules admitting erasure by a product of thirteen disjoint two-site channels with any remaining sites ignored for every $`x\ge1`$ but by no product of one-site channels for $`x>1`$. More generally, let $`t`$ be a positive integer with $`\lceil n/t\rceil\ge10t+8`$. A second construction admits joint erasure for $`x\ge1`$ and rules out every product over blocks of size at most $`t`$ for $`x>1`$.

## Scope

The product obstruction uses $`x>1`$. Joint processing in the examples works already for $`x\ge1`$. The length 26 is a sufficient construction length. The general estimate alone does not make it minimal. The obstruction uses the four-letter XOR source, positive integer block size and retained block outputs without further joint processing.

## Relation to prior work

We use the Renner–Wolf source as formulated by Khesin, Tung and Vedula to compare product processing and joint processing. The class of partitions available to the eavesdropper is an explicit parameter. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](K14.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](K14.pdf) with 19 pages. The [first technical paper](K14.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Joint processing versus block products*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-K14](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/K14), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
