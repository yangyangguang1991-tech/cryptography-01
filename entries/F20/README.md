# CRY-01-F20 · Optimal risk for a fixed comparison prior

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

For two explicitly specified coordinate priors, the optimal Bayes error with a hard budget of $`S`$ adaptive queries equals one half of the expected minimum of two likelihoods under the fair reference law. The hypotheses have equal prior, and each hidden sign is drawn once and retained. At $`a=1`$ the two ports have disjoint supports conditional on the signs, yet the hypotheses can have overlapping observation laws. At this endpoint the error is $`\frac12\mathbb E[2^{J-T}]`$, where $`T`$ counts core records and $`J`$ counts occupied boxes.

## Scope

The proof specifies a fixed equal-prior experiment with retained independent signs. The risk is for this experiment only. The finite calculations test its formulas. No unrestricted minimax or priority claim is made.

## Relation to prior work

The sampling problem of Canonne et al. motivates the experiment. We compute Bayes risk for a particular pair of priors and do not identify it with unrestricted minimax risk. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](F20.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](F20.pdf) with 5 pages. The [first technical paper](F20.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Optimal risk for a fixed comparison prior*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-F20](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/F20), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
