# CRY-01-K15 · Parity posteriors under conditional independence of all classes

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

Under posterior independence of the entire two class words, the admissible posterior laws of a parity and their confidence thresholds have a sharp description. For $`x>1`$ and $`k\ge2`$ selected sites, put $`\lambda=(x-1)/(x+1)`$. The optimal probability of certifying a prescribed parity sign is $`\lambda^k/(1+\lambda^k)`$ jointly and $`\lambda^k/(1+\lambda)`$ under sequential use of locally admissible channels without revisiting a site.

## Scope

Independence of complete class words implies independence of any specified pair of local functions of those classes. This implication does not extend to functions that use further letter information. The envelope here cannot upper bound general pair-dependent processing without that restriction.

## Relation to prior work

Renner and Wolf introduced the source studied in Section 7 of Khesin, Tung and Vedula. We require posterior independence of both complete class words and distinguish joint from sequential processing. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](K15.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](K15.pdf) with 11 pages. The [first technical paper](K15.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Parity posteriors under conditional independence of all classes*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-K15](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/K15), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
