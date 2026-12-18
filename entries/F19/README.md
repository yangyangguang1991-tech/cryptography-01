# CRY-01-F19 · Threshold tails for independent finite-field challenges

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Bounds**

Allow local classical responses with shared randomness or local quantum measurements on a shared state, without communication. For each independent challenge take uniform $`x`$ in the field of order eight and an independent fair bit $`b`$. One player sees only the field-element string and the other only the bit string. The players separately return $`c,p`$ in the field and win if $`c+p=bx`$. If $`N`$ counts wins in $`n`$ coordinates, $`\small \Pr(N\ge nq)\le\exp[-nD(q\Vert v)]`$ for $`v=(1+7/\sqrt2)/8<q\le1`$. The complete question strings are mutually independent and independent of the shared state.

## Scope

For arbitrary nonsignalling answers the conclusion fails. Draw the first answer string uniformly and set the second to the coordinatewise target minus the first. Both marginals are uniform for every question pair, yet every coordinate wins.

## Relation to prior work

The character expansion follows the method of generalized XOR games. The subset-to-tail implication is the generalized Chernoff bound of Panconesi and Srinivasan, stated by Impagliazzo and Kabanets as Theorem 1.1. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](F19.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](F19.pdf) with 3 pages. The [first technical paper](F19.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Threshold tails for independent finite-field challenges*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-F19](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/F19), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
