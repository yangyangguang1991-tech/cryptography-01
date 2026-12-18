# CRY-01-R07 · Computability of the critical noise for a fixed number of words

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Reduction**

For the four-letter XOR source and nonnegative local filter weights, fix $`m\ge2`$ and bound the number of distinct words used on a specified side across its two logical filters by $`m`$. The restricted positivity set is $`[0,\xi_m)`$, with a computable threshold, real algebraic when finite. In particular $`\xi_2=\xi_3=\sqrt2`$.

## Scope

The finite reduction is needed before elimination. The unrestricted endpoint is $`\sup_m\xi_m`$, since any finite witness uses finitely many words. Computability or algebraicity of the supremum does not follow.

## Relation to prior work

Renner and Wolf introduced the four-letter example. We use the finite-block positivity question of Gohari, Günlü and Kramer. Bounding the support of the filters on one side gives the parameter in the decision procedure. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](R07.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](R07.pdf) with 8 pages. The [first technical paper](R07.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Computability of the critical noise for a fixed number of words*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-R07](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/R07), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
