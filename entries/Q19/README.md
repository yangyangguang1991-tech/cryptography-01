# CRY-01-Q19 · Several receivers and the nonsignalling relaxation

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

For $`R\ge2`$ receivers and $`K\ge2`$ keys, the nonsignalling assemblage value is $`(1+\max_x\sum_i\pi_i x_i)/2`$, where the squares of the largest $`\min(R,K)`$ absolute coordinates of $`x`$ sum to at most one. Uniform keys give $`(1+1/\sqrt{\min(R,K)})/2`$.

## Scope

The construction specifies an assemblage on every question tuple. It need not arise from local quantum measurements. Additional extendibility or pair-sampling requirements change the comparison.

## Relation to prior work

The anticommuting measurement family follows Botteron et al. We optimize over nonsignalling assemblages with several receivers. Physical implementation of such an assemblage is a separate question. Wehner and Winter give the uncertainty bound for anticommuting observables. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](Q19.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](Q19.pdf) with 4 pages. The [first technical paper](Q19.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Several receivers and the nonsignalling relaxation*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-Q19](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/Q19), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
