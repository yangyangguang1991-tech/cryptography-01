# CRY-01-F01 · One-round statistical zero knowledge for farness of arbitrary distributions

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Candidate answer**

Two isolated provers know one distribution each on $`k`$ letters. For arbitrary fixed $`0\le a<e\le1`$ distinguish total variation at most $`a`$ from at least $`e`$. With fixed positive correctness and simulation errors, one simultaneous question and answer per prover suffice with $`O(1)`$ samples for each of verifier and simulator and $`O(\log k)`$ communication. The simulation is for the honest verifier. In the base protocol the perfect individual simulator is given the prover's role.

## Scope

Candidate answer to Open Problem 4 on page 22 of arXiv:2611.26951v1. The ECCC numbering differs. Honest-verifier simulation includes all coins and samples. Malicious deviations are a separate question, numbered 2 in that version. The constants need not be uniform as the thresholds approach each other.

## Relation to prior work

Canonne et al. pose the statistical zero-knowledge question as Open Problem 4 in their arXiv version and Open Problem 3 in ECCC revision 2. Their Lemma 5.7 in the latter version covers flat inputs with honest individual-prover privacy. The full-view simulation requirement must be checked separately. Their arXiv Theorem 5.7 gives perfect honest-verifier simulation at disjointness. Private simultaneous messages originate with Feige, Kilian and Naor. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](F01.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](F01.pdf) with 51 pages. The [first technical paper](F01.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*One-round statistical zero knowledge for farness of arbitrary distributions*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-F01](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/F01), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
