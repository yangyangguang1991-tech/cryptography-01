# CRY-01-Q06 · Infinite-key limits of the second and third relaxations

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

Let the number of keys grow with the relaxation level fixed. The limiting value at level two lies in $`[0.579982990556,`$ $`0.579982991141]`$. At level three the enclosure is $`[0.555608130893996,`$ $`0.555608130894325]`$.

## Scope

The enclosures concern the two relaxations. They are neither closed forms nor confidence intervals for a limiting physical score.

## Relation to prior work

The limiting semidefinite programs are studied by Botteron, Designolle and Fawzi. Their symmetry reduction and numerical estimates are prior work. Exact constraints and certified bounds are identified separately. The upper bound $`0.5437938734`$ in Botteron's Theorem 5.2 concerns the physical limit. The two enclosures here take the number of keys to infinity at a fixed relaxation level. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](Q06.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](Q06.pdf) with 24 pages. The [first technical paper](Q06.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Infinite-key limits of the second and third relaxations*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-Q06](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/Q06), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
