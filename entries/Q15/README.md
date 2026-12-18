# CRY-01-Q15 · Signed prediction regions for a single receiver

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

For one receiver and referee-receiver Schmidt number at most two, the attainable signed biases are exactly $`\{c\in[-1,1]^K:\sum_i c_i^2\le3\}`$. Measurements may be Hermitian contractions. One qubit suffices with a free referee. With a maximally mixed referee we allow a classical record in addition to the qubit.

## Scope

The dimension of the full output and the Schmidt number impose different constraints. To preserve the maximally mixed marginal, mix the orthogonal Pauli planes with their dimension weights and send the plane index. The bias region is marginal and gives no product formula for joint success.

## Relation to prior work

The anticommuting referee measurements are those of Botteron et al. We study a single receiver's prediction region with a bound on the Schmidt number. Wehner and Winter give the uncertainty bound for anticommuting observables. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](Q15.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](Q15.pdf) with 4 pages. The [first technical paper](Q15.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Signed prediction regions for a single receiver*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-Q15](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/Q15), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
