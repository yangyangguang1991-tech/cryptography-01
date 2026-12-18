# CRY-01-F09 · Communication overhead from both complete random tapes

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

Fix $`0\le a<e<1`$, a constant verifier sample cap and targets $`0<s<c<1`$. Let $`R_n(u,v;\alpha)`$ be the maximum power against $`\mathrm{Bin}(n,v)`$ at size $`\alpha`$ under $`\mathrm{Bin}(n,u)`$. Set $`p=(1+a)/2`$, $`r=(1+e)/2`$, $`J=\min\{n:R_n(p,r;s)\ge c\}`$ and $`\Delta=c-R_{J-1}(p,r;s)`$. A single simulator for the given side must simulate its full prover view on every far pair to total variation error $`\delta+o(1)`$ with at most $`M`$ opposite samples for fixed $`M`$. For a fixed schedule, $`\Phi_M(\delta)<\Delta`$ forces at least $`J\log_2 k-O(1)`$ bits on the opposite link. Variable lengths require a joint condition.

## Scope

The statement permits separately selected classical strategies. Removing shared tape from the simulated view permits a roughly single-address construction. One link alone does not establish the sum.

## Relation to prior work

The verification problem is adapted from Canonne et al. The communication accounting includes the information exposed by the complete random tapes. Herman studies communication lower bounds for verifying distribution properties. The two separated provers and the specified transcript model matter here. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](F09.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](F09.pdf) with 101 pages. The [first technical paper](F09.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Communication overhead from both complete random tapes*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-F09](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/F09), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
