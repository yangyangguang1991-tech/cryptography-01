# CRY-01-R11 · A pairwise criterion for multiletter sources with quantum side information

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

Let $`P`$ be a finite joint law with $`P_{ii}>0`$ for every $`i`$. Suppose Eve receives pure correct states with Gram matrix $`G`$ and distinct orthogonal error flags also orthogonal to the correct states. Assume the probability matrix can be symmetrized by positive diagonal scaling and phases of the correct vectors can be chosen so that $`G_{ij}=\prod_{S:\,|S\cap\{i,j\}|=1}c_S`$ for distinct $`i,j`$, with one factor $`c_S\in(0,1]`$ per cut. An empty product is one. Positive rate is equivalent to a pair with $`|G_{ij}|^2>\sqrt{P_{ij}P_{ji}/(P_{ii}P_{jj})}`$.

## Scope

The stated structural hypotheses suffice for the converse. We assume positive diagonal masses for the tested letters and do not claim necessity of each condition. The external zero-rate criterion and its application here have distinct scopes. An arbitrary Gram matrix need not have a cut representation.

## Relation to prior work

Sun, Bhatti and Elkouss analyze six-state bound secrecy. Mishra and Senthilkumar analyze the BB84 problem. The criterion stated here imposes diagonal symmetrizability and a product representation of the Gram overlaps. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](R11.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](R11.pdf) with 5 pages. The [first technical paper](R11.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*A pairwise criterion for multiletter sources with quantum side information*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-R11](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/R11), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
