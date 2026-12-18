# CRY-01-Q32 · Direct Clifford encoding and storage for coherent branches

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

In the designated coherent-branch encoding a separate shift register is unnecessary. Write $`b\ge1,c\ge1/2`$ for base-two log support-dimension budgets per key. Take the largest $`x\in[0,1/2]`$ satisfying $`1+H_2(x)\le b`$ and $`1/2+x+H_2(x)\le c`$. For these budgets the optimal limiting score in this encoding is $`\tfrac{31+\sqrt{1+32x(1-x)}}{64}`$.

## Scope

At $`x=1/2`$ the limiting expression is exactly $`17/32`$. The finite-key strict gain may tend to zero. This is a storage curve for the fixed representation and decoder, counted on full-rank spin input.

## Relation to prior work

The encoding and moment framework follows Botteron and coauthors. The storage analysis restricts the admissible branch states and counts the specified local registers. The local data agree with Botteron's Appendix A as detailed in the complementary-labels paper. The memory statement here measures the actual supports in the specified encoding. Equivalence of the tables alone supplies no dimension converse. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](Q32.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](Q32.pdf) with 17 pages. The [first technical paper](Q32.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

[Additional check](proofs/layers.py) · Repeat the 6,186 finite restrictions in Q31 using a self-contained local copy.

## Citation and rights

Yang-Guang Yang. [*Direct Clifford encoding and storage for coherent branches*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-Q32](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/Q32), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
