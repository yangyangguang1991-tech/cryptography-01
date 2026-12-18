# CRY-01-H03 · Hit counts and fractional covers of hidden sets

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

For a common background probability $`0\le q<1`$ and $`0<s<1`$, let $`t(s)`$ be the least null audit budget such that each fixed member is missed with probability at most $`s`$. With isolated holders, shared coins and exact simulation the minimum sum $`N`$ of the two caps for error at most $`s`$ satisfies $`t(s)\le N\le2(t(s)+1)`$ and has order $`\tau_f/(1-q)`$ at fixed error. Here $`\tau_f`$ is minimum fractional hitting weight.

## Scope

The cap formula concerns a single informed prover. One prover knows the entire member and sees only ordered messages, with the calls and their timing private. For $`0<q<1`$ and $`\tau\ge2`$, the minimum simulator cap achieving some worst-case null acceptance strictly below one is $`\lceil\tau/2\rceil`$. At $`\tau=1`$ it is zero. For two singleton alternatives with $`q=1/2`$, simulator cap one forces worst-case null acceptance at least $`1/2`$. Splitting the simulator law according to its query and applying weighted Cauchy--Schwarz yields this bound in the supporting paper. For a separate comparison, take three singleton alternatives at background probability one half. Strict soundness requires a simulator cap of two calls in the informed model. Isolation allows a simulator cap of one with worst null acceptance eleven twelfths. The budget is the minimum sum of caps at specified error. The separate strict comparison uses three singleton alternatives and counts simulator calls.

## Relation to prior work

We use a hidden-set formulation of the verification question. The fractional cover is the standard relaxation of a hitting-set problem. The sampling bound depends on the assumed null law. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](H03.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](H03.pdf) with 5 pages. The [first technical paper](H03.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

The [additional calculation](proofs/masked.py) runs with `python -B verify.py --supplementary`.

## Citation and rights

Yang-Guang Yang. [*Hit counts and fractional covers of hidden sets*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-H03](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/H03), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
