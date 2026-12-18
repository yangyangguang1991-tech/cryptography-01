# CRY-01-A08 · A conditional spectral bound for affine threshold functions

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Construction**

For independent coordinate retention with probability $`p`$, if every balanced sign in odd dimension obeys the revised Gaussian erasure bound for $`0<p<1/2`$, every affine threshold sign $`f`$ obeys $`W_0(f)+W_1(f)\ge 2/\pi`$. Here $`W_j`$ sums squared Walsh coefficients of degree $`j`$.

## Scope

The singleton weight alone does not determine the full erasure curve. The finite spectral comparison is restricted to the specified classes and cannot be used as a nine-variable optimum over all balanced signs. The executable examples check 20 affine lifts and 60 erasure comparisons. The implication is proved analytically and assumes the revised conjecture.

## Relation to prior work

Conjecture 2 of Kamath, Kumar and Manurangsi is the premise. Ivanisvili and Xie treat the original erasure problem. The target is the Benjamini–Kalai–Schramm conjecture, in the degree-zero-plus-one formulation of Fang and Wang, Conjecture 3. Only the implication is asserted. The tie-free homogenization is Fang and Wang, Observation 1 on page 11. The dimension-free target appears in O'Donnell's Conjecture 5.3. This implication concerns the constant alone. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](A08.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](A08.pdf) with 4 pages. The [first technical paper](A08.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

[Additional check](proofs/lifts.py) · Check the lift coefficients for twenty threshold functions and sixty exact erasure comparisons.

## Citation and rights

Yang-Guang Yang. [*A conditional spectral bound for affine threshold functions*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-A08](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/A08), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
