# CRY-01-R12 · A directed-cycle criterion for asymmetric flags

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

On matches Eve sees one common flag and on errors the ordered pair. With positive diagonal masses $`d_i`$, absence of a directed cycle with $`\prod P_{ij}<\prod d_i`$ characterizes zero intrinsic information and separability of the corresponding coherent state. A violating cycle of length two or three suffices for positive key.

## Scope

On at most three symbols the short cycles exhaust simple cycles. On four cyclic labels take weights $`1,1/2,4,4`$ by displacement. All short tests pass and the forward four-cycle has product $`1/16`$. The longer-cycle positive-key question is left open. The equivalence uses one common matching flag and distinct ordered error flags. Other disclosures need a separate analysis.

## Relation to prior work

The comparison uses the classical positivity criterion of Gohari, Günlü and Kramer and the flag models in the recent QKD literature. The key-generation implication of the cycle test is restricted to the indicated short cycles. The separability equivalence follows also from Tomar, Lemmas 6.3 and 7.4, in coherence rank one. We give the specialization explicitly in the directed-cycles paper. Zero intrinsic information and positive key for short violations require the separate classical arguments. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](R12.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](R12.pdf) with 5 pages. The [first technical paper](R12.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*A directed-cycle criterion for asymmetric flags*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-R12](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/R12), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
