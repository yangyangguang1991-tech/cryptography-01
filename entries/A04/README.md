# CRY-01-A04 · Erasure prediction curves for fair secrets on seven and eight bits

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

Let $`f`$ be a balanced sign on independent fair bits. Independently of the input, reveal the bits independently with common probability $`p`$ and maximize $`\Phi=\mathbb E|\mathbb E[f\mid\text{view}]|`$. For $`0\le p\le1/2`$ and $`x=p/(1-p)`$ the optimum in each of dimensions seven and eight is the maximum over the corresponding coefficient vectors in Section 1 of the entry article, evaluated as $`\sum_k a_k x^k/[2^n(1+x)^n]`$. Prediction succeeds with probability $`(1+\Phi)/2`$.

## Scope

The nine coefficients of B can also be obtained directly from weights $`(9,8,7,6,6,5,4,4)`$. That calculation only establishes attainment. The sorting reduction and the exhaustive envelope checks establish the upper bound. Ivanisvili and Xie already gave a five-bit counterexample at $`p=0.40`$. This result uses a different dimension and an entire interval.

## Relation to prior work

Ivanisvili and Xie gave a five-bit counterexample at $`p=0.4`$. Kamath, Kumar and Manurangsi analyzed the broader majority conjectures. The question here concerns the entire finite envelope for each of two fixed dimensions. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](A04.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](A04.pdf) with 5 pages. The [first technical paper](A04.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Erasure prediction curves for fair secrets on seven and eight bits*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-A04](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/A04), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
