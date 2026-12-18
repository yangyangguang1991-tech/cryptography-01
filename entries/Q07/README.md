# CRY-01-Q07 · Exclusion and modification of a fixed resource at 179 keys

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Limitation**

At $`K=179`$ the fixed-state fourth-moment polynomial on the two-scale box is bounded above by $`0.537312762906904<p_{179}`$. A different state and a cubic spectral-sign readout give a physical lower score of $`0.537376682259633>p_{179}`$.

## Scope

The exclusion concerns the fixed resource, family and box. The new witness changes the state and measurement. Both computations were run from their own inputs. The floating-point cross-check is diagnostic.

## Relation to prior work

We use the reference probability in Conjecture 1 of Botteron et al. The two calculations concern distinct resources. The exclusion for one resource does not bound all physical strategies. Botteron establishes violations from 205 keys in Theorem 4.2. Our fixed-resource comparison at 179 keys and the exclusion for the original box have separate hypotheses. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](Q07.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](Q07.pdf) with 13 pages. The [first technical paper](Q07.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Exclusion and modification of a fixed resource at 179 keys*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-Q07](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/Q07), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
