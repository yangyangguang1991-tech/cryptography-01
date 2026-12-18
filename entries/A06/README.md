# CRY-01-A06 · Optimal perturbation by one opposite-sign swap of majority

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

Assume independent fair signs and an independent mask with permutation-invariant law, including independent retention with probability $`p`$. For odd $`n`$ exchange the labels of one positive and one negative input of majority. Flipping $`u,-u`$ with $`\sum u_i=1`$ maximizes the erasure prediction bias over this entire class simultaneously for every retention probability $`0\le p\le1`$.

## Scope

Gopi's boundary construction and the five-dimensional counterexample of Ivanisvili and Xie precede this comparison. It concerns exactly one exchange. It does not optimize arbitrary balanced truth tables. The finite program also compares small dimensions to a larger majority.

## Relation to prior work

We use the erasure objective studied by Ivanisvili and Xie and by Kamath, Kumar and Manurangsi. The optimization is restricted to exchanging the values at two inputs. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](A06.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](A06.pdf) with 3 pages. The [first technical paper](A06.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Optimal perturbation by one opposite-sign swap of majority*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-A06](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/A06), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
