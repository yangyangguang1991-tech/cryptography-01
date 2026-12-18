# CRY-01-R06 · Further exclusions using codewords, weights and small supports

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Limitation**

For the four-letter source and a one-copy binary filter with disjoint deterministic lists on one side and arbitrary nonnegative weights on the other, the critical cross weight is $`x=\sqrt2`$. Additional restricted tests concern small codebooks, three-copy linear cosets and identical equally weighted six-word sets on both sides at lengths two and three.

## Scope

The enumeration excludes positive quadratic directions at the tested rectangles with equal weights on a common set of six words. Nonpositive curvature there leaves finite-amplitude overlapping witnesses undecided. Unequal weights, different supports and unbounded codebooks remain outside that enumeration. No unrestricted zero-rate inference follows.

## Relation to prior work

Renner and Wolf introduced the four-letter example. The rectangular criterion of Gohari, Günlü and Kramer motivates the filter tests. The one-copy threshold and the finite exclusions have separate hypotheses on weights, lengths and supports. Pauwels, Gisin and Renner, Appendix H, already obtain positive rate below the critical parameter. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](R06.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](R06.pdf) with 10 pages. The [first technical paper](R06.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Further exclusions using codewords, weights and small supports*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-R06](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/R06), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
