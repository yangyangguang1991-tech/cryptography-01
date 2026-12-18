# CRY-01-F22 · Additional communication in two-stage farness verification

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Construction**

For fixed distance thresholds and errors a two-stage farness test uses $`O(1+\log\log(4k))`$ additional bits after the two transmissions of the sample names. It allows commuting-operator cheating, perfect privacy for each prover with its role specified and statistical simulation of the honest verifier's full view.

## Scope

The comparison is accompanied by a table whose length is exponential in the fixed sample count. The argument uses two stages. It does not give the same overhead for a single simultaneous exchange. Individual simulation is for a specified role. A common simulator is given the role explicitly.

## Relation to prior work

The problem and privacy definitions are adapted from Canonne et al. We analyze the communication of a two-stage construction under its stated resource assumptions. Canonne et al., arXiv Theorem 5.7, already cover honest-verifier perfect simulation at disjointness. Private simultaneous messages originate with Feige, Kilian and Naor. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](F22.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](F22.pdf) with 23 pages. The [first technical paper](F22.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Additional communication in two-stage farness verification*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-F22](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/F22), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
