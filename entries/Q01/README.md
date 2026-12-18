# CRY-01-Q01 · A physical counterexample to the universal anticommuting encryption bound

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Candidate answer**

For each finite anticommuting family with $`K\ge2`$, a physical distribution channel followed by two separated measurements attains $`17/32`$ on each key and bit. The combined constructions give a candidate counterexample to the uniform bound of Botteron et al., Conjecture 1, for every $`K\ge179`$.

## Scope

The smallest violating key count lies between 77 and 179 inclusive. Its exact location and the exact limiting score remain open. The claim concerns one candidate for unclonable encryption.

## Relation to prior work

Botteron et al. formulate the joint guessing bound in Conjecture 1. The constructions studied by Bhattacharyya, Broadbent and Culf and by Ananth, Ragavan and Sahai address the wider encryption problem. The candidate violation here concerns a specific family of Clifford encodings. Botteron, Designolle and Fawzi and Ragavan also study Pauli encodings. Botteron proves the $`17/32`$ score and violations for $`K\ge205`$ in Theorems 3.1 and 4.2. Appendix A agrees with the local data here after the transformations given in the complementary-labels paper. Relative to that version, the additional finite range covered here is $`179\le K\le204`$. Combining our witness with his Theorem 4.1 places the first violation in $`[77,179]`$ inclusive. Its exact location is unknown. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](Q01.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](Q01.pdf) with 56 pages. The [first technical paper](Q01.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

[Additional check](proofs/layers.py) · Repeat the 6,186 finite restrictions in Q31 using a self-contained local copy.

## Citation and rights

Yang-Guang Yang. [*A physical counterexample to the universal anticommuting encryption bound*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-Q01](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/Q01), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
