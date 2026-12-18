# CRY-01-K01 · KTV Conjecture 7.5 for the four-letter source

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Candidate answer**

For the four-letter XOR source ($`q=2`$), for every $`x=8a\ge\sqrt2`$ and every one-letter binary rule $`b_j=\Pr(B=0\mid Y=j)`$, a stochastic channel chosen by Eve can make $`X`$ and $`B`$ conditionally independent. Her action on shared labels is either identity or constant, so at least one of the four shared transitions is zero.

## Scope

Candidate answer to Khesin, Tung and Vedula, Conjecture 7.5. The grid contains 625 binary rules at each of four rational parameter pairs. The analytic construction covers the exact boundary and all real parameters in the stated range.

## Relation to prior work

Renner and Wolf introduced the four-letter candidate. Khesin, Tung and Vedula formulate Conjecture 7.5. This proposed resolution addresses the one-letter question. Uniformity over all blocklengths in their Conjecture 7.1 requires a further argument. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](K01.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](K01.pdf) with 15 pages. The [first technical paper](K01.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*KTV Conjecture 7.5 for the four-letter source*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-K01](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/K01), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
