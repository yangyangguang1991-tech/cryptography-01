# F07 / Reproduction

This directory is independent. Use its own `verify.py` from the directory containing `record.json`. Keep all subdirectories. Run `python -B verify.py --strict` on a clean copy for an exact SHA-256 inventory. The integrity check uses the Python standard library. On a restricted system add `--work-dir .` to use a temporary subdirectory of the current working directory. A checksum identifies bytes and cannot authenticate their author.

## Reading order

Read the confidence bounds with the reference-table construction and the polynomial table. The former tracks sample caps, the latter two justify the constructions. The finite scripts exercise identities and examples.

## Documents

Use the [proof guide](EVIDENCE.md) for the local derivations and scope.

The [entry source](article.tex) builds the [article](article.pdf). Run `python -B verify.py --rebuild` with pdfLaTeX and a full TeX Live installation. The script uses two to six passes without shell escape until cross-references and bookmarks stabilize. The reference build uses TeX Live 2026, pdfTeX 1.40.29 and Poppler 25.02.0. See [build details](BUILD.md) for strict page-text comparisons and separate layout diagnostics.

## What to check

**Programs printed with the proofs.** The manuscript-tests suite contains executable copies of the marked JavaScript blocks in the local TeX manuscripts. The filenames identify the corresponding paper. Run with Node.js. A finite example verifies only its stated instances.

## Calculations

The commands use Python 3.12 with assertions enabled. Have Node.js 24 available as `node`. No npm packages are required.

Run `python -B verify.py --replay` for the routine commands. For one group add `--suite tables`. The wrapper copies all inputs to a temporary directory. It checks exit codes, assertions and the values in regenerated JSON files when a reference copy is present. Timing, path and platform messages can differ. Numerical or illustrative checks do not certify general analytic steps.

Each command below runs inside the named subdirectory of `repro/` on a scratch copy. The table gives the local locations for programs cited under other directory names in the technical papers. Auxiliary files in these directories can be imported modules or inputs.

| Directory | Command | Run | Saved output |
|---|---|---|---|
| [tables](repro/tables/) | `python -B circuit.py` | Routine | [Log](repro/receipts/tables/circuit.py.txt) |
| [tables](repro/tables/) | `python -B reference.py` | Routine | [Log](repro/receipts/tables/reference.py.txt) |
| [confidence](repro/confidence/) | `python -B confidence.py` | Routine | [Log](repro/receipts/confidence/confidence.py.txt) |
| [budgets](repro/budgets/) | `python -B check.py` | Routine | [Log](repro/receipts/budgets/check.py.txt) |
| [manuscript-tests](repro/manuscript-tests/) | `node polynomial-table.cjs` | Routine | [Log](repro/receipts/manuscript-tests/polynomial-table.cjs.txt) |

See the [entry review](REVIEW.md#execution-record) for the command IDs and results for this edition.

## Reading copy

[The reading copy](F07.pdf) contains the [article](article.pdf) followed by the complete local papers in the order shown in the [page map](EVIDENCE.md). The document check compiles the separate sources and compares each component to its own PDF.

## Execution record

The [local verification record](CHECKS.json) identifies the applicable programs, inputs and verification times for this edition. The certificate files referred to by the manuscripts are retained as fixed inputs. A successful integrity check verifies the distribution. Use the replay commands above for recalculation.

## Exact example

Check quadratic sharing over the field of eight elements for all secrets and pairs of nonzero evaluation points. Check the smoothed-row factor and its product on a finite count grid. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.
