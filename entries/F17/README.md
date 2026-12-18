# CRY-01-F17 · Single-prover parallel repetition and arbitrary rewards

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

One classical prover answers independent finite tests in parallel. For any coordinatewise nondecreasing reward the optimum is obtained by independent optimal play. For general rewards the stated inclusions hold for every collection of independent tests with the given acceptance intervals. Both bounds are sharp across such collections.

## Scope

Independence of verifier experiments and the single-prover model matter. General rewards require the full set comparison. This argument does not solve multiprover parallel repetition.

## Relation to prior work

Molina and Watrous study hedging in independently administered tests. Artstein gives the random-selection criterion. We use a single classical prover and ask which outcome laws and payoffs follow from individual acceptance intervals. Canonne et al. motivate the verification setting. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](F17.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](F17.pdf) with 5 pages. The [first technical paper](F17.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Single-prover parallel repetition and arbitrary rewards*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-F17](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/F17), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
