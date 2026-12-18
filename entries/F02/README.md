# CRY-01-F02 · Separate sample budgets for a malicious verifier and a simulator

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

Use $`M`$ for the sample cap on honest and deviating verifiers and $`S`$ for the simulator. For fixed thresholds, decision error in $`(0,1/8]`$ and simulation error in $`[0,1/8]`$, $`S=\Omega(M)`$. For $`0<a<e<1`$ also $`S=\Omega(\min\{\tfrac{k}{\log(2+M)},\tfrac{k^2}{M^2}\})`$. For $`a=0<e<1`$ also $`S=\Omega(k/\sqrt M)`$.

## Scope

Classical capped verifier, $`k\ge3`$, positive correctness error and possibly zero simulation error. The disjoint endpoint requires its own argument. This is a farness-specific tradeoff.

## Relation to prior work

Canonne et al., Open Problem 2, ask about verifier privacy beyond the honest model. Bhattacharya and Valiant study unequal sample sizes, and Jiao, Han and Weissman study distance estimation. We distinguish the sample caps of the deviating verifier and simulator. Goldreich, Herman and Rothblum consider a different access model with a single prover. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](F02.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](F02.pdf) with 66 pages. The [first technical paper](F02.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Separate sample budgets for a malicious verifier and a simulator*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-F02](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/F02), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
