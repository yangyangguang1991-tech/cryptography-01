# CRY-01-F10 · Multiple rounds, feedback and prior entanglement

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Bounds**

Write $`J`$ for the minimum number of independent Bernoulli trials admitting a test at parameters $`(1+a)/2,(1+e)/2`$ for the required size and power. For $`0\le a<e<1`$, $`0\le s<c\le1`$, finite $`J`$, fixed sample cap $`m\ge J`$ and targets $`c-o(1),s+o(1)`$, the optimal leading total cost is $`2J`$ in units of $`\log_2 k`$ for fixed schedules with separate local honest rules. The number of rounds may grow. This holds for classical rules and for prior entanglement of uniformly bounded Schmidt rank.

## Scope

The rank bound weakens with growing $`r`$. The general commuting case is left at its own coefficient. The fraction involving $`J-1`$ has no meaning at $`J=1`$.

## Relation to prior work

The starting point is distribution verification as studied by Canonne et al. Allowing multiple rounds, feedback or entanglement changes the admissible strategies. Herman studies communication lower bounds for verifying distribution properties. The two separated provers and the specified transcript model matter here. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](F10.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](F10.pdf) with 99 pages. The [first technical paper](F10.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Multiple rounds, feedback and prior entanglement*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-F10](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/F10), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
