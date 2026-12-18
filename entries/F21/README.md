# CRY-01-F21 · Additional communication in one-round farness verification

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Bounds**

First choose a nondecreasing binomial test and a draw count $`m`$ with slack for the target errors. For this fixed $`m`$ as $`k`$ grows, the one-round protocol sends two copies of the sample addresses using $`2m\lceil\log_2 k\rceil`$ bits. Its remaining communication is bounded by $`(1+\log\log(4k))^{O(m)}`$.

## Scope

General distributions and an honest verifier. The overhead excludes the sample names. Its degree depends on $`m`$. The two-stage construction achieves a smaller overhead under a different round constraint. Individual simulation is for a specified role. A common simulator is given the role explicitly.

## Relation to prior work

The verification setting is due to Canonne et al. We distinguish the communication model from noisy information processing and from private simultaneous messages, for which the relevant comparisons are Feige et al. and Ball et al. Private simultaneous messages originate with Feige, Kilian and Naor. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](F21.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](F21.pdf) with 10 pages. The [first technical paper](F21.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Additional communication in one-round farness verification*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-F21](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/F21), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
