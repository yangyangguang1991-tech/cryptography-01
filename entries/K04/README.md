# CRY-01-K04 · Fixed-blocklength version of KTV Conjecture 7.1

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Construction**

For each fixed blocklength $`n`$ there is a finite computable real algebraic threshold $`x_n`$ sufficient for all pairs of stochastic binary rules on the four-letter source. The thresholds are nondecreasing.

## Scope

Conjecture 7.1 requires a single finite $`x`$ valid for all lengths. The remaining question is $`\sup_n x_n<\infty`$. A monotone sequence of finite numbers may diverge. Appendix H of Pauwels, Gisin and Renner concerns the relevant source.

## Relation to prior work

Renner and Wolf introduced the four-letter candidate. Conjecture 7.1 of Khesin, Tung and Vedula requires a single parameter for all blocklengths. The parameter in the present statement may depend on the length. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](K04.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](K04.pdf) with 34 pages. The [first technical paper](K04.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Fixed-blocklength version of KTV Conjecture 7.1*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-K04](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/K04), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
