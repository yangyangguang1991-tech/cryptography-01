# Q16 / Reproduction

This directory is independent. Use its own `verify.py` from the directory containing `record.json`. Keep all subdirectories. Run `python -B verify.py --strict` on a clean copy for an exact SHA-256 inventory. The integrity check uses the Python standard library. On a restricted system add `--work-dir .` to use a temporary subdirectory of the current working directory. A checksum identifies bytes and cannot authenticate their author.

## Documents

Use the [proof guide](EVIDENCE.md) for the local derivations and scope.

The [entry source](article.tex) builds the [article](article.pdf). Run `python -B verify.py --rebuild` with pdfLaTeX and a full TeX Live installation. The script uses two to six passes without shell escape until cross-references and bookmarks stabilize. The reference build uses TeX Live 2026, pdfTeX 1.40.29 and Poppler 25.02.0. See [build details](BUILD.md) for strict page-text comparisons and separate layout diagnostics.

## What to check

**Output records.** In addition to the console logs, a run directory may include its generated JSON reports. Timing fields and temporary paths can differ. These are records of the computation. The input files used by each program are under checks.

## Calculations

The commands use Python 3.12 with assertions enabled. NumPy 2.3.5 was used for the numerical or array calculations. Install it with `python -m pip install numpy==2.3.5` in a separate environment if needed.

Run `python -B verify.py --replay` for the routine commands. For one group add `--suite matrix`. The wrapper copies all inputs to a temporary directory. It checks exit codes, assertions and the values in regenerated JSON files when a reference copy is present. Timing, path and platform messages can differ. Numerical or illustrative checks do not certify general analytic steps.

Each command below runs inside the named subdirectory of `repro/` on a scratch copy. The table gives the local locations for programs cited under other directory names in the technical papers. Auxiliary files in these directories can be imported modules or inputs.

| Directory | Command | Run | Saved output |
|---|---|---|---|
| [matrix](repro/matrix/) | `python -B verify-correlations.py` | Routine | [Log](repro/receipts/matrix/verify-correlations.py.txt) |
| [stability](repro/stability/) | `python -B verify-clifford-stability.py` | Routine | [Log](repro/receipts/stability/verify-clifford-stability.py.txt) |
| [correlation-audit](repro/correlation-audit/) | `python -B verify-moe-correlation-bessel.py` | Routine | [Log](repro/receipts/correlation-audit/verify-moe-correlation-bessel.py.txt) |
| [correlation-audit](repro/correlation-audit/) | `python -B verify-moe-qubit-padding.py` | Routine | [Log](repro/receipts/correlation-audit/verify-moe-qubit-padding.py.txt) |

## Exact graph checks

Run [graph-theta.py](proofs/graph-theta.py) and [graph-svd.py](proofs/graph-svd.py) using `python -B proofs/graph-theta.py` and `python -B proofs/graph-svd.py` from this directory. Both use only the standard library. These additional commands print their results and leave the directory unchanged. The first matches the 45-vertex optimum. The second proves the 24-vertex upper estimate. The accompanying derivation appears in [Two qubits](papers/two-qubits/main.pdf).

See the [entry review](REVIEW.md#execution-record) for the command IDs and results for this edition.

## Reading copy

[The reading copy](Q16.pdf) contains the [article](article.pdf) followed by the complete local papers in the order shown in the [page map](EVIDENCE.md). The document check compiles the separate sources and compares each component to its own PDF.

## Execution record

The [local verification record](CHECKS.json) identifies the applicable programs, inputs and verification times for this edition. The certificate files referred to by the manuscripts are retained as fixed inputs. A successful integrity check verifies the distribution. Use the replay commands above for recalculation.

Run the supplementary calculations automatically with `python -B verify.py --supplementary` from this entry.
