# R07 / Reproduction

This directory is independent. Use its own `verify.py` from the directory containing `record.json`. Keep all subdirectories. Run `python -B verify.py --strict` on a clean copy for an exact SHA-256 inventory. The integrity check uses the Python standard library. On a restricted system add `--work-dir .` to use a temporary subdirectory of the current working directory. A checksum identifies bytes and cannot authenticate their author.

## Reading order

Use the threshold section of word filters together with positive rectangles. The fixed-size checks concern specified classes and do not establish the general threshold argument by enumeration.

**Finite word tests.** Use `python -B verify.py --deep --suite books --suite five --suite affine` to include the large cases. The programs read the compressed tables directly. The proofs explain symmetry reduction, the arithmetic comparisons and the limits of the coverage.

## Documents

Use the [proof guide](EVIDENCE.md) for the local derivations and scope.

The [entry source](article.tex) builds the [article](article.pdf). Run `python -B verify.py --rebuild` with pdfLaTeX and a full TeX Live installation. The script uses two to six passes without shell escape until cross-references and bookmarks stabilize. The reference build uses TeX Live 2026, pdfTeX 1.40.29 and Poppler 25.02.0. See [build details](BUILD.md) for strict page-text comparisons and separate layout diagnostics.

## Calculations

The commands use Python 3.12 with assertions enabled. NumPy 2.3.5 was used for the numerical or array calculations. Install it with `python -m pip install numpy==2.3.5` in a separate environment if needed.

Run `python -B verify.py --replay` for the routine commands. Use `python -B verify.py --deep` to include the expensive reconstructions. For one group add `--suite compress`. The wrapper copies all inputs to a temporary directory. It checks exit codes, assertions and the values in regenerated JSON files when a reference copy is present. Timing, path and platform messages can differ. Numerical or illustrative checks do not certify general analytic steps.

Each command below runs inside the named subdirectory of `repro/` on a scratch copy. The table gives the local locations for programs cited under other directory names in the technical papers. Auxiliary files in these directories can be imported modules or inputs.

| Directory | Command | Run | Saved output |
|---|---|---|---|
| [compress](repro/compress/) | `python -B compression-checks.py` | Routine | [Log](repro/receipts/compress/compression-checks.py.txt) |
| [compress](repro/compress/) | `python -B complement-checks.py` | Routine | [Log](repro/receipts/compress/complement-checks.py.txt) |
| [books](repro/books/) | `python -B verify-books.py` | Extended | [Log](repro/receipts/books/verify-books.py.txt) |
| [five](repro/five/) | `python -B verify-five.py` | Extended | [Log](repro/receipts/five/verify-five.py.txt) |
| [affine](repro/affine/) | `python -B verify-affine.py` | Routine | [Log](repro/receipts/affine/verify-affine.py.txt) |

See the [entry review](REVIEW.md#execution-record) for the command IDs and results for this edition.

## Reading copy

[The reading copy](R07.pdf) contains the [article](article.pdf) followed by the complete local papers in the order shown in the [page map](EVIDENCE.md). The document check compiles the separate sources and compares each component to its own PDF.

## Execution record

The [local verification record](CHECKS.json) identifies the applicable programs, inputs and verification times for this edition. The certificate files referred to by the manuscripts are retained as fixed inputs. A successful integrity check verifies the distribution. Use the replay commands above for recalculation.

## Exact example

Check the two-symbol witness below the critical point even with zero surjective partitions. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.
