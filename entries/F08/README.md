# CRY-01-F08 · Fixed verifier budgets and large-budget limits

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

Fix $`0\le e_1<e_2<1`$ and decision error $`0<\delta<1/2`$. With a fixed honest-verifier sample cap, sufficiently demanding full-view simulation can require an expected $`\Omega(k)`$ simulator samples. For a sufficiently large constant cap, $`O(k)`$ samples suffice for perfect simulation.

## Scope

The two budgets belong to different parties. Joint growth can be sublinear even when a fixed verifier budget forces a linear simulator. With a forced equal split between sampling ports only the stated exponential comparison persists.

## Relation to prior work

The sampling and simulation roles are those of the farness problem of Canonne et al. We fix the honest-verifier budget before taking the indicated limits. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](F08.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](F08.pdf) with 34 pages. The [first technical paper](F08.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Fixed verifier budgets and large-budget limits*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-F08](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/F08), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
