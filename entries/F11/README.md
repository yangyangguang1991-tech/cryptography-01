# CRY-01-F11 · How many samples can short communication exploit?

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

For fixed sample cap, an arbitrary-round classical farness transcript needs $`\Omega(k^J)`$ possible records. Here $`J`$ is the least number of Bernoulli trials meeting the acceptance targets at success parameters $`(1+a)/2,(1+e)/2`$.

## Scope

Records include routing, framing and stopping decisions. A binary tree charging all of these gives a total cost of at least $`J\log_2 k-O(1)`$ bits. With unbounded free framing we assert only a record count. Directional estimates require more structure, such as uniform local honesty across inputs or the stated full-view simulation guarantees. The transcript-count lower bound includes $`e=1`$. The stronger two-link claim requires $`e<1`$.

## Relation to prior work

The verifier and provers are as in the distributional problem of Canonne et al. The converse restricts the total number of possible classical transcripts. Herman studies communication lower bounds for verifying distribution properties. The two separated provers and the specified transcript model matter here. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](F11.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](F11.pdf) with 63 pages. The [first technical paper](F11.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*How many samples can short communication exploit?*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-F11](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/F11), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
