# Q24 / Reproduction

This directory is independent. Use its own `verify.py` from the directory containing `record.json`. Keep all subdirectories. Run `python -B verify.py --strict` on a clean copy for an exact SHA-256 inventory. The integrity check uses the Python standard library. On a restricted system add `--work-dir .` to use a temporary subdirectory of the current working directory. A checksum identifies bytes and cannot authenticate their author.

## Documents

Use the [proof guide](EVIDENCE.md) for the local derivations and scope.

The [entry source](article.tex) builds the [article](article.pdf). Run `python -B verify.py --rebuild` with pdfLaTeX and a full TeX Live installation. The script uses two to six passes without shell escape until cross-references and bookmarks stabilize. The reference build uses TeX Live 2026, pdfTeX 1.40.29 and Poppler 25.02.0. See [build details](BUILD.md) for strict page-text comparisons and separate layout diagnostics.

## Calculations

The commands use Python 3.12 with assertions enabled. NumPy 2.3.5 was used for the numerical or array calculations. Install it with `python -m pip install numpy==2.3.5` in a separate environment if needed. Have Node.js 24 available as `node`. No npm packages are required.

Run `python -B verify.py --replay` for the routine commands. For one group add `--suite control`. The wrapper copies all inputs to a temporary directory. It checks exit codes, assertions and the values in regenerated JSON files when a reference copy is present. Timing, path and platform messages can differ. Numerical or illustrative checks do not certify general analytic steps.

Each command below runs inside the named subdirectory of `repro/` on a scratch copy. The table gives the local locations for programs cited under other directory names in the technical papers. Auxiliary files in these directories can be imported modules or inputs.

| Directory | Command | Run | Saved output |
|---|---|---|---|
| [control](repro/control/) | `python -B check.py` | Routine | [Log](repro/receipts/control/check.py.txt) |
| [control](repro/control/) | `python -B fixed.py` | Routine | [Log](repro/receipts/control/fixed.py.txt) |
| [control](repro/control/) | `node independent.cjs` | Routine | [Log](repro/receipts/control/independent.cjs.txt) |
| [bell](repro/bell/) | `python -B check.py` | Routine | [Log](repro/receipts/bell/check.py.txt) |

See the [entry review](REVIEW.md#execution-record) for the command IDs and results for this edition.

## Reading copy

[The reading copy](Q24.pdf) contains the [article](article.pdf) followed by the complete local papers in the order shown in the [page map](EVIDENCE.md). The document check compiles the separate sources and compares each component to its own PDF.

## Independent physical projection calculation

From the entry root, run `python -B proofs/projections.py`. The [standard-library program](proofs/projections.py) reconstructs the reflections and both realignment minors directly from the integer data in the paper. It evaluates all sixteen referee and receiver outcomes, checks normalization and sums the four successes. See the [exact output](proofs/projections.log). This calculation establishes attainability for the specified witness. The unrestricted optimum remains open here.

## Execution record

The [local verification record](CHECKS.json) identifies the applicable programs, inputs and verification times for this edition. The certificate files referred to by the manuscripts are retained as fixed inputs. A successful integrity check verifies the distribution. Use the replay commands above for recalculation.

Run the supplementary calculations automatically with `python -B verify.py --supplementary` from this entry.
