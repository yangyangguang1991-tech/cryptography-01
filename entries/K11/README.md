# CRY-01-K11 · Rejection sampling and tree elimination

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

In the filtered four-letter XOR table give heavy matches mass $`c>0`$ and the two cross directions masses $`h,\ell`$. For one copy, every pair of filters with input-dependent rejection admits an erasing channel, chosen separately for that pair, exactly when $`h\ell\ge c`$. Under $`h\ell\ge c`$, at any length it suffices that one party's retained bit tensor admit a rooted tree of input positions for which every subtree unfolding has rank at most two. For the public discussion application we condition on the public transcript and use independent private random tapes. The separate entropy bound assumes the original symmetric source with $`x\ge\sqrt2`$.

## Scope

The complete local filtering manuscript covers rejection, both capacity constraints, tree elimination, transcript leakage and perturbations. Separate erasing channels for individual slices need not work jointly. The unrestricted high-noise two-way rate remains open. The equivalence concerns a single copy. Zero cross mass is ruled out before division. The tree condition at greater lengths is sufficient.

## Relation to prior work

Renner and Wolf introduced the four-letter candidate. We specialize the processing question of Khesin, Tung and Vedula to a filtered table. The rejection step and the elimination argument use the stated support constraints. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](K11.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](K11.pdf) with 11 pages. The [first technical paper](K11.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Rejection sampling and tree elimination*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-K11](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/K11), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
