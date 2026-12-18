# CRY-01-R09 · Two-way simulation for partitions and finite group quotients

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Construction**

For class-preserving local partitions of a Latin-square source the intrinsic information is $`f(t)+(1-t)C/2`$, with $`t=x/(1+x)`$ and $`f(t)=1-h_2(t)`$ up to one half and zero above it. Here $`C`$ is the lower convex envelope at the uniform label law of the sum of the light- and heavy-block mutual informations as functions of the posterior label law.

## Scope

The convex optimization applies to arbitrary class-preserving partitions. The stronger equivalence of secret-key rates uses the group structure. It leaves the quotient's numerical two-way rate to be determined.

## Relation to prior work

Renner and Wolf introduced the four-letter example. Pauwels, Gisin and Renner provide the four-letter context. The formula extends the partition calculation under a class-preservation assumption, with a separate simulation for the stated quotient maps. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](R09.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](R09.pdf) with 6 pages. The [first technical paper](R09.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Two-way simulation for partitions and finite group quotients*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-R09](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/R09), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
