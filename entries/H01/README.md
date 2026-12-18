# CRY-01-H01 · Optimal finite interaction for families of hidden anomaly sets

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

A positive instance forces all ports in one member of a finite nonempty family of nonempty sets to return one. The null ports are independent with success probabilities $`0<q_i<1`$. With one prover, perfect completeness and exact honest full-view simulation, the minimum worst-case null acceptance at $`v`$ queries is the maximum of the survival game values over the maximal members. A simulator with an exponential tail attains this value. The infimum over protocols with finite deterministic simulation caps is the same. The cap may grow as the target accuracy increases.

## Scope

Timing, port identities and private queries are hidden unless explicitly communicated. The infimum ranges over all finite caps, which may increase with the required accuracy. Several maximal members can still permit attainment. For $`\{1,2\}`$ and $`\{1,3\}`$ at common $`q`$, querying port one $`v`$ times and accepting only all ones gives a constant honest view and null acceptance $`q^v`$. This is optimal by the likelihood of the all-ones path, and simulation needs no calls. The bounded-simulation infimum ranges over all finite caps. A single prescribed cap can give a different value.

## Relation to prior work

Sample-based verification in Canonne et al. motivates the privacy constraint. The forced-one set family and its null distribution specify a separate finite decision problem. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](H01.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](H01.pdf) with 7 pages. The [first technical paper](H01.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

The [additional calculation](proofs/example.py) runs with `python -B verify.py --supplementary`.

## Citation and rights

Yang-Guang Yang. [*Optimal finite interaction for families of hidden anomaly sets*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-H01](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/H01), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
