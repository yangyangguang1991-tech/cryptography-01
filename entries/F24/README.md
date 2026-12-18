# CRY-01-F24 · An affine criterion for preserving table-game values under all priors

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

In normalized column encodings over a binary extension field the affine-hull criterion preserves table-game values for every prior. For $`1\le L\le N`$ and field size $`q\ge N`$, taking all sets of at most $`L`$ labels among $`N`$, the least column dimension satisfying the common-intersection criterion for every subfamily is $`\min(N,2L)`$ except for $`N=2L`$ with even $`L`$, when it is one less.

## Scope

The dimension lower bound concerns this column model only. Checking pairwise intersections misses the condition on arbitrary subfamilies. For fixed $`q`$ and $`L=1`$ the exact dimension is $`1+\lceil\log_q N\rceil`$. Over the four-element field five labels therefore need three coordinates. The restriction on coefficients at support size twice the list length assumes the full intersection criterion.

## Relation to prior work

Brakensiek, Gopi and Makam provide the higher-order coding context. Ramanathan, Augusiak and Murta give the generalized XOR-game framework. The criterion concerns the specified affine encodings. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](F24.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](F24.pdf) with 13 pages. The [first technical paper](F24.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

The [additional calculation](proofs/example.py) runs with `python -B verify.py --supplementary`.

## Citation and rights

Yang-Guang Yang. [*An affine criterion for preserving table-game values under all priors*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-F24](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/F24), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
