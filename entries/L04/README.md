# CRY-01-L04 · Finite cutoffs under general classical noise

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

For a finite observation alphabet, use vertices $`(j,x)`$ indexed by player $`j`$ and local observation $`x`$. Join vertices appearing together in each positive-probability tuple. Let $`C`$ be the common component and $`S`$ the hidden sign. For at least two players assume each local observation in each component permits both signs. For all sufficiently large $`n`$ with independent and identically distributed copies, the common parity success is $`(1+(\mathbb E|\mathbb E[S\mid C]|)^n)/2`$.

## Scope

Under the stated support assumptions the eventual success equals one half exactly when $`\mathbb E[S\mid C]=0`$ almost surely. Indeed $`\mathbb E|\mathbb E[S\mid C]|`$ vanishes exactly then. If both players observe the same fair bit independent of the fair target, there are two components and the success is one half for every length. Deterministic components can instead be handled by conditioning on their locations.

## Relation to prior work

The discrimination question follows Majenz et al. and Escolà-Farràs et al. The proof uses the common-component structure studied by Witsenhausen together with the stated local support hypotheses. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](L04.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](L04.pdf) with 4 pages. The [first technical paper](L04.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

The [additional calculation](proofs/example.py) runs with `python -B verify.py --supplementary`.

## Citation and rights

Yang-Guang Yang. [*Finite cutoffs under general classical noise*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-L04](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/L04), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
