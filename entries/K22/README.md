# CRY-01-K22 · Agreement and leakage under complex phase tests

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

For accepted transcripts define $`d`$ as the allowed mean absolute conditional bias of Alice's sign given transcript and Eve. Maximize $`R=2\Pr(\text{agreement})-1`$ over finite sources satisfying the phase test and finite protocols with positive-probability public acceptance. The source may vary in this envelope. For $`0<d\le1`$ the envelope is $`\small \min_{0<s<1}(s^2+d(1+s^2)^2/(4s))`$.

## Scope

The optimization permits public discussion and postselection. A particular fixed four-letter source need not attain the envelope. An extra secret fair sign shared in advance would give $`R=1`$ at $`d=0`$ even on a constant source.

## Relation to prior work

Renner and Wolf introduced the four-letter candidate. Khesin, Tung and Vedula and Pauwels, Gisin and Renner give the source and secrecy context. We optimize a phase-based agreement and leakage criterion. Mishra and Senthilkumar, Lemma 1, give a related zero-rate criterion. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](K22.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](K22.pdf) with 25 pages. The [first technical paper](K22.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Agreement and leakage under complex phase tests*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-K22](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/K22), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
