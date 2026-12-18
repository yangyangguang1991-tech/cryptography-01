# CRY-01-Q19 · Evidence and page map

The [reading copy](Q19.pdf) opens with the statement and its scope. The page numbers below count from the first page of that file. Each paper also has its own PDF and source.

| Reading pages | Manuscript | Source |
| --- | --- | --- |
| [1](Q19.pdf#page=1) | [Entry article](article.pdf) | [TeX](article.tex) |
| [2–4](Q19.pdf#page=2) | [119 · Two sharp bias regions for anticommuting measurements](papers/prediction-balls/main.pdf) | [TeX](papers/prediction-balls/main.tex) |

## Several receivers and the nonsignalling relaxation

[Statement and model](Q19.pdf) · [Local calculations](REPRODUCE.md) · [Entry guide](README.md) · [Mathematical review](REVIEW.md)

The example checks positivity in Clifford coordinates and every one-site marginal identity for two complete question tables with four receivers.

## Proof texts

The article states the claim and its assumptions. Read it together with the following local manuscripts. Numbered section links below open the corresponding pages of the reading copy. The review identifies the conclusions relevant here. References to standard theorems and published results remain scholarly citations.

1. [Two sharp bias regions for anticommuting measurements](papers/prediction-balls/main.pdf) · [Source](papers/prediction-balls/main.tex)

   [1 One receiver](Q19.pdf#page=2) · [2 Several receivers without signalling](Q19.pdf#page=4)

## Verification

Run `python -B verify.py --strict` to verify inventory and file hashes. Run `python -B verify.py --rebuild` to build the sources in this directory. The [command table](REPRODUCE.md) lists inputs, dependencies and saved outputs. Use `python -B verify.py --replay` for routine calculations.

- [`example`](repro/example/) · [Saved output](repro/receipts/example/)

## Scope

The construction specifies an assemblage on every question tuple. It need not arise from local quantum measurements. Additional extendibility or pair-sampling requirements change the comparison.
