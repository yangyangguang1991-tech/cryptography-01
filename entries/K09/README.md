# CRY-01-K09 · Vanishing intrinsic information when one side is binary

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Reduction**

For a finite source $`(X,B,Z)`$ with $`|X|=m`$ and binary $`B`$, vanishing intrinsic information has a finite semidefinite feasibility test with block order at most $`\lfloor m/2\rfloor+1`$. For two binary terminals second-order cones suffice.

## Scope

The test decides vanishing. It does not evaluate an arbitrary positive infimum. A rational input may require irrational transition probabilities.

## Relation to prior work

Intrinsic information is due to Maurer and Wolf. Christandl, Renner and Wolf give a cardinality bound. Khesin, Tung and Vedula and Pauwels, Gisin and Renner supply the secrecy context. The conic criterion assumes a binary terminal. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](K09.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](K09.pdf) with 8 pages. The [first technical paper](K09.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Vanishing intrinsic information when one side is binary*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-K09](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/K09), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
