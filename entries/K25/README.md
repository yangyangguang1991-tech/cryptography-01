# CRY-01-K25 · Multicopy exponent and matching bounds for a fixed mixture

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

For all $`n\ge1`$ and $`\tau=x/\sqrt2>0`$, $`C_n\ge(1+1/(4\tau^2))^{n/2}`$. Equality is claimed from $`\tau_0`$ to $`\exp(2)/2-\exp(-2)/8`$, where $`\sqrt{1+4\tau_0^2}\arctan(2\tau_0)=1`$. The slope mixture covers the final segment from $`\sqrt{153}/8`$ to the upper endpoint.

## Scope

The interval claim is separate from the global lower bound. The exact-score replay covers 6,889 ordered score pairs at each of nine masses (62,001 comparisons) and boundary tests. It cannot imply multiplicativity at arbitrary mass.

## Relation to prior work

Renner and Wolf introduced the four-letter candidate. We work with the four-letter table of Khesin, Tung and Vedula. The product-score comparison is a restricted optimization over rank-one mixtures. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](K25.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](K25.pdf) with 22 pages. The [first technical paper](K25.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Multicopy exponent and matching bounds for a fixed mixture*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-K25](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/K25), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
