# CRY-01-Q22 · Evidence and page map

The [reading copy](Q22.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](Q22.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–9](Q22.pdf#page=3) | [047 · An exchangeable moment certificate for the anticommuting guessing game](papers/exchangeable-obstruction/main.pdf) | [TeX](papers/exchangeable-obstruction/main.tex) |
| [10–14](Q22.pdf#page=10) | [046 · The structure of exchangeable limits in the anticommuting guessing game](papers/exchangeable-limits/main.pdf) | [TeX](papers/exchangeable-limits/main.tex) |
| [15–16](Q22.pdf#page=15) | [035 · A finite degree-six moment obstruction for anticommuting guessing strategies](papers/degree-six/main.pdf) | [TeX](papers/degree-six/main.tex) |
| [17–22](Q22.pdf#page=17) | [154 · Central spectral bounds and a one-sided tail factor in the anticommuting guessing game](papers/spectral-tail/main.pdf) | [TeX](papers/spectral-tail/main.tex) |
| [23–28](Q22.pdf#page=23) | [017 · Coherence between tail sectors in the anticommuting guessing game](papers/coherence/main.pdf) | [TeX](papers/coherence/main.tex) |
| [29–34](Q22.pdf#page=29) | [026 · Two complementary sources give a joint guessing probability of 17/32 for Clifford encryption](papers/complementary-labels/main.pdf) | [TeX](papers/complementary-labels/main.tex) |

## Commuting limits, tail algebras and degree-six constraints

[Statement and model](Q22.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

The spectral and degree-six restrictions are proved in the local papers. The orbit-upper suite reproduces the four checks of the limiting coefficient certificate. Run the inner verify.py from its own checks directory or use the entry wrapper.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [An exchangeable moment certificate for the anticommuting guessing game](papers/exchangeable-obstruction/main.pdf) · [Source](papers/exchangeable-obstruction/main.tex)

   [1 Game and statement](Q22.pdf#page=3) · [2 Shared labels and differences](Q22.pdf#page=4) · [3 The finite certificate](Q22.pdf#page=5) · [4 The physical game and nonuniform keys](Q22.pdf#page=6) · [5 A restriction on the two limiting averages](Q22.pdf#page=8) · [6 Reproducibility and scope](Q22.pdf#page=8)

2. [The structure of exchangeable limits in the anticommuting guessing game](papers/exchangeable-limits/main.pdf) · [Source](papers/exchangeable-limits/main.tex)

   [1 Two equivalent conventions](Q22.pdf#page=10) · [2 A decomposition by finite sets](Q22.pdf#page=10) · [3 A central bound and transition inequalities](Q22.pdf#page=11) · [4 A single-label model that fails to extend](Q22.pdf#page=13)

3. [A finite degree-six moment obstruction for anticommuting guessing strategies](papers/degree-six/main.pdf) · [Source](papers/degree-six/main.tex)

   [1 Statement](Q22.pdf#page=15) · [2 Replacing a scalar test parameter](Q22.pdf#page=15) · [3 Proof of the finite inequality](Q22.pdf#page=16) · [4 A finite obstruction](Q22.pdf#page=16)

4. [Central spectral bounds and a one-sided tail factor in the anticommuting guessing game](papers/spectral-tail/main.pdf) · [Source](papers/spectral-tail/main.tex)

   [1 Exchangeable star representations](Q22.pdf#page=17) · [2 Lifting a scalar variance bound](Q22.pdf#page=17) · [3 The scope of the optimisation](Q22.pdf#page=19) · [4 Reduction with a type I tail factor](Q22.pdf#page=20)

5. [Coherence between tail sectors in the anticommuting guessing game](papers/coherence/main.pdf) · [Source](papers/coherence/main.tex)

   [1 Setting and averaging](Q22.pdf#page=23) · [2 A coherent source representation](Q22.pdf#page=24) · [3 The two tails and spectral transitions](Q22.pdf#page=25) · [4 A one-label model and a strict separation of tests](Q22.pdf#page=26)

6. [Two complementary sources give a joint guessing probability of 17/32 for Clifford encryption](papers/complementary-labels/main.pdf) · [Source](papers/complementary-labels/main.tex)

   [1 Statement](Q22.pdf#page=29) · [2 A small guessing problem](Q22.pdf#page=30) · [3 Many peripheral systems](Q22.pdf#page=31) · [4 A stronger finite-size estimate](Q22.pdf#page=32) · [5 Legal channel and operator witness](Q22.pdf#page=33)

## Verification

[S040](proofs/vectors.py) · Reconstruct the coherent and projected vectors in an exact quartic number field.

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations. Add `--deep` to include the extended reconstructions.

- [`central`](repro/central/) · [Saved output](repro/receipts/central/)
- [`finite`](repro/finite/) · [Saved output](repro/receipts/finite/)
- [`basis`](repro/basis/) · [Saved output](repro/receipts/basis/)
- [`orbit-upper`](repro/orbit-upper/) · [Saved output](repro/receipts/orbit-upper/)

## Scope

A degree-six inequality excludes four projected moments from 523 keys onward. A distinct coherent vector supplies the formal score, which cannot be recovered from those four moments. For the uniform physical game the independent transfer bound in [CRY-01-Q23](https://github.com/yangyangguang1991-tech/cryptography-01/blob/main/entries/Q23/papers/transfer-moments/main.pdf) excludes the coherent score throughout the stated range.
