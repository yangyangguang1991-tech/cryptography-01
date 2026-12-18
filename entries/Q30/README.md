# CRY-01-Q30 · Error tolerance for repeated anticommuting measurements

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Literature corollary**

We derive a corollary of the monogamy and concentration bounds. Let $`N`$ count positions where two receivers both guess correctly for independent uniform keys on $`n`$ referee registers. For $`v=1/K+(1-1/K)/\sqrt2`$ and $`v<q\le1`$, $`\small \Pr(N\ge nq)\le\exp[-nD(q\Vert v)]`$.

## Scope

This corollary allows errors in the answers. The referee uses ideal projective measurements, with independent uniform questions independent of the initial state. Receivers may make joint measurements over the entire question string and the initial state may correlate registers. The tail parameter is not a claimed exact one-shot value.

## Relation to prior work

This is a literature corollary. Tomamichel et al., Theorem 4, supply the all-correct estimate. Escolà-Farràs and Speelman, Theorem 5, give the general implication for threshold games. Their argument uses the generalized Chernoff bound of Panconesi and Srinivasan as stated by Impagliazzo and Kabanets, Theorem 1.1. Beigi and Tomamichel also study the BB84 threshold. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](Q30.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](Q30.pdf) with 4 pages. The [first technical paper](Q30.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Error tolerance for repeated anticommuting measurements*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-Q30](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/Q30), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
