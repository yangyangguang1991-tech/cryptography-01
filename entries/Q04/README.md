# CRY-01-Q04 · Structure of optimal strategies and robust recovery

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

For each $`2\le K\le70`$ at equality in the uniform game, both local sign registers can be recovered up to local isometries. For fixed $`K`$ the trace-distance exponents in the score deficit are $`1/2`$ for general-channel Choi states and $`1/4`$ for the isometric realization analyzed here.

## Scope

Constants can depend on $`K`$. These are Choi-state comparisons in the stated models. The finite reserve check alone gives neither optimality of the exponents nor a worst-input channel norm bound. Sharpness requires the reverse examples.

## Relation to prior work

Botteron et al. provide the game. Broadbent and Culf establish rigidity for the BB84 monogamy game. Here stability is conditioned on agreement certificates, with an additional marginal constraint for channels. Botteron's Theorem 4.1 gives the physical value through 76. Equality of optimal scores alone yields neither our stability constants nor the rigidity assertion for 71 through 76. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](Q04.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](Q04.pdf) with 23 pages. The [first technical paper](Q04.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

The [additional calculation](proofs/reserve.py) runs with `python -B verify.py --supplementary`.

## Citation and rights

Yang-Guang Yang. [*Structure of optimal strategies and robust recovery*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-Q04](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/Q04), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
