# CRY-01-K20 · Scope of harmonic tests

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Limitation**

For the four-letter source with finite $`x\ge1`$, put $`H=\tfrac{(\mathbb E[F\mid Z]+\mathbb E[G\mid Z])^2}{4\mathbb E[FG\mid Z]}`$ for positive scores. At one site $`\mathbb E\log H\ge0`$. At any length the harmonic inequality $`\mathbb E H\ge1`$ holds when one score factors over sites and the other is arbitrary. The logarithmic inequality fails even for two product scores. Each strengthening $`\mathbb E H^p\ge1`$ with $`0<p<1`$ also has counterexamples.

## Scope

Counterexamples to a stronger test do not settle the harmonic inequality for arbitrary positive functions. The fractional exponent range excludes both endpoints. At $`x=1/2`$ and $`F=G=(1,1,2,2)`$ the shared and private labels give $`H=9/10`$ and $`9/8`$ with probabilities $`2/3`$ and $`1/3`$. Thus $`\mathbb E H=39/40<1`$, illustrating the importance of the parameter range.

## Relation to prior work

Renner and Wolf introduced the four-letter candidate. The underlying problem is the binarization question of Khesin, Tung and Vedula. We analyze a restricted family of harmonic tests and the information certified by that family. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](K20.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](K20.pdf) with 30 pages. The [first technical paper](K20.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

The [additional calculation](proofs/example.py) runs with `python -B verify.py --supplementary`.

## Citation and rights

Yang-Guang Yang. [*Scope of harmonic tests*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-K20](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/K20), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
