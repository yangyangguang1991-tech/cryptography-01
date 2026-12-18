# CRY-01-K24 · One-copy loss for a fixed rank-one mixture

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

Write $`\tau=x/\sqrt2>0`$. The one-copy optimization $`C_1`$ concerns the worst absolute real product-score loss of a fixed nonnegative rank-one decomposition. The three regimes use continuous cancellation tests, a slope mixture and a dual bound at large mass. In particular $`C_1\sim1/\tau`$ at zero and $`C_1-1\sim1/(4\tau^2)`$ at infinity.

## Scope

The large-mass all-parameter argument remains a research manuscript. A finite replay cannot establish that continuum claim. A fixed rank-one decomposition need not be realizable by processing Eve's labels.

## Relation to prior work

The model follows the treatment of the Renner–Wolf source by Khesin, Tung and Vedula. A fixed nonnegative rank-one decomposition used to compare absolute moments need not be obtainable by processing the original labels. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](K24.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](K24.pdf) with 19 pages. The [first technical paper](K24.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*One-copy loss for a fixed rank-one mixture*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-K24](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/K24), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
