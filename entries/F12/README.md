# CRY-01-F12 · Constant-round protocols for arbitrary tolerance and error

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Construction**

For general distributions on $`k\ge2`$ letters, $`0\le a<e\le1`$ and correctness error $`0<\delta<1/3`$, the minimax total verifier sample count in this model is $`\Theta((1-a)\log(1/\delta)/(e-a)^2)`$. The upper bound gives perfect simulation of the honest verifier and of each individual honest prover. The latter simulator knows which prover it simulates. The lower bound also applies without privacy.

## Scope

The dependence on a narrowing threshold gap must be retained. The one-round fixed-error result has different quantifiers. No uniform communication optimum is inferred. Individual simulation is for a specified role. A common simulator is given the role explicitly.

## Relation to prior work

Canonne et al. state the general question in Open Problem 4 of the cited arXiv version. ECCC revision 2 numbers it Open Problem 3 and gives a flat-input protocol in Lemma 5.7. We distinguish individual-prover privacy from simulation of the verifier's entire view. Canonne et al., arXiv Theorem 5.7, already cover honest-verifier perfect simulation at disjointness. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](F12.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](F12.pdf) with 22 pages. The [first technical paper](F12.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Constant-round protocols for arbitrary tolerance and error*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-F12](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/F12), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
