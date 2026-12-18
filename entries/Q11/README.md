# CRY-01-Q11 · Schmidt number, fixed local dimensions and a three-dimensional receiver

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

For uniform keys, joint success cannot exceed $`p_K`$ if the Schmidt number $`s`$ across the referee versus both receivers is at most $`1+\sqrt K`$. For arbitrary priors $`s\le3`$ suffices for the corresponding prior-dependent bound. When both local dimensions are at most three, the uniform optimum is $`p_K`$.

## Scope

Mixed-state Schmidt number is a minimax over decompositions. It is neither the rank of a mixed marginal nor the pure-state rank between the two receivers. The program checks finite instances.

## Relation to prior work

The benchmark is from Botteron et al. The hypotheses below distinguish a Schmidt-number condition across a specified cut from a local dimension bound. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](Q11.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](Q11.pdf) with 27 pages. The [first technical paper](Q11.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

The [additional calculation](proofs/reserve.py) runs with `python -B verify.py --supplementary`.

## Citation and rights

Yang-Guang Yang. [*Schmidt number, fixed local dimensions and a three-dimensional receiver*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-Q11](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/Q11), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
