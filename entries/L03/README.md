# CRY-01-L03 · Simultaneous parity guessing for arbitrary player and copy counts

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

Let $`S_i`$ be independent fair bits and player $`j`$ see $`S_i+N_{ji}`$ modulo two. Put $`N_i=(N_{ji})_j`$ and take all sums over $`\mathbb F_2`$. The entire noise array is independent of the secrets but may be correlated. For the single target $`\sum_i S_i`$ the optimum is $`\max(1/2,\|\mathcal L(\sum_i N_i)\|_\infty)`$.

## Scope

For two players with independent flips of probability $`1/10`$, use $`\max(1/2,(1+(4/5)^n)^2/4)`$. The first exact half is at four copies. Guessing every individual bit is a different payoff.

## Relation to prior work

The repeated local discrimination problem is studied by Escolà-Farràs et al. Here a single parity is scored, and the joint noise law may correlate the players and the copies. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](L03.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](L03.pdf) with 4 pages. The [first technical paper](L03.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Simultaneous parity guessing for arbitrary player and copy counts*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-L03](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/L03), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
