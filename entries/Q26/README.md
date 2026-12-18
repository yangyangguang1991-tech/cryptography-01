# CRY-01-Q26 · Finite classical memory for Haar-distributed keys

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

For a Haar-random conjugate of a balanced traceless reflection $`D`$ in even dimension $`d`$, suppose one complete receiver marginal is measure-and-prepare with at most $`L`$ outcomes, where $`L\ge1`$ is an integer. The optimal joint bias is $`\max_{r_1+\cdots+r_L=d}\sum_j A_{r_j}/d`$ over nonnegative integer ranks, with $`A_r=\mathbb E_U|\operatorname{Tr}(P_r UDU^\dagger)|`$ for any rank-$`r`$ orthogonal projection $`P_r`$.

## Scope

The restriction is classical outcome count, not preserved quantum memory. A discrete subgroup comparison at the second moment need not persist at higher moments. Zeros pad shorter rank lists. For $`d=2`$ and $`L=1`$ the only rank is two, with bias zero by tracelessness.

## Relation to prior work

The Haar-random encoding is compared with the uncloneable-bit construction of Bhattacharyya, Broadbent and Culf. The memory restriction is part of the optimization. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](Q26.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](Q26.pdf) with 8 pages. The [first technical paper](Q26.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Finite classical memory for Haar-distributed keys*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-Q26](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/Q26), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
