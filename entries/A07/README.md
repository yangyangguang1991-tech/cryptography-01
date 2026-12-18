# CRY-01-A07 · Critical perturbations of Gaussian stability for majority

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

Let $`m`$ be majority on odd $`n`$ fair signs and write $`S_f(\rho)=\mathbb E f(X)f(Y)`$ for independent coordinate pairs of correlation $`\rho`$. Let $`R`$ be the smallest Hamming fraction of edits giving $`S_f(\rho)<2\arcsin(\rho)/\pi`$. For fixed $`0<\rho<1`$, the limits of $`nR`$ for unrestricted and monotone edits respectively are $`\rho/(4\pi\sqrt{1-\rho^2})`$ and $`\rho/(8\sqrt{1-\rho^2}\arcsin\rho)`$.

## Scope

The limiting statements are research claims. The local calculations test the spectrum, margins and constructions at finite dimensions. They cannot establish uniformity in a moving correlation or sharpness of the separate erasure radius.

## Relation to prior work

The weighted-majority stability question originates in Benjamini, Kalai and Schramm, Remark 3.7. Ivanisvili and Xie and Kamath, Kumar and Manurangsi study related majority comparisons. We constrain the Hamming distance from majority. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](A07.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](A07.pdf) with 4 pages. The [first technical paper](A07.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Critical perturbations of Gaussian stability for majority*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-A07](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/A07), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
