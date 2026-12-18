# CRY-01-Q10 · Asymptotically optimal bounds with a dimension constraint on one side

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Bounds**

In the fair encryption game, let one receiver have total dimension at most $`b`$, including readable classical records, and leave the other unrestricted. If $`b\ge2`$ eventually and $`b^2\log b=o(\sqrt K)`$, the optimal uniform joint bias $`2\omega_K-1`$ is $`(1+o(1))/\sqrt K`$. At $`b=1`$ it is exactly zero for every $`K`$.

## Scope

The upper bound also holds with a free referee state. In that model a top eigenstate and constant answers attain the benchmark even at dimension one. In encryption, any input-dependent classical flag contributes to the dimension. Dimension counts every readable flag. In the scalar fair-input case optimal bias vanishes even though deliberately opposite answers have negative bias.

## Relation to prior work

We consider the joint guessing problem of Botteron et al. with an explicit restriction on one receiver's dimension. This restriction must be retained when taking limits. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](Q10.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](Q10.pdf) with 22 pages. The [first technical paper](Q10.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

The [additional calculation](proofs/example.py) runs with `python -B verify.py --supplementary`.

## Citation and rights

Yang-Guang Yang. [*Asymptotically optimal bounds with a dimension constraint on one side*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-Q10](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/Q10), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
