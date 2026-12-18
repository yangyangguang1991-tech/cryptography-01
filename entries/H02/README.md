# CRY-01-H02 · Exact asymptotics and computable constants for hidden chains

Information and Computation: Classical and Quantum · **Cryptography, Volume I**

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · First edition v1.0.0

## Statement

**Scoped result**

For a fixed finite nonempty family of nonempty forced-one sets and fixed independent background probabilities $`0<q_i<1`$, the hidden-chain survival optimum has the asymptotic form $`C v^D\rho^v(1+o(1))`$. The base is $`\rho=\max_S\min_{i\in S}q_i`$. Among 368 specified three-port games, mixtures of stationary policies attain the optimum leading coefficient in 367. In the exceptional game a change on the final query suffices.

## Scope

The rational-coefficient and finite-computability conclusions concern rational backgrounds in this model. A finite description at each fixed prior does not give one finite payoff matrix valid simultaneously for all priors. C061 covers 236 of the 368 specified three-port games. A separate calculation here covers all 368, including the other 132. No classification over all background parameters follows.

## Relation to prior work

The verification setting motivates the model. We study the asymptotic constants for a fixed family and specify when rationality of the input data is required. [Bibliographic details](REFERENCES.md)

## Read and check

Read the [complete PDF](H02.pdf) or extract this folder and open the [offline reader](reader.html#README.md) for typeset mathematics. Source links show the TeX file.

[Critical step and boundary cases](REVIEW.md) · [Verification record](CHECKS.json)

- [Entry manuscript](article.pdf) and [pdfLaTeX source](article.tex)
- [Full reading copy](H02.pdf) with 15 pages. The [first technical paper](H02.pdf#page=5) starts at PDF page 5.
- [Evidence and page map](EVIDENCE.md) and [reproduction instructions](REPRODUCE.md)
- [Review notes](REVIEW.md) and [comparison sources](REFERENCES.md)
- [File checksums](SHA256SUMS.json) and [provenance](PROVENANCE.json)

Use `python -B verify.py` in the extracted folder to verify its contents. Run `python -B verify.py --replay` for the routine checks. The [local guide](REPRODUCE.md) explains supplementary calculations, dependencies and their scope.

The [additional calculation](proofs/three_port.py) runs with `python -B verify.py --supplementary`.

## Citation and rights

Yang-Guang Yang. [*Exact asymptotics and computable constants for hidden chains*](article.pdf). [Cryptography, Volume I](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main), [CRY-01-H02](https://github.com/yangyangguang1991-tech/cryptography-01/tree/main/entries/H02), first edition v1.0.0. [Citation metadata](CITATION.cff).

[CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers the manuscript and original project data. [MIT](LICENSES/MIT.txt) covers code. See [rights and disclosures](RIGHTS.md) and [external notices](THIRD_PARTY.md).
