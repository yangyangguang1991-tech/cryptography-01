# CRY-01-K21 · One-copy constants for complex phase tests

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

For one copy of the four-letter XOR source and arbitrary complex local functions $`U,V`$, the sharp factor comparing $`|\mathbb E[\overline U V]|`$ to $`\mathbb E|\mathbb E[UV\mid Z]|`$ is $`\max(1,\sqrt2/x)`$ for $`x>0`$.

## Scope

Erasing a specific pair of bits with probability scores $`F,G`$ implies the factor-one inequality for $`U=a+bF`$ and $`V=c+dG`$ with complex coefficients. At $`x=1`$ the choice $`U=V=(1,0,\mathrm i/\sqrt2,0)`$ has ratio $`\sqrt2`$, by cancellation on the shared labels. Its three noncollinear values preclude such an affine representation. The general sharp factor does not decide binary erasure. The multicopy result requires the stated restrictions on slices.

## Relation to prior work

The source is due to Renner and Wolf and analyzed by Khesin, Tung and Vedula. We compare one-copy phase bounds with the secrecy criteria of Pauwels, Gisin and Renner and of Mishra and Senthilkumar. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](K21.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](K21.pdf) with 20 pages. The [first technical paper](K21.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*One-copy constants for complex phase tests*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-K21](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/K21), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
