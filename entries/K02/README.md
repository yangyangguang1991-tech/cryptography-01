# CRY-01-K02 · Zero-mass rows in KTV Theorem 7.2

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Possible erratum**

Possible correction to the proof of Khesin, Tung and Vedula, Theorem 7.2. For $`m_{iw}=\Pr(X=i,W=w)`$ and $`\small q_{iw}=\Pr(X=i,B=0,W=w)`$ test $`m_{iw}q_{jw}=m_{jw}q_{iw}`$. A zero row needs no conditional probability.

## Scope

The two parameter conventions give distinct binary rules. Both admit erasure. The filtering theorem supplies the separate universal step. The proposed reading has no confirmed erratum from the original authors.

## Relation to prior work

Renner and Wolf introduced the four-letter candidate. Theorem 7.2 and the displayed tables are due to Khesin, Tung and Vedula. The possible correction concerns zero-mass rows and the conventions used to define conditional probabilities. It remains a proposed clarification. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](K02.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](K02.pdf) with 11 pages. The [first technical paper](K02.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

[Additional check](proofs/scale.py) · Check the two parameter readings at cross mass two, including all minors.

## Citation and rights

Yang-Guang Yang. [*Zero-mass rows in KTV Theorem 7.2*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-K02](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/K02), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
