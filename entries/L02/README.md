# CRY-01-L02 · Optimal certificates and robustness for binary simultaneous guessing

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Reduction**

For finite classical questions and one common binary label, an optimal simultaneous guessing strategy and a matching upper certificate can be obtained by a weighted bipartite cut.

## Scope

The local marginal perturbation problem uses its own linear constraints, with averaging over orbits of joint linear-program variables when the constraints and prior are invariant. General multi-label conflict graphs need not be bipartite.

## Relation to prior work

We use the discrimination model of Majenz et al. and the binary-target setting of Escolà-Farràs et al. The conflict graph is bipartite. The computation applies the max-flow min-cut theorem of Ford and Fulkerson. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](L02.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](L02.pdf) with 10 pages. The [first technical paper](L02.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

The [additional calculation](proofs/example.py) runs with `python -B verify.py --supplementary`.

## Citation and rights

Yang-Guang Yang. [*Optimal certificates and robustness for binary simultaneous guessing*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-L02](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/L02), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
