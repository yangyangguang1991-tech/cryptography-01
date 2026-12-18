# CRY-01-K19 · Optimal constants for comparing posterior covariances

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

On the four-letter source with $`x>1`$, under the specific randomized processing described in Section 1, the covariance matrix of the two raw conditional means and the raw joint moment dominates $`1+\kappa`$ times the covariance matrix of the two processed means and their product, in positive semidefinite order. The factor is sharp over all real scores and lengths. It equals $`x/(x-1)`$ for $`x\ge3`$.

## Scope

The comparison has a fixed direction between the posterior statistics defined in the proof. Taking absolute values changes the functional and can incur an exponential loss.

## Relation to prior work

Renner and Wolf introduced the four-letter candidate. We use the four-letter table of Khesin, Tung and Vedula. Comparisons of posterior covariance depend on which observations are retained. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](K19.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](K19.pdf) with 30 pages. The [first technical paper](K19.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Optimal constants for comparing posterior covariances*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-K19](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/K19), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
