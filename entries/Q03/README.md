# CRY-01-Q03 · Exact thresholds for moment relaxations at levels two through four

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

In the signed moment hierarchy the second, third and fourth relaxations coincide with $`p_K`$ precisely through $`K=16,40,70`$ respectively. The least successful levels on 2 through 7, 8 through 16, 17 through 40 and 41 through 70 are respectively 1, 2, 3 and 4.

## Scope

Feasible truncated moments need not have a quantum realization. The first relaxation gap cannot identify the first physical counterexample. The bounds quoted here refer to the particular normalization in the papers.

## Relation to prior work

The first-level value is due to Botteron et al., Theorem 9, restated by Botteron, Designolle and Fawzi in Proposition 5.14. Earlier numerical comparisons reached seventeen keys at level two and forty at level three. The rational witness at seventeen distinguishes numerical agreement from equality at level two. Conway's Theorem 1(1) reproduces the noiseless range through seven. Botteron, Section 4 and Appendix B.2, also identifies the cutoffs $`7,16,40,70`$ and treats 71 through 76 at degree five. We give explicit rational witnesses and propagation of strict gaps beyond the cutoffs at the stated levels. A gap at level four is compatible with physical equality at degree five. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](Q03.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](Q03.pdf) with 36 pages. The [first technical paper](Q03.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

The [additional calculation](proofs/reserve.py) runs with `python -B verify.py --supplementary`.

## Citation and rights

Yang-Guang Yang. [*Exact thresholds for moment relaxations at levels two through four*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-Q03](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/Q03), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
