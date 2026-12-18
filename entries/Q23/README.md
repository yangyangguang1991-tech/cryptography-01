# CRY-01-Q23 · Local changes, transfer between subgames and disagreement bounds

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Limitation**

The collection of local tests gives restrictions from subgames, single-key readout changes, simultaneous changes and receiver disagreement. A separate odd-copy parity representation preserves the score when the copies share a key and the sign string is uniform conditional on its product.

## Scope

These necessary conditions do not characterize global optimality. The parity sign is positive at even length. Numerical failure to improve a local strategy supplies no proof. Independent keys or a nonuniform law within a parity class require a separate argument.

## Relation to prior work

The reference game is due to Botteron et al. Local perturbations and transfer between key sets supply necessary conditions and bounds for specified subproblems. We apply the subset bound to Botteron's Theorem 4.1 at 76 keys. His Theorem 5.2 gives the stricter asymptotic comparison. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](Q23.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](Q23.pdf) with 21 pages. The [first technical paper](Q23.pdf#page=3) starts at PDF page 3.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

The [additional calculation](proofs/endpoint.py) runs with `python -B verify.py --supplementary`.

## Citation and rights

Yang-Guang Yang. [*Local changes, transfer between subgames and disagreement bounds*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-Q23](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/Q23), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
