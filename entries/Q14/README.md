# CRY-01-Q14 · Nonuniform keys and collision parameters

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

For a known prior $`\pi`$, set $`r=\|\pi\|_2`$. The first real Gram relaxation has value $`(1+r)/2`$ exactly when $`\sum_{i:\pi_i>0}\pi_i/(r+\pi_i)\le2`$. This criterion suffices for physical equality. Fixing $`r`$ alone need not specify the prior.

## Scope

A shared collision probability does not give a classification of all physical values. Pairwise restrictions on the receiver measurements give a separate optimization. A moment upper bound requires an attaining strategy for equality. Failure of the criterion establishes a gap only in the relaxation. The classical-flag extension requires conditional fairness and the original ciphertext at each supported key, sign and flag.

## Relation to prior work

Botteron et al. analyze the uniform level-one problem. We consider a known prior and distinguish optimization of a moment relaxation from attainability by measurements. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](Q14.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](Q14.pdf) with 12 pages. The [first technical paper](Q14.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

The [additional calculation](proofs/example.py) runs with `python -B verify.py --supplementary`.

[Additional check](proofs/flag.py) · Verify the conditional-state restriction in the classical flag example.

## Citation and rights

Yang-Guang Yang. [*Nonuniform keys and collision parameters*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-Q14](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/Q14), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
