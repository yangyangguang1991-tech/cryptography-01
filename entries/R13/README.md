# CRY-01-R13 · Critical zero-rate certificates and a five-symbol obstruction

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Limitation**

For a pairwise critical source with positive diagonal and mutually orthogonal error flags perpendicular to the span of all matching states, the auxiliary zero-rate certificate exists exactly when the nonzero-overlap components are cliques, their directed triangle products balance, and nonnegative subset weights satisfy the singleton, pair and triple moment equations in each component. Four-letter restrictions may all pass even when the full five-letter source fails.

## Scope

The five-letter source and every positive finite tensor power of it fail this certificate test. Each four-letter restriction has a certificate, which also tensors on that restriction. It does not establish positive distillable key for the five-letter example. The error flags must be mutually orthogonal and perpendicular to every matching state. Pairwise orthogonality alone leaves the model underspecified.

## Relation to prior work

Mishra and Senthilkumar give an arithmetic mean in Eq. (S20) of Supplementary Lemma S4. Using Cauchy–Schwarz across the components in Eq. (S21) gives a geometric mean here. Their Lemma S5 analyzes phase saturation for a critical three-symbol family. The present argument tracks support, directional balance and subset moments for arbitrary finite alphabets. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](R13.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](R13.pdf) with 6 pages. The [first technical paper](R13.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Critical zero-rate certificates and a five-symbol obstruction*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-R13](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/R13), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
