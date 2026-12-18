# CRY-01-A03 · References

## Relation to prior work

We use weak privacy in the sense of Beimel and Franklin. Beimel et al. discuss large thresholds. In the ePrint version of Bogdanov and Chen, Theorem 1 supplies the ordinary four-symbol upper bound, whereas Proposition 7 assumes anonymity and at least five parties. Section 6 reports plain six-party searches. Our ordered four-party exclusion is certified separately. The polynomial construction uses Shamir interpolation. We claim no priority for these bounds.

## Principal references

- Andrej Bogdanov, Yanbo Chen. [*New Imperfect High Threshold and Slice Secret Sharing Schemes*](https://doi.org/10.1007/978-3-032-43588-0_2). TCC 2026, LNCS 17191, 38–59. [IACR ePrint 2026/2008](https://eprint.iacr.org/2026/2008), [Theorem 1](https://opencryptology.org/2026/2008.pdf#page=2), [Proposition 7](https://opencryptology.org/2026/2008.pdf#page=3), [Sections 5 and 6](https://opencryptology.org/2026/2008.pdf#page=12), [Anonymous search program](https://github.com/yanbo-chen/search-for-weak-threshold-secret-sharing/blob/299538d188e24478663106adfec58b2b32b23bb8/awptss.py).
- Amos Beimel, Matthew Franklin. [*Weakly-Private Secret Sharing Schemes*](https://doi.org/10.1007/978-3-540-70936-7_14). TCC 2007, 253–272. [Definition 3](https://www.cs.bgu.ac.il/~beimel/Papers/BFTCC.pdf#page=6).
- Amos Beimel, Yuval Ishai, Eyal Kushilevitz, Hanjun Li. [*Cryptography with Weak Privacy*](https://eprint.iacr.org/2025/1978). IACR ePrint 2025/1978, p. 7.
- Adi Shamir. [*How to Share a Secret*](https://doi.org/10.1145/359168.359176). Communications of the ACM 22 (1979), 612–613.

For the full bibliographies, see the manuscripts in the [evidence map](EVIDENCE.md). The source notes and comparison results retain their individual scopes. See [external notices](THIRD_PARTY.md).

## Comparison with the full preprint

The [source comparison](COMPARISON.md) identifies the applicable theorems and the direction of the restriction argument. The [independent ordered search](repro/sharing/support_search.py) and [its output](repro/receipts/sharing/support_search.py.txt) supplement the proof-tree verification. Both computations are explained in the [technical manuscript](papers/ternary-obstruction/main.pdf#page=2).

## Offline use

The [page map](EVIDENCE.md) links to the local proof texts. The repository URLs use the intended publication paths of this edition. An entry can be checked offline after its stated software dependencies are available.
