# CRY-01-Q31 · Sparse matrices between Boolean layers and Johnson graphs

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

Consider two Boolean layers with source density tending to $`\tau`$ and base-two log size budgets per coordinate tending to $`r,u`$. Delete $`a`$ elements and insert $`b`$ elements, for fixed nonnegative integers $`a,b`$ with $`a+b>0`$. The maximum incidence norm divided by $`n^{a+b}`$ tends to $`[x(1-x)]^{(a+b)/2}/(a!b!)`$, where $`0\le x\le1/2`$ and $`H_2(x)=\min(r,u,H_2(\tau))`$.

## Scope

Whole-cube spectral estimates are prior inputs. If either entropy rate is zero, only the normalized leading term vanishes. The argument does not address growing distances or lower-order terms. On the lower branch the inverse binary entropy is convex. The spectral composite is concave. The distance is fixed in the limit.

## Relation to prior work

We use cube estimates by Samorodnitsky and joint work by Polyanskiy and Samorodnitsky. Here the two layers are linked by $`a`$ deletions and $`b`$ insertions. Their sizes can differ by more than one, or coincide. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](Q31.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](Q31.pdf) with 5 pages. The [first technical paper](Q31.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Sparse matrices between Boolean layers and Johnson graphs*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-Q31](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/Q31), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
