# CRY-01-Q07 · Evidence and page map

The [reading copy](Q07.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1–2](Q07.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [3–6](Q07.pdf#page=3) | [065 · Two-sided bounds for collective measurements and a test at 179 anticommuting keys](papers/fixed-resource/main.pdf) | [TeX](papers/fixed-resource/main.tex) |
| [7–13](Q07.pdf#page=7) | [033 · A cubic measurement and a physical violation at 179 anticommuting keys](papers/cubic-measurement/main.pdf) | [TeX](papers/cubic-measurement/main.tex) |

## Exclusion and modification of a fixed resource at 179 keys

[Statement and model](Q07.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

The original state exclusion and the alternative score have different resources. Read the two arguments separately, then compare their input hashes and replay instructions.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Two-sided bounds for collective measurements and a test at 179 anticommuting keys](papers/fixed-resource/main.pdf) · [Source](papers/fixed-resource/main.tex)

   [1 Two-sided score estimates](Q07.pdf#page=3) · [2 Trial subspaces for the resource](Q07.pdf#page=4) · [3 Polynomial dependence on the numbers of sites and counts](Q07.pdf#page=4) · [4 Excluding a square of scales at 179 keys](Q07.pdf#page=5)

2. [A cubic measurement and a physical violation at 179 anticommuting keys](papers/cubic-measurement/main.pdf) · [Source](papers/cubic-measurement/main.tex)

   [1 Statement](Q07.pdf#page=7) · [2 A cubic rule](Q07.pdf#page=7) · [3 Physical realization](Q07.pdf#page=9) · [4 Exact verification](Q07.pdf#page=10)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations. Add `--deep` to include the extended reconstructions.

- [`cubic`](repro/cubic/) · [Saved output](repro/receipts/cubic/)
- [`physical`](repro/physical/)
- [`spectator`](repro/spectator/) · [Saved output](repro/receipts/spectator/)
- [`floating`](repro/floating/) · [Saved output](repro/receipts/floating/)

## Scope

The exclusion concerns the fixed resource, family and box. The new witness changes the state and measurement. Both computations were run from their own inputs. The floating-point cross-check is diagnostic.
