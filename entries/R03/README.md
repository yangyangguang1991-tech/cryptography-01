# CRY-01-R03 · A covariance criterion for positive two-way key rates

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Reduction**

A finite memoryless classical source has positive two-way rate exactly when some finite power has a positive-mass rectangle and local signs $`h,k`$ with $`\small 4\operatorname{Cov}(h,k)>\operatorname{Var}(\mathbb E[h+k\mid Z])`$ after conditioning. Allowing nonnegative acceptance weights and real scores gives the same existence test.

## Scope

The blocklength is existential. A finite negative search cannot decide zero rate in general. For a fixed rational rectangle the real-score test is a rational symmetric-matrix sign test.

## Relation to prior work

Gohari, Günlü and Kramer, Theorem 4, already give a rectangular characterization of positivity. The statement here reformulates the finite-block criterion in terms of conditional covariance and compares it with a weighted test. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](R03.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](R03.pdf) with 4 pages. The [first technical paper](R03.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*A covariance criterion for positive two-way key rates*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-R03](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/R03), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
