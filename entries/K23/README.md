# CRY-01-K23 · Five posteriors for optimal agreement

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

At each interior leakage budget $`0<d<1`$, the minimum number of distinct posterior laws needed to attain the maximal agreement probability under the phase test is five. The lower bound holds at almost every accepted transcript. Binary observations and no discussion suffice for attainment.

## Scope

Count distinct conditional laws of the two outputs at a fixed accepted transcript. Five is the minimum. The result does not classify every attaining source. At zero leakage independent fair outputs give one posterior and zero correlation. At unit leakage constant equal outputs give one posterior and perfect agreement.

## Relation to prior work

Renner and Wolf introduced the four-letter candidate. The source and its secrecy motivation follow Khesin, Tung and Vedula and Pauwels, Gisin and Renner. We examine the support size of a posterior representation of the stated optimum. Mishra and Senthilkumar, Lemma 1, give a related zero-rate criterion. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](K23.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](K23.pdf) with 25 pages. The [first technical paper](K23.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Five posteriors for optimal agreement*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-K23](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/K23), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
