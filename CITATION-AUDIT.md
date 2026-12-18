# CRY-01 · Citation and attribution review

[Attribution by entry](PRIOR-WORK.md) · [Source details](references.csv) · [Citation locations and source records](CITATION-AUDIT.json) · [A03 comparison](entries/A03/COMPARISON.md)

## How to read the evidence

The unit of comparison is a claim under explicit hypotheses. An earlier theorem can imply a statement even if it uses a different vocabulary. A result in a more restrictive model needs an argument to cover a larger class. An exact recomputation of a known optimum is evidence for that optimum. It carries no implication about who found it first.

The [register](PRIOR-WORK.md) describes the role of the principal works for each of the 118 entries. It covers 84 principal records and 308 entry–work pairs. The detailed technical bibliographies include additional sources. In the machine-readable index, look up a short identifier in `entry_comparisons`, then use `entry_documents` and `documents` to find the TeX file, bibliography key, bibliography line, citation lines and links. A technical paper can occur in several independent folders. The index lists every local copy. Bibliographic items are counted once per distinct manuscript.

| Check | Result |
| --- | ---: |
| Distinct TeX documents | 297 |
| External bibliography items | 664 |
| Links to local papers in entry bibliographies | 384 |
| Internal items in technical bibliographies | 102 |
| Distinct external URL targets including page fragments | 201 |
| Document and external target pairs checked against PDF annotations | 1023 |
| Distinct comparison PDFs identified by SHA-256 | 101 |
| Undefined citations, unused items or duplicate keys within a document | 0 |
| External TeX targets missing from the corresponding PDF | 0 |

## Scope of the literature comparison

The search followed author, title, problem, method and theorem references through arXiv, IACR ePrint, ECCC, conference and journal records, DOI metadata, repositories, archived copies and author pages. The `external` table records which evidence accompanies each target. Of the 201 exact targets, 172 have an identified comparison PDF, 21 have bibliographic records, six have online documents or archive records and two point to code. Page fragments and landing pages can refer to the same work. The counted URLs are neither a publication count nor a count of independent results. Metadata establishes bibliographic identity only. Access to a PDF refers to the identified version, without implying that every page of every external work was refereed. A link check tests the compiled destination. It cannot guarantee continued external availability.

### Comparisons affecting attribution

- [A03](entries/A03/COMPARISON.md) separates the ordinary four-symbol upper bound in [Bogdanov and Chen, Theorem 1](https://opencryptology.org/2026/2008.pdf#page=2), their anonymous bound and the ordered three-of-four exclusion. The two local computations address the latter.
- [A10](entries/A10/REVIEW.md) uses [Adams and Hyde, Proposition 6.1](https://arxiv.org/pdf/2504.13028v1#page=50) and [Micheli, Propositions 3.1 and 3.3](https://arxiv.org/pdf/1806.11492v2#page=6). It relates the number of distinct split fibres to the weighted quantity in the [ePrint version of Conjecture 12](https://opencryptology.org/2026/2008.pdf#page=6).
- [Q02](entries/Q02/REFERENCES.md) and [Q03](entries/Q03/REFERENCES.md) credit [Botteron et al.](https://quantum-journal.org/papers/q-2026-07-08-2157/pdf/#page=17) for the noiseless range through seven keys. The [Conway preprint](https://doi.org/10.5281/zenodo.25157931) adds a noisy comparison. The discussion separates physical success from the levels of the moment relaxation and from [Proposition 5.14](https://arxiv.org/pdf/2607.28602v2#page=22) and [computational results](https://arxiv.org/pdf/2607.28602v2#page=24).
- [F01](entries/F01/REFERENCES.md), [F12](entries/F12/REFERENCES.md) and [F22](entries/F22/REFERENCES.md) distinguish [arXiv Theorem 5.7](https://arxiv.org/pdf/2611.26951v1#page=23) from [ECCC revision 2](https://eccc.weizmann.ac.il/report/2025/199/revision/2/download/). The problem numbers, promises and simulation statements are version dependent.
- [F16](entries/F16/REFERENCES.md) rederives the complementary form of [Wästlund, Example 4.2](https://www.math.chalmers.se/~wastlund/coinFlip.pdf). [Q30](entries/Q30/REFERENCES.md) states a literature corollary. [R03](entries/R03/REFERENCES.md) reformulates the published rectangle criterion.
- [L01](entries/L01/REFERENCES.md) credits the two- and three-player binary cases, including [Theorem C.6](https://arxiv.org/pdf/2211.06456v2#page=33). Its extension keeps a single common binary target. [K10](entries/K10/REFERENCES.md) credits the original three-letter source separately from its later conjectural treatment.

- [R10](entries/R10/REFERENCES.md) derives the correspondence with Badziąg et al. after partial transposition and applies the triangle-free criterion of Singh. The projected separable decompositions have a separate, class-preserving hypothesis.

The first edition makes no general claim of historical priority. The literature search cannot exclude unindexed precedents, alternate formulations or work unavailable to the reviewer. Each entry remains open to independent mathematical examination. Collection references identify the paper or supporting material by a link and omit publication dates. External dates distinguish editions.


The source comparison records preserve the documented retrieval dates of the reference edition. For this edition the citation keys, cited lines, URLs, PDF annotations and local paths were recomputed. These checks do not amount to a new search of all external publications.


The [K10 comparison](entries/K10/REFERENCES.md) identifies the earlier Example 3 of Gisin and Wolf. In the Pauli encoding comparison, [Definitions 5.11 and 5.12](https://arxiv.org/pdf/2607.28602v2#page=21), [Proposition 5.14](https://arxiv.org/pdf/2607.28602v2#page=22) and the [numerical comparisons](https://arxiv.org/pdf/2607.28602v2#page=24) have separate locations.

[Conway, Theorem 1(1)](https://doi.org/10.5281/zenodo.25157931) includes the noiseless range from two through seven keys. [Q02](entries/Q02/REFERENCES.md) and [Q03](entries/Q03/REFERENCES.md) distinguish this overlap from the finite range extension and the degree thresholds. The archived PDF and the public author copy used for comparison have identical SHA-256 digests.

## Two comparisons that delimit the claims

[Botteron, Theorems 3.1, 4.1 and 4.2](https://arxiv.org/abs/2612.27196v1) gives the same local score, equality through 76 and violations from 205. [Q01](entries/Q01/REFERENCES.md) compares the local reflection tables directly. Relative to that version, the witnesses here also cover 179 through 204. Combining the cited results places the first violating key count between 77 and 179 inclusive. Neither endpoint is claimed to be the first violation. [Q03](entries/Q03/README.md) separates degree cutoffs from physical equality. [Q05](entries/Q05/README.md) distinguishes the stronger limiting upper bound from the finite-prior estimate.

For [R12](entries/R12/README.md), [Tomar, Lemmas 6.3 and 7.4](https://www.mefyi.com/papers/ppt2-qutrit-twirls/) imply the separability criterion in rank one. The proofs about classical degradation and short cycles are separate. These comparisons attach conclusions to particular public manuscripts and make no claim to exhaustive priority.
 
## Specific comparisons

In [A08](entries/A08/REFERENCES.md), the dimension-free target is [O'Donnell, Conjecture 5.3](https://arxiv.org/pdf/2105.10386#page=115). The erasure premise remains conditional. The homogenization is credited to Fang and Wang.

In [Q22](entries/Q22/README.md) and [Q23](entries/Q23/README.md), the stronger finite comparisons apply [Botteron, Theorem 4.1](https://arxiv.org/pdf/2612.27196v1#page=8). The local certifications at larger key counts give separate checks of specific moment methods.
