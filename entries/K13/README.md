# CRY-01-K13 · Piecewise thresholds for parallel difference rules

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

Fix the four-letter XOR source ($`q=2`$). One channel must work for all one-letter rules satisfying $`f_3-f_2=B(f_1-f_0)`$, with the other party retaining its full letter. Put $`b=|B|`$. The least cross mass allowing this simultaneous erasure has four regimes with breakpoints $`b^2=2/7,8/21,8/9`$.

## Scope

At $`B=0`$ the answer is one. The breakpoints are squared slopes. The opposite party has its full observation, and the channel must work throughout the stated family.

## Relation to prior work

Renner and Wolf introduced the four-letter candidate. The four-letter table follows Khesin, Tung and Vedula. We impose parallel difference constraints on one-letter rules and retain the other party's entire observation. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](K13.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](K13.pdf) with 5 pages. The [first technical paper](K13.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Piecewise thresholds for parallel difference rules*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-K13](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/K13), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
