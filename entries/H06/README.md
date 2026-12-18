# CRY-01-H06 · Layered sets, local balance and adaptive recursion

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

For a forced-one family ordered by inclusion, assume all minimal members are on level one and every cover joins consecutive levels. Assume that members at the same level have equal size. With a common port parameter, local balance then permits an exact scalar survival recursion. This covers a single maximal member with regular layers and extends to a prefix-dependent recursion for asymmetric families. The one-step retention probability from level $`j`$ to a random child is $`n_{j-1}/n_j`$ for an individual port, where $`n_j`$ is the common member size.

## Scope

Local balance suffices for the displayed formula. Without it, a different scalar recursion can still exist. For a five-port root with children $`\{1,2\}`$, $`\{1,3\}`$ and $`\{4,5\}`$ the retention probabilities at ports one and four sum to one and cannot both equal $`2/5`$. Uniformly choosing between these two ports nevertheless gives survival probability $`1/2`$ conditional on a zero at the root, as proved in the accompanying chain analysis. The scalar balance hypothesis includes equal cardinalities within each level. Equal port marginals alone do not give this condition.

## Relation to prior work

Sample-based verification motivates the model. Local balance suffices for the size-based layer formula. Other priors can permit different scalar recursions. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](H06.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](H06.pdf) with 12 pages. The [first technical paper](H06.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

The [additional calculation](proofs/example.py) runs with `python -B verify.py --supplementary`.

## Citation and rights

Yang-Guang Yang. [*Layered sets, local balance and adaptive recursion*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-H06](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/H06), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
