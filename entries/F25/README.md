# CRY-01-F25 · Linear question length for Hamming balls of fixed radius

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Bounds**

For all Hamming balls of fixed radius on $`m`$-bit words, normalized column games can preserve the exact value for every prior with question length $`\Theta(m)`$ per party at fixed answer length. At radius one, the minimum column dimension $`d`$ is four for $`m=2,3`$, and $`5\le d\le7`$ for $`m\ge4`$.

## Scope

The matrix may be chosen separately for each length. This is a nonuniform statement with constants depending on the radius. For $`m\ge4`$ at radius one the exact minimum is left undetermined. The minimum four counts coordinates over the extension field. The question bit length is the dimension times the extension degree.

## Relation to prior work

The Helly theorem for Hamming balls is due to Alon, Jin and Sudakov. We use it as an input to the fixed-radius encoding argument. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](F25.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](F25.pdf) with 13 pages. The [first technical paper](F25.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

[Additional check](proofs/planes.py) · Compare all 255 nonempty three-bit subfamilies with the affine spans over the binary field.

## Citation and rights

Yang-Guang Yang. [*Linear question length for Hamming balls of fixed radius*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-F25](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/F25), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
