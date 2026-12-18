# CRY-01-Q05 · Limiting values in general dimension and finite priors

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Bounds**

Our certificate places the limit of the nonincreasing uniform values in $`[17/32,0.543857349]`$. Botteron gives the stronger strict upper bound $`0.5437938734`$ on the limit. The same limit holds along every sequence of priors with largest atom tending to zero. A different estimate for arbitrary priors gives $`\omega(\pi)\le0.543858479`$ $`{}+1.96\max_i\pi_i`$.

## Scope

The limit is bounded, with no claim of attaining either upper estimate. The nonuniform statement alone gives the weaker limiting constant for diffuse priors. The transfer script and the originating dual are separate from the physical construction. The classical-flag extension requires conditional fairness and the original ciphertext at each supported key, sign and flag.

## Relation to prior work

Botteron et al. determine the first-level bound. Botteron, Designolle and Fawzi analyze its limit and higher relaxations. Here physical strategies and asymptotic estimates for diffuse priors have separate roles. Botteron, Proposition 5.1 and Theorem 5.2, gives the stronger uniform-limit upper bound $`0.5437938734`$ (strict). The diffuse-prior limit theorem here transfers this improvement to the same limit. It supplies no replacement intercept for the finite-prior estimate. The complementary-labels paper compares the local reflections from Appendix A. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](Q05.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](Q05.pdf) with 18 pages. The [first technical paper](Q05.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

[Additional check](proofs/flag.py) · Check the five-key flag example on twenty conditional states and ten averages.

## Citation and rights

Yang-Guang Yang. [*Limiting values in general dimension and finite priors*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-Q05](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/Q05), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
