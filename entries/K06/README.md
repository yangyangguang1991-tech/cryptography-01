# CRY-01-K06 · The one-copy threshold when one side keeps its entire letter

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

For the four-letter XOR source with unrestricted stochastic processing by Eve, when one party retains its full letter, the exact universal threshold for a stochastic bit on the other side is $`x=\sqrt2`$. For a deterministic bit it is $`a=1/6`$. A deterministic three-output rule can keep intrinsic information positive at every finite noise level.

## Scope

Both thresholds retain the entire opposite letter. They need not equal the threshold when both parties output bits. Positive intrinsic information alone is insufficient for a positive secret-key rate.

## Relation to prior work

Renner and Wolf introduced the four-letter candidate. The one-letter problem is extracted from the binarization questions of Khesin, Tung and Vedula. One party retains the entire opposite letter in the comparison. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](K06.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](K06.pdf) with 22 pages. The [first technical paper](K06.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*The one-copy threshold when one side keeps its entire letter*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-K06](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/K06), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
