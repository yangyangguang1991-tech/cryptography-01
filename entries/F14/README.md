# CRY-01-F14 · Commitments, private comparisons and two-stage quantum soundness

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Construction**

For a two-exchange threshold test with $`n`$ draws per port, $`2n`$ in total, private comparison and compressed commitments give polynomial transmitted length in $`n`$ and $`\log k`$. The set of possible table indices may still have exponential size.

## Scope

Two exchanges and a longer masked protocol have different timing. A product value for an independent table game is a separate assertion. A bound on a particular opening length is not a protocol-independent optimum. Individual simulation is for a specified role. A common simulator is given the role explicitly.

## Relation to prior work

The verification task is from Canonne et al. We use the private simultaneous message model of Feige, Kilian and Naor and count the table size for a specified two-exchange realization. Applebaum et al. study communication in the private simultaneous message model. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](F14.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](F14.pdf) with 67 pages. The [first technical paper](F14.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Commitments, private comparisons and two-stage quantum soundness*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-F14](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/F14), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
