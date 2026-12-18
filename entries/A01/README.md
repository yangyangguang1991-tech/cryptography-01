# CRY-01-A01 · Worst-case inner-product extraction with biased seeds in four regimes

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

Let $`X\in\mathbb F_2^n`$ have $`H_{\min}(X)\ge2`$, where $`n\ge3`$ and $`t=2^{n-3}`$. Assume $`S\in\mathbb F_2^n\setminus\{0\}`$ is independent of $`X`$ and $`\max_s\Pr[S=s]\le c`$ with $`1/(8t-1)\le c\le1`$. Twice the largest total variation distance of $`(S,S\cdot X)`$ from $`(S,U_1)`$ is successively $`(3t-1)c`$, $`(1+(t-1)c)/2`$, $`(2t-1)c`$ and $`1`$. The transitions occur at the reciprocals of $`5t-1`$, $`3t-1`$ and $`2t-1`$, in that order. For $`t=1`$ the last transition is at the endpoint $`c=1`$.

## Scope

Independence is imposed throughout the optimization. A pointwise bound on the largest posterior atom implies the same bound on average guessing probability. The reverse need not hold. A distance bound proved under the pointwise hypothesis need not extend to the average constraint alone. The finite check enumerates all quadruples for three and four bits.

## Relation to prior work

We use the quantum hashing benchmark of Tomamichel et al. Hayashi and Tsurumaru study nonuniform seeds. Doerner and Roy treat biased seeds for oblivious bit-fixing sources. Here the source varies over all laws with the prescribed min-entropy, and the independent seed varies under an atom cap. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](A01.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](A01.pdf) with 7 pages. The [first technical paper](A01.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Worst-case inner-product extraction with biased seeds in four regimes*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-A01](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/A01), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
