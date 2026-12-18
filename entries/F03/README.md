# CRY-01-F03 · Sample regimes for malicious verifiers with comparable budgets

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

For the two-distribution malicious-verifier problem, minimize the larger sample budget. At fixed $`0\le a<e<1`$ and fixed small errors the order is $`k^{2/3}`$. At fixed $`a<e=1`$ it is $`\sqrt k`$.

## Scope

The two budgets may have different constant factors. The cap on deviating verifiers remains the verifier budget. We do not require the same numerical cap for the simulator. Changing $`a`$, $`e`$ or confidence with $`k`$ requires the separate inequalities and their constants. No simultaneous time optimum is claimed. The relative-interior polynomial argument needs the far threshold below one. Ignored real draws still contribute to the degree.

## Relation to prior work

Canonne et al. give a perfect honest-verifier protocol at the disjoint endpoint in Theorem 5.7. We compare malicious-verifier and simulator budgets. The classical testing benchmarks are due to Bhattacharya and Valiant and to Diakonikolas et al. Goldreich, Herman and Rothblum consider a different access model with a single prover. The ordinary tolerant-testing obstruction for equal numerical caps uses Corollary 3.3 of Canonne, Jain, Kamath and Li. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](F03.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](F03.pdf) with 81 pages. The [first technical paper](F03.pdf#page=4) starts at PDF page 4.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Sample regimes for malicious verifiers with comparable budgets*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-F03](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/F03), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
