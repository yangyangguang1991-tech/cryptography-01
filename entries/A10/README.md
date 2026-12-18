# CRY-01-A10 · The constant-field conjecture in the secret-sharing appendix

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Independent rederivation**

We reprove a consequence of Proposition 6.1 of Adams and Hyde. Let $`q`$ be prime, $`d\ge1`$ divide $`q-1`$, and $`T`$ be transcendental over $`\mathbb F_q`$. For every monic $`f\in\mathbb F_q[X]`$ of degree $`d`$, the splitting field of $`f(X)-T`$ over $`\mathbb F_q(T)`$ has constant field $`\mathbb F_q`$.

## Scope

This deduction uses Adams and Hyde, Proposition 6.1, and Micheli, Propositions 3.1 and 3.3. The weighted bound applies to sufficiently large primes at fixed degree. We claim no priority.

## Relation to prior work

The geometric assertion is Conjecture 23 of Bogdanov and Chen in IACR ePrint 2026/2008. Adams and Hyde, Proposition 6.1, imply it at the first iterate. Micheli, Propositions 3.1 and 3.3, supplies the split-fibre and genus estimates. Chen and Mesnager give a related Laurent-series argument. We spell out the conversion to the weighted probability in Conjecture 12. No priority is claimed. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](A10.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](A10.pdf) with 7 pages. The [first technical paper](A10.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*The constant-field conjecture in the secret-sharing appendix*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-A10](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/A10), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
