# CRY-01-H05 · Exact simulation of full views from finite statistical experiments

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Reduction**

Consider exact sequential simulation of target laws $`P_i`$ from independent draws of one of finitely many finite-alphabet laws $`Q_i`$. Equal input laws must have equal targets. Merge them first. For targets on a standard Borel space, only ordered pairs with input support inclusion enter the absolute continuity, relative entropy and likelihood moment tests for almost sure, integrable and exponentially integrable stopping times. The last test asks for some positive exponential moment, with no prescribed rate. A deterministic cap also requires uniform domination and a nonzero common submeasure for each observable letter.

## Scope

The four resource classes are ordered. The constructive proof assumes free independent randomness and arbitrary output kernels. Identical supports alone do not guarantee a deterministic cap.

## Relation to prior work

Blackwell supplies the comparison of experiments. Keane and O'Brien and subsequently Nacu and Peres study the Bernoulli factory. We allow a finite family of finite-alphabet experiments and distinguish almost sure stopping from integrable stopping times. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](H05.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](H05.pdf) with 3 pages. The [first technical paper](H05.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

The [additional calculation](proofs/example.py) runs with `python -B verify.py --supplementary`.

## Citation and rights

Yang-Guang Yang. [*Exact simulation of full views from finite statistical experiments*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-H05](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/H05), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
