# CRY-01-K07 · Separating deterministic and randomized binarizations

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

In the four-letter XOR source ($`q=2`$) the following property holds exactly when $`x\ge1`$. For every pair of deterministic one-letter binary rules, some Eve channel makes their outputs conditionally independent. For $`1\le x\le26/25`$ a stochastic one-letter pair and a deterministic 125-copy pair have strictly positive intrinsic information.

## Scope

The length 125 is sufficient. No minimum length or positive key rate is claimed. The local program verifies the integer inequalities, including the perturbation margin. For each fixed channel the perturbation bound averages over its outputs. A rare individual slice can have much larger error.

## Relation to prior work

Renner and Wolf introduced the four-letter candidate. The binarization question follows Khesin, Tung and Vedula. We distinguish deterministic rules from randomization and compare the formulation with the bound-information work of Pauwels, Gisin and Renner. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](K07.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](K07.pdf) with 5 pages. The [first technical paper](K07.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Separating deterministic and randomized binarizations*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-K07](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/K07), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
