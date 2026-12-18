# CRY-01-A05 · An infinite separation from odd functions and balanced halfspaces

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Construction**

Retain each coordinate independently with probability $`p`$, independently of the input. For every sufficiently large multiple of four $`n`$, one balanced sign beats every odd sign in erasure prediction throughout $`0<p\le1/(n^5+1)`$. Odd signs include the balanced affine thresholds. Separately, eight is the least dimension admitting a strict separation for some $`p\in(0,1/2]`$.

## Scope

The small interval shrinks with dimension. The two-pair finite tests and the eight-bit exhaustive proof have different roles. Earlier majority counterexamples alone do not give separation from every odd function.

## Relation to prior work

Earlier counterexamples to majority optimality are due to Ivanisvili and Xie and to Kamath, Kumar and Manurangsi. The comparison here is with all odd signs, on a dimension-dependent interval. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](A05.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](A05.pdf) with 7 pages. The [first technical paper](A05.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*An infinite separation from odd functions and balanced halfspaces*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-A05](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/A05), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
