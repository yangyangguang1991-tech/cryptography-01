# CRY-01-A09 · Biased-seed extraction with quantum side information of arbitrary dimension

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

For an $`n`$-bit classical $`X`$ with $`n\ge2`$ and quantum side information $`E`$ of arbitrary finite dimension, assume unsmoothed $`H_{\min}(X\mid E)\ge n-1`$ and an independent public nonzero binary seed with law $`q`$. When the optimization ranges over all finite dimensions of $`E`$, the largest trace distance of the inner product from a fair bit given the seed and side system is $`\|q\|_2/2`$.

## Scope

Uniform seeds give $`1/(2\sqrt{2^n-1})`$. The three-bit instance is $`1/(2\sqrt7)`$. The entropy assumption varies with dimension. Fixed entropy two for an unassisted source defines a different optimization. The upper bound holds in every finite dimension. Its optimum allows the dimension to vary and need not be attained in a prescribed dimension.

## Relation to prior work

Tomamichel et al. and Hayashi and Tsurumaru treat privacy amplification. Bach, Moreno Babuglia and Brask study bad-seed probabilities. Doerner and Roy consider oblivious bit fixing. Our functional averages trace distance over a prescribed independent seed law under a guessing constraint. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](A09.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](A09.pdf) with 6 pages. The [first technical paper](A09.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Biased-seed extraction with quantum side information of arbitrary dimension*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-A09](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/A09), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
