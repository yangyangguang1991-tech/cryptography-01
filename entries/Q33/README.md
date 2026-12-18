# CRY-01-Q33 · Rational reflections on the original ciphertext

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Construction**

An isometric distribution channel uses the original ciphertext and one parity phase. Two rational reflection blocks of order 48 attain $`17/32`$ for every key and bit. For $`K\ge218`$ a four-moment refinement gives at least $`17/32+4/(7K)`$.

## Scope

This is a shorter realization of the same candidate counterexample family. The block order 48 excludes the ciphertext and other registers. The refined inequality here does not account for the distinct 179-key witness.

## Relation to prior work

The target is the inequality in Botteron et al., Conjecture 1. The rational construction is evaluated in the original ciphertext model. Other encryption protocols obey their own security definitions. Botteron gives the same pointwise $`17/32`$ score in Theorem 3.1 and violations from 205 keys in Theorem 4.2. Our focus is the real rational implementation and its four-moment correction. We claim no priority for a counterexample. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](Q33.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](Q33.pdf) with 20 pages. The [first technical paper](Q33.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

[Additional check](proofs/layers.py) · Repeat the 6,186 finite restrictions in Q31 using a self-contained local copy.

## Citation and rights

Yang-Guang Yang. [*Rational reflections on the original ciphertext*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-Q33](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/Q33), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
