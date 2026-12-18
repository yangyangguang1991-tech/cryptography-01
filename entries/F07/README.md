# CRY-01-F07 · Joint costs of near-zero privacy error and correctness

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

For $`k\ge2`$ and fixed $`0\le a<e<1`$, let $`L=1+\log(1/\delta)`$ and $`H=1+\log(1/\eta)`$ for correctness and honest simulation errors. Take $`0<\delta\le\delta_0<1/2`$ for fixed $`\delta_0`$, and $`H=\infty`$ at $`\eta=0`$. Count $`B=\max(s,T)`$ for verifier and simulator worst-case draw caps $`s,T`$. With two isolated classical provers who know their respective laws, the optimal common sample order is $`L+\min\{H,k^{2/3}L^{1/3}\}`$ for general inputs. The flat case, with each law uniform on an unknown support, replaces the last term by $`\sqrt{kL}`$.

## Scope

The result counts the larger of the verifier and simulator worst-case sample caps. The proof fixes the two distance thresholds and an upper bound below one half on the correctness error. Time and communication can increase.

## Relation to prior work

Canonne et al. supply the verification problem. Diakonikolas et al., Theorem 1.2, give the high-confidence sample order for ordinary closeness testing. We keep correctness and full-view simulation errors separate in a two-prover protocol. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](F07.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](F07.pdf) with 28 pages. The [first technical paper](F07.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Joint costs of near-zero privacy error and correctness*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-F07](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/F07), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
