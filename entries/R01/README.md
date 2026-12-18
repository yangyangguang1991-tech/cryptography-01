# CRY-01-R01 · One-way key thresholds for four-letter and Latin-square sources

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

For the Latin-square source the one-way rate in either direction is positive exactly at $`x<1/3`$. Simulation of the legitimate marginal channel from Eve's marginal channel is possible exactly at $`x\ge1/2`$. For four letters $`x=8a`$, giving $`1/24`$ and $`1/16`$.

## Scope

For four letters the interval $`1/24\le a<\sqrt2/8`$ has zero one-way rate but positive two-way rate using the external two-symbol witness in Appendix H of Pauwels, Gisin and Renner. Simulation requires more noise than vanishing one-way rate.

## Relation to prior work

Renner and Wolf introduce the candidate discussed in Appendix H of Pauwels, Gisin and Renner. The one-way rate formula is due to Csiszár and Körner and Ahlswede and Csiszár, as stated in Sutter, Renes and Renner, Theorem 2. We distinguish positivity from channel simulation for Latin-square sources. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](R01.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](R01.pdf) with 6 pages. The [first technical paper](R01.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*One-way key thresholds for four-letter and Latin-square sources*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-R01](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/R01), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
