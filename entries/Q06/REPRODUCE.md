# Q06 / Reproduction

This directory is independent. Use its own `verify.py` from the directory containing `record.json`. Keep all subdirectories. Run `python -B verify.py --strict` on a clean copy for an exact SHA-256 inventory. The integrity check uses the Python standard library. On a restricted system add `--work-dir .` to use a temporary subdirectory of the current working directory. A checksum identifies bytes and cannot authenticate their author.

## Documents

Use the [proof guide](EVIDENCE.md) for the local derivations and scope.

The [entry source](article.tex) builds the [article](article.pdf). Run `python -B verify.py --rebuild` with pdfLaTeX and a full TeX Live installation. The script uses two to six passes without shell escape until cross-references and bookmarks stabilize. The reference build uses TeX Live 2026, pdfTeX 1.40.29 and Poppler 25.02.0. See [build details](BUILD.md) for strict page-text comparisons and separate layout diagnostics.

## What to check

**Feasible functionals.** The marked-block check and seventeen individual Young-block checks use the included raw points at 71 through 85, 100 and 177. These test a relaxation. They cannot replace a physical construction.

**Output records.** In addition to the console logs, a run directory may include its generated JSON reports. Timing fields and temporary paths can differ. These are records of the computation. The input files used by each program are under checks.

**Small keys.** The levels-audit suite checks all nine dual tables for 8 through 16, the author-model dictionary at 17 and the independent reconstruction at 17. The positive and negative directions have separate certificates. The npa_reduced_general.py file supplies definitions imported by these commands.

## Calculations

The commands use Python 3.12 with assertions enabled. NumPy 2.3.5 was used for the numerical or array calculations. Install it with `python -m pip install numpy==2.3.5` in a separate environment if needed.

Run `python -B verify.py --replay` for the routine commands. Use `python -B verify.py --deep` to include the expensive reconstructions. For one group add `--suite level-two`. The wrapper copies all inputs to a temporary directory. It checks exit codes, assertions and the values in regenerated JSON files when a reference copy is present. Timing, path and platform messages can differ. Numerical or illustrative checks do not certify general analytic steps.

Each command below runs inside the named subdirectory of `repro/` on a scratch copy. The table gives the local locations for programs cited under other directory names in the technical papers. Auxiliary files in these directories can be imported modules or inputs.

| Directory | Command | Run | Saved output |
|---|---|---|---|
| [level-two](repro/level-two/) | `python -B check.py` | Routine | [Log](repro/receipts/level-two/check.py.txt) |
| [level-two](repro/level-two/) | `python -B fixed.py` | Routine | [Log](repro/receipts/level-two/fixed.py.txt) |
| [three-gap](repro/three-gap/) | `python -B check.py` | Routine | [Log](repro/receipts/three-gap/check.py.txt) |
| [three-gap](repro/three-gap/) | `python -B upper.py` | Routine | [Log](repro/receipts/three-gap/upper.py.txt) |
| [tail](repro/tail/) | `python -B tail.py` | Routine | [Log](repro/receipts/tail/tail.py.txt) |
| [tail](repro/tail/) | `python -B marked.py` | Extended | [Log](repro/receipts/tail/marked.txt) |
| [tail](repro/tail/) | `python -B young.py 71` | Extended | [Log](repro/receipts/tail/young-71.txt) |
| [tail](repro/tail/) | `python -B young.py 72` | Extended | [Log](repro/receipts/tail/young-72.txt) |
| [tail](repro/tail/) | `python -B young.py 73` | Extended | [Log](repro/receipts/tail/young-73.txt) |
| [tail](repro/tail/) | `python -B young.py 74` | Extended | [Log](repro/receipts/tail/young-74.txt) |
| [tail](repro/tail/) | `python -B young.py 75` | Extended | [Log](repro/receipts/tail/young-75.txt) |
| [tail](repro/tail/) | `python -B young.py 76` | Extended | [Log](repro/receipts/tail/young-76.txt) |
| [tail](repro/tail/) | `python -B young.py 77` | Extended | [Log](repro/receipts/tail/young-77.txt) |
| [tail](repro/tail/) | `python -B young.py 78` | Extended | [Log](repro/receipts/tail/young-78.txt) |
| [tail](repro/tail/) | `python -B young.py 79` | Extended | [Log](repro/receipts/tail/young-79.txt) |
| [tail](repro/tail/) | `python -B young.py 80` | Extended | [Log](repro/receipts/tail/young-80.txt) |
| [tail](repro/tail/) | `python -B young.py 81` | Extended | [Log](repro/receipts/tail/young-81.txt) |
| [tail](repro/tail/) | `python -B young.py 82` | Extended | [Log](repro/receipts/tail/young-82.txt) |
| [tail](repro/tail/) | `python -B young.py 83` | Extended | [Log](repro/receipts/tail/young-83.txt) |
| [tail](repro/tail/) | `python -B young.py 84` | Extended | [Log](repro/receipts/tail/young-84.txt) |
| [tail](repro/tail/) | `python -B young.py 85` | Extended | [Log](repro/receipts/tail/young-85.txt) |
| [tail](repro/tail/) | `python -B young.py 100` | Extended | [Log](repro/receipts/tail/young-100.txt) |
| [tail](repro/tail/) | `python -B young.py 177` | Extended | [Log](repro/receipts/tail/young-177.txt) |
| [levels-audit](repro/levels-audit/) | `python -B npa17_author_model_audit.py` | Routine | [Log](repro/receipts/levels-audit/npa17_author_model_audit.py.txt) |
| [levels-audit](repro/levels-audit/) | `python -B npa17_full_reynolds.py` | Routine | [Log](repro/receipts/levels-audit/npa17_full_reynolds.py.txt) |
| [levels-audit](repro/levels-audit/) | `python -B verify-moe8-16-duals-independent.py` | Routine | [Log](repro/receipts/levels-audit/verify-moe8-16-duals-independent.py.txt) |

See the [entry review](REVIEW.md#execution-record) for the command IDs and results for this edition.

## Reading copy

[The reading copy](Q06.pdf) contains the [article](article.pdf) followed by the complete local papers in the order shown in the [page map](EVIDENCE.md). The document check compiles the separate sources and compares each component to its own PDF.

## Execution record

The [local verification record](CHECKS.json) identifies the applicable programs, inputs and verification times for this edition. The certificate files referred to by the manuscripts are retained as fixed inputs. A successful integrity check verifies the distribution. Use the replay commands above for recalculation.

## Exact example

Match both 100-key witnesses by word and recompute their scores. This checks the identities of the inputs. The block tests certify positivity separately. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.

The [spectral comparison table](proofs/spectral100.json) is a local copy of the [CRY-01-Q08 input](https://github.com/yangyangguang1991-tech/cryptography-01/blob/main/entries/Q08/repro/spectral/dec01b-strong-point.json). The extension uses the [tail table](repro/tail/raw100.json).
