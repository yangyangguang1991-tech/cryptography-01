# CRY-01-F23 · Private simultaneous comparison with perfect transcript privacy

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Bounds**

Two senders each hold an $`n`$-bit integer. With a shared random tape hidden from the referee, one simultaneous message each gives comparison error below $`1/8`$ and exact transcript simulation from the true comparison bit. Each link and total encoding randomness have order $`n`$.

## Scope

Perfect transcript privacy coexists with nonzero decoding error. Ball, Podolskii and Prior, arXiv:2612.15483v1, consider a different multiparty one-bit-input setting. No zero-error optimum is asserted.

## Relation to prior work

Feige, Kilian and Naor introduced private simultaneous messages. Shinagawa et al. give a ternary comparison example. Ball et al. study general constructions. Our integer comparison allows decoding error while requiring exact transcript simulation. Applebaum et al. study communication in the private simultaneous message model. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](F23.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](F23.pdf) with 4 pages. The [first technical paper](F23.pdf#page=2) starts at PDF page 2.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

## Citation and rights

Yang-Guang Yang. [*Private simultaneous comparison with perfect transcript privacy*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-F23](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/F23), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
