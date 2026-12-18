# CRY-01-Q22 · Commuting limits, tail algebras and degree-six constraints

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Limitation**

Exchangeable limits impose central spectral and degree-six restrictions in addition to positivity of low moments. For $`K\ge523`$ the specified four moments of a single-label model cannot all be matched within $`1/300`$.

## Scope

A degree-six inequality excludes four projected moments from 523 keys onward. A distinct coherent vector supplies the formal score, which cannot be recovered from those four moments. For the uniform physical game the independent transfer bound in CRY-01-Q23 excludes the coherent score throughout the stated range. At 523 keys the four-error test is strict. Conditional fairness alone is insufficient for the posterior estimate, as the readable-register example shows.

## Relation to prior work

The finite game is from Botteron et al. We distinguish conditions from exchangeability and positivity from the existence of a finite-dimensional realizing strategy. The local reflections are compared with Botteron's Appendix A in the complementary-labels paper. His Theorem 5.2 concerns physical success in the uniform limit. The finite four-moment exclusion has a different target. The score exclusion from 68 keys follows from his Theorem 4.1 by averaging. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](Q22.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](Q22.pdf) with 34 pages. The [first technical paper](Q22.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

[Additional check](proofs/vectors.py) · Reconstruct the coherent and projected vectors in an exact quartic number field.

## Citation and rights

Yang-Guang Yang. [*Commuting limits, tail algebras and degree-six constraints*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-Q22](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/Q22), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
