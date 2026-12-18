# CRY-01-F18 · Exponential advantage of joint answers and the critical window

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Construction**

For a nonmonotone acceptance set in independent classical tests, separate success and coordinated failure can both be exponentially small. With fixed free-coordinate probability $`0<\alpha<1`$ and equiprobable forced signs, the transition for the maximum coordinated success over all acceptance sets of size $`2^{m-r}`$ occurs near $`r=\alpha m`$.

## Scope

Failure refers to missing a joint acceptance set. It does not mean the union of single-test rejections. Coordinatewise increasing rewards have a different product law. For $`m=6r`$ and $`\alpha=1/3`$, require equality within $`r`$ disjoint pairs. The correct size holds, yet the coordinated value is $`(7/9)^r`$ since a pair fails precisely on opposite forced signs.

## Relation to prior work

The comparison uses the independent-test setting of Molina and Watrous and the random-set perspective of Artstein. Canonne et al. motivate the verification question. Here one classical prover coordinates responses to a nonmonotone reward. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](F18.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](F18.pdf) with 5 pages. The [first technical paper](F18.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

The [additional calculation](proofs/example.py) runs with `python -B verify.py --supplementary`.

## Citation and rights

Yang-Guang Yang. [*Exponential advantage of joint answers and the critical window*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-F18](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/F18), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
