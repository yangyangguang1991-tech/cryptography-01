# CRY-01-Q08 · Separating formal moments from physical values at 100 keys

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Limitation**

At $`K=100`$ a distance-eight formal moment functional has score $`55414587/10^8`$. Every physical strategy has score below $`55414177593/10^{11}`$. The separation is strictly greater than $`409407/10^{11}`$.

## Scope

This separates a formal feasible point from the physical supremum at the same key count. No physical strategy is obtained from that point. The independent fourth-level examples in the tail suite serve a different comparison. Only the empty tail stores both mixed signs. The extra block is equivalent to its neighbor. A formal positive point need not have a physical realization.

## Relation to prior work

The physical problem follows Botteron et al. The symmetry-reduced moment hierarchy is studied by Botteron, Designolle and Fawzi. A separation at a fixed truncation has a different meaning from a physical violation. Botteron's Theorem 4.1 resolves physical equality through 76 keys. The lower witness in this entry concerns a formal functional at 100 keys. It has no implication of physical attainability. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](Q08.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](Q08.pdf) with 15 pages. The [first technical paper](Q08.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Separating formal moments from physical values at 100 keys*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-Q08](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/Q08), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
