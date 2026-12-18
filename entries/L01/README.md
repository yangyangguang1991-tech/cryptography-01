# CRY-01-L01 · Binary local simultaneous state discrimination for any number of players

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Candidate answer**

For any finite number of players with finite classical questions and any joint prior including a hidden bit, the maximum probability that everyone guesses that bit is the same with classical, entangled and nonsignalling resources independent of the source.

## Scope

Candidate answer to the arbitrary-player question in Section 1.2 of the cited work. For each fixed answer the players' threshold intervals are nested. The two unanimous outcomes are disjoint. The argument requires one common binary target and classical questions.

## Relation to prior work

Majenz et al., Proposition 3.3, prove equality for two players with binary observations and a binary target. Escolà-Farràs et al., Theorem C.6, prove the corresponding three-player theorem. Their Section 1.2 asks about more players. Here the common target remains binary and each finite observation alphabet is unrestricted. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](L01.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](L01.pdf) with 10 pages. The [first technical paper](L01.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Binary local simultaneous state discrimination for any number of players*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-L01](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/L01), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
