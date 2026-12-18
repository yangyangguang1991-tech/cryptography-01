# Q20 / Reproduction

This directory is independent. Use its own `verify.py` from the directory containing `record.json`. Keep all subdirectories. Run `python -B verify.py --strict` on a clean copy for an exact SHA-256 inventory. The integrity check uses the Python standard library. On a restricted system add `--work-dir .` to use a temporary subdirectory of the current working directory. A checksum identifies bytes and cannot authenticate their author.

## Reading order

Use the finite-models proof for all three transports. The finite permutation calculations illustrate the representation checks.

## Documents

Use the [proof guide](EVIDENCE.md) for the local derivations and scope.

The [entry source](article.tex) builds the [article](article.pdf). Run `python -B verify.py --rebuild` with pdfLaTeX and a full TeX Live installation. The script uses two to six passes without shell escape until cross-references and bookmarks stabilize. The reference build uses TeX Live 2026, pdfTeX 1.40.29 and Poppler 25.02.0. See [build details](BUILD.md) for strict page-text comparisons and separate layout diagnostics.

## Calculations

The commands use Python 3.12 with assertions enabled. NumPy 2.3.5 was used for the numerical or array calculations. Install it with `python -m pip install numpy==2.3.5` in a separate environment if needed.

Run `python -B verify.py --replay` for the routine commands. For one group add `--suite matrix-cube`. The wrapper copies all inputs to a temporary directory. It checks exit codes, assertions and the values in regenerated JSON files when a reference copy is present. Timing, path and platform messages can differ. Numerical or illustrative checks do not certify general analytic steps.

Each command below runs inside the named subdirectory of `repro/` on a scratch copy. The table gives the local locations for programs cited under other directory names in the technical papers. Auxiliary files in these directories can be imported modules or inputs.

| Directory | Command | Run | Saved output |
|---|---|---|---|
| [matrix-cube](repro/matrix-cube/) | `python -B verify-cube.py --write cube.json` | Routine | [Log](repro/receipts/matrix-cube/verify-cube.py.txt) |
| [matrix-cube](repro/matrix-cube/) | `python -B verify-polar.py --write polar.json` | Routine | [Log](repro/receipts/matrix-cube/verify-polar.py.txt) |
| [matrix-cube](repro/matrix-cube/) | `python -B verify-spin.py --write spin.json` | Routine | [Log](repro/receipts/matrix-cube/verify-spin.py.txt) |
| [matrix-cube](repro/matrix-cube/) | `python -B verify-volume.py --write volume.json` | Routine | [Log](repro/receipts/matrix-cube/verify-volume.py.txt) |
| [pauli](repro/pauli/) | `python -B check-spins.py` | Routine | [Log](repro/receipts/pauli/check-spins.py.txt) |
| [exterior](repro/exterior/) | `python -B exterior.py --write exterior.json` | Routine | [Log](repro/receipts/exterior/exterior.py.txt) |

## File output

C191 writes [exterior.json](repro/exterior/exterior.json) directly. Its standard output log is intentionally empty. The generated JSON was compared in full.

See the [entry review](REVIEW.md#execution-record) for the command IDs and results for this edition.

## Reading copy

[The reading copy](Q20.pdf) contains the [article](article.pdf) followed by the complete local papers in the order shown in the [page map](EVIDENCE.md). The document check compiles the separate sources and compares each component to its own PDF.

## Execution record

The [local verification record](CHECKS.json) identifies the applicable programs, inputs and verification times for this edition. The certificate files referred to by the manuscripts are retained as fixed inputs. A successful integrity check verifies the distribution. Use the replay commands above for recalculation.

## Finite scope check

Run `python -I -B proofs/scope.py` in this entry folder. The [calculation](proofs/scope.py) uses only the Python standard library. Compare its output with the [reference values](proofs/scope.json). This check illustrates a condition in the argument. The claim and proof are in the local papers.
