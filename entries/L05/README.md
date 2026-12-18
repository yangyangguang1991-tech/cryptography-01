# CRY-01-L05 · Finite cutoffs for noncommuting or entangled quantum inputs

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Construction**

For two players receiving independent copies of a fair binary source with conditional joint states positive definite on the entire finite local tensor product, collective local measurements and independent shared entanglement eventually give simultaneous parity success exactly $`1/2`$. Write $`\lambda`$ for the smaller joint minimum eigenvalue. It suffices that $`(1-\lambda/4)^n\le\sqrt2-1`$.

## Scope

Full-rank marginals alone do not imply the required joint support. The constant strategy uses the fair prior and only one parity bit.

## Relation to prior work

The local discrimination framework follows Majenz et al. and Escolà-Farràs et al. We consider the parity of independent labels when the conditional joint states have full support on the entire local tensor product. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](L05.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](L05.pdf) with 4 pages. The [first technical paper](L05.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Finite cutoffs for noncommuting or entangled quantum inputs*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-L05](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/L05), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
