# CRY-01-Q02 · Unrestricted physical success probabilities for finitely many keys

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

For a uniformly chosen key, the optimal physical probability of joint success is $`p_K=(1+1/\sqrt K)/2`$ for $`1\le K\le70`$. We give an attaining strategy and verify matching upper bounds by finite moment certificates.

## Scope

The fourth-level gap at 71 marks the end of this proof of physical equality. It supplies no physical violation at 71. At degree five Botteron proves equality through 76. The comparison leaves 77 through 178 unsettled. The trivial one-key case is treated separately.

## Relation to prior work

Botteron et al., Section 4.2 and Theorem 9, already prove the noiseless bound through seven keys. Conway's Theorem 1(1) explicitly extends their identity to noise. Botteron, Designolle and Fawzi report third-level numerical checks through forty. The claims for larger key counts rely on exact finite certificates. Botteron, Theorem 4.1 and Appendix B.2, gives equality through 76 keys, with degree-five squares for 71 through 76. Our fourth-level proof ends at 70. Combining the two bounds with the construction in CRY-01-Q01 leaves 77 through 178 undecided by this comparison. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](Q02.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](Q02.pdf) with 31 pages. The [first technical paper](Q02.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

The [additional calculation](proofs/reserve.py) runs with `python -B verify.py --supplementary`.

## Citation and rights

Yang-Guang Yang. [*Unrestricted physical success probabilities for finitely many keys*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-Q02](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/Q02), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
