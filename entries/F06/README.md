# CRY-01-F06 · Best simulation error at a finite sample budget

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

Fix $`0\le a<e<1`$, $`0<s<c<1`$ and total sample cap $`m\ge1`$ with strict binomial feasibility. One simulator per alphabet size must approximate the full view uniformly over far pairs with $`o(\sqrt k)`$ draws. The error infimum is $`\min_z\sup_\mu\min_{\theta\in\mathcal A_\mu}\mathcal L_\mu(\theta,z)`$. For rational parameters finite linear programs approximate it from both sides.

## Scope

The simulator distribution precedes the choice of reliability law. The table may depend on that law. Exact rational programs require rational input parameters. A finite protocol need not attain the infimum. For context, at $`a=0`$, $`0<e<1`$ and sufficiently large fixed $`m`$, the separate CRY-01-F05 theorem gives equality to its thinning benchmark for $`s/c>1/2`$ and a strict improvement for $`s/c\le1/2`$. Strict improvement at zero near distance requires a far threshold below one. The disjoint endpoint permits exact simulation in the stated example.

## Relation to prior work

The distributional task follows Canonne et al. The optimization concerns the simulation error at a prescribed finite sample budget. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](F06.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](F06.pdf) with 32 pages. The [first technical paper](F06.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Best simulation error at a finite sample budget*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-F06](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/F06), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).

For the separate zero-near-distance theorem see [CRY-01-F05](https://github.com/yangyangguang1991-tech/cryptography-01/blob/main/entries/F05/papers/zero-distance/main.pdf).
