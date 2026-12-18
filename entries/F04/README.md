# CRY-01-F04 · Communication near optimal honest-verifier privacy

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

For fixed $`0<a<e<1`$, $`0<s<c<1`$ and sufficiently large fixed sample cap $`m`$, approaching optimum honest simulation error costs $`(2n+o(1))\log_2 k`$ worst-case bits as $`k`$ grows. Here $`n=m`$ unless the boundary randomization permits the deletion of one trial, as specified below. We require $`B_m(s)>c`$ and the finite inequalities in the supporting communication proof, including its test for a randomized boundary. They hold for all sufficiently large $`m`$ in this interior range. The converse allows a single sampling simulator with worst-case budget $`o(\sqrt{k})`$. The construction uses at most $`n`$ simulator draws. Both communication schedules count all transmitted bits and expose no free timing information.

## Scope

The converse uses fixed local algorithms at each alphabet size. For classical strategies selected separately for each far pair, it requires a simulator on each side using the local law and a constant number of opposite samples. Both full-tape simulation errors, including shared coins, must vanish. The endpoint $`a=0`$ requires separate conditions.

## Relation to prior work

The farness verification task is from Canonne et al. The communication bounds below are conditional on a specified level of honest-verifier privacy. Herman studies communication lower bounds for verifying distribution properties. The two separated provers and the specified transcript model matter here. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](F04.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](F04.pdf) with 91 pages. The [first technical paper](F04.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Communication near optimal honest-verifier privacy*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-F04](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/F04), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
