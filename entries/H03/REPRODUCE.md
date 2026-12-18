# H03 / Reproduction

This directory is independent. Use its own `verify.py` from the directory containing `record.json`. Keep all subdirectories. Run `python -B verify.py --strict` on a clean copy for an exact SHA-256 inventory. The integrity check uses the Python standard library. On a restricted system add `--work-dir .` to use a temporary subdirectory of the current working directory. A checksum identifies bytes and cannot authenticate their author.

## Reading order

The example computes an adaptive null audit on three singleton alternatives by exact backward induction, checks its binomial formula and compares it to the fractional hitting bounds.

## Documents

Use the [proof guide](EVIDENCE.md) for the local derivations and scope.

The [entry source](article.tex) builds the [article](article.pdf). Run `python -B verify.py --rebuild` with pdfLaTeX and a full TeX Live installation. The script uses two to six passes without shell escape until cross-references and bookmarks stabilize. The reference build uses TeX Live 2026, pdfTeX 1.40.29 and Poppler 25.02.0. See [build details](BUILD.md) for strict page-text comparisons and separate layout diagnostics.

## What to check

**Finite example.** The example computes an adaptive null audit on three singleton alternatives by exact backward induction, checks its binomial formula and compares it to the fractional hitting bounds. The general result is proved in the manuscripts.

## Calculations

The commands use Python 3.12 with assertions enabled.

Run `python -B verify.py --replay` for the routine commands. For one group add `--suite example`. The wrapper copies all inputs to a temporary directory. It checks exit codes, assertions and the values in regenerated JSON files when a reference copy is present. Timing, path and platform messages can differ. Numerical or illustrative checks do not certify general analytic steps.

Each command below runs inside the named subdirectory of `repro/` on a scratch copy. The table gives the local locations for programs cited under other directory names in the technical papers. Auxiliary files in these directories can be imported modules or inputs.

| Directory | Command | Run | Saved output |
|---|---|---|---|
| [example](repro/example/) | `python -B h03.py` | Routine | [Log](repro/receipts/example/h03.py.txt) |

See the [entry review](REVIEW.md#execution-record) for the command IDs and results for this edition.

## Reading copy

[The reading copy](H03.pdf) contains the [article](article.pdf) followed by the complete local papers in the order shown in the [page map](EVIDENCE.md). The document check compiles the separate sources and compares each component to its own PDF.

## Execution record

The [local verification record](CHECKS.json) identifies the applicable programs, inputs and verification times for this edition. The certificate files referred to by the manuscripts are retained as fixed inputs. A successful integrity check verifies the distribution. Use the replay commands above for recalculation.

## Additional exact calculation

[S021](proofs/masked.py) · For three isolated holders at background probability one half the program compares all three simulated view laws and optimizes over 128 deterministic response tables. This separate model has worst null acceptance $`11/12`$.

Run `python -B verify.py --supplementary` from this directory. The [execution record](CHECKS.json) identifies this run by its supplementary number.

## Exact example

Check the three component weights in the null-acceptance bound. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.
