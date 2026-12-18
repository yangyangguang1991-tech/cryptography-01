# CRY-01-F05 · Finite-communication feasibility and obstructions to equality

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

For $`0\le a<e<1`$ and $`0<s<c<1`$, there exist finite classical communication trees at sample budget $`m`$, one for each alphabet size $`k`$, that meet near acceptance at most $`s`$ and far acceptance at least $`c`$ on general alphabets exactly when $`c<B_m(s)`$. For each $`k`$ the same local honest rules apply to every input pair, each rule using only its own distribution and allowed randomness.

## Scope

The attainable binary testing curve alone cannot settle equality on general alphabets. The entangled extension requires input-independent initial resources and the stated soundness model. If strategies can depend on the pair, take $`a=0`$, $`e=s=1/2`$, $`m=1`$. A prover can hardwire a maximum-posterior source table and guess the origin of a fair mixture draw. Near identical laws give success $`1/2`$ against any table, and far success is at least $`3/4=B_1(s)`$. This removes the strict boundary in that example.

## Relation to prior work

We use the sampling model of Canonne et al. Finite transcript counts enter through additional constraints on the possible simulations. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](F05.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](F05.pdf) with 66 pages. The [first technical paper](F05.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Finite-communication feasibility and obstructions to equality*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-F05](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/F05), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
