# CRY-01-R04 · Reducing the high-noise zero-rate question to a uniform 14-cell source

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Reduction**

Write $`S_q(x)`$ for the unrestricted two-way rate. For $`0\le x\le y`$, $`(1+y)S_q(y)\le(1+x)S_q(x)`$. In the four-letter model zero rate for every $`x\ge\sqrt2`$ is equivalent to zero rate on a single uniform fourteen-cell source.

## Scope

The reduction preserves the quantifier over all finite blocklengths. Monotonicity gives an initial interval of positivity. It does not by itself decide membership at a boundary or the uniform source's rate.

## Relation to prior work

Renner and Wolf introduced the four-letter example. The four-letter setting follows Pauwels, Gisin and Renner. The proposed reduction preserves the unrestricted zero-rate question and leaves the value at the critical source undecided. Pauwels, Gisin and Renner, Appendix H, give the positive-rate regime below the transition. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](R04.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](R04.pdf) with 3 pages. The [first technical paper](R04.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Reducing the high-noise zero-rate question to a uniform 14-cell source*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-R04](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/R04), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
