# F15 / Reproduction

This directory is independent. Use its own `verify.py` from the directory containing `record.json`. Keep all subdirectories. Run `python -B verify.py --strict` on a clean copy for an exact SHA-256 inventory. The integrity check uses the Python standard library. On a restricted system add `--work-dir .` to use a temporary subdirectory of the current working directory. A checksum identifies bytes and cannot authenticate their author.

## Documents

Use the [proof guide](EVIDENCE.md) for the local derivations and scope.

The [entry source](article.tex) builds the [article](article.pdf). Run `python -B verify.py --rebuild` with pdfLaTeX and a full TeX Live installation. The script uses two to six passes without shell escape until cross-references and bookmarks stabilize. The reference build uses TeX Live 2026, pdfTeX 1.40.29 and Poppler 25.02.0. See [build details](BUILD.md) for strict page-text comparisons and separate layout diagnostics.

## What to check

**Programs printed with the proofs.** The manuscript-tests suite contains executable copies of the marked JavaScript blocks in the local TeX manuscripts. The filenames identify the corresponding paper. Run with Node.js. A finite example verifies only its stated instances.

## Calculations

The commands use Python 3.12 with assertions enabled. Have Node.js 24 available as `node`. No npm packages are required.

Run `python -B verify.py --replay` for the routine commands. For one group add `--suite manuscript-tests`. The wrapper copies all inputs to a temporary directory. It checks exit codes, assertions and the values in regenerated JSON files when a reference copy is present. Timing, path and platform messages can differ. Numerical or illustrative checks do not certify general analytic steps.

Each command below runs inside the named subdirectory of `repro/` on a scratch copy. The table gives the local locations for programs cited under other directory names in the technical papers. Auxiliary files in these directories can be imported modules or inputs.

| Directory | Command | Run | Saved output |
|---|---|---|---|
| [manuscript-tests](repro/manuscript-tests/) | `node polynomial-table.cjs` | Routine | [Log](repro/receipts/manuscript-tests/polynomial-table.cjs.txt) |
| [manuscript-tests](repro/manuscript-tests/) | `node pooled-questions.cjs` | Routine | [Log](repro/receipts/manuscript-tests/pooled-questions.cjs.txt) |

## Supplementary examples

Run `python -B proofs/examples/run.py` in this directory as a separate step. The [runner](proofs/examples/run.py) uses temporary copies and stops on a failed assertion. The required tools are Python 3.12 with assertions enabled, Node.js 24. Each example has a local reference output. Numerical results can differ in their last digits. Only the finite calculations below are tested by this step.

- [Hidden surplus](papers/hidden-surplus/main.pdf) · [communication-1.cjs](proofs/examples/hidden-surplus/communication-1.cjs) · [Sample output](proofs/examples/hidden-surplus/communication-1.cjs.txt)

See the [entry review](REVIEW.md#execution-record) for the command IDs and results for this edition.

## Reading copy

[The reading copy](F15.pdf) contains the [article](article.pdf) followed by the complete local papers in the order shown in the [page map](EVIDENCE.md). The document check compiles the separate sources and compares each component to its own PDF.

## Execution record

The [local verification record](CHECKS.json) identifies the applicable programs, inputs and verification times for this edition. The certificate files referred to by the manuscripts are retained as fixed inputs. A successful integrity check verifies the distribution. Use the replay commands above for recalculation.

Run the supplementary calculations automatically with `python -B verify.py --supplementary` from this entry.

## Exact example

Compute the one-trial power bound for the two Bernoulli laws. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.
