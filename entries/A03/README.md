# CRY-01-A03 · Four-party thresholds under weak privacy and binary classification

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Independent certificate**

In zero-error sharing of a bit with equality of unauthorized supports, the minimum possible largest share alphabet for threshold three out of four is four. Every threshold $`3\le t<n`$ requires at least one alphabet of size four or larger. Binary alphabets suffice exactly at $`t=1,n`$.

## Scope

Bogdanov and Chen, Theorem 1, give the four-symbol upper bound. Here the exclusion uses ordered supports without anonymity. Equal supports do not require equal probabilities. We claim no priority.

## Relation to prior work

We use weak privacy in the sense of Beimel and Franklin. Beimel et al. discuss large thresholds. In the ePrint version of Bogdanov and Chen, Theorem 1 supplies the ordinary four-symbol upper bound, whereas Proposition 7 assumes anonymity and at least five parties. Section 6 reports plain six-party searches. Our ordered four-party exclusion is certified separately. The polynomial construction uses Shamir interpolation. We claim no priority for these bounds. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](A03.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](A03.pdf) with 5 pages. The [first technical paper](A03.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Four-party thresholds under weak privacy and binary classification*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-A03](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/A03), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).

## Comparison with the full preprint

The [source comparison](COMPARISON.md) identifies the applicable theorems and the direction of the restriction argument. The [independent ordered search](repro/sharing/support_search.py) and [its output](repro/receipts/sharing/support_search.py.txt) supplement the proof-tree verification. Both computations are explained in the [technical manuscript](papers/ternary-obstruction/main.pdf#page=2).
