# R06 / Reproduction

This directory is independent. Use its own `verify.py` from the directory containing `record.json`. Keep all subdirectories. Run `python -B verify.py --strict` on a clean copy for an exact SHA-256 inventory. The integrity check uses the Python standard library. On a restricted system add `--work-dir .` to use a temporary subdirectory of the current working directory. A checksum identifies bytes and cannot authenticate their author.

## Reading order

Use the word-filter reduction and then the six-word forms. See the separate C++ reproduction instructions. The books, five and affine checks give shorter or restricted comparisons.

**Finite word tests.** Use `python -B verify.py --deep --suite books --suite five --suite affine` to include the large cases. The programs read the compressed tables directly. The proofs explain symmetry reduction, the arithmetic comparisons and the limits of the coverage.

## Documents

Use the [proof guide](EVIDENCE.md) for the local derivations and scope.

The [entry source](article.tex) builds the [article](article.pdf). Run `python -B verify.py --rebuild` with pdfLaTeX and a full TeX Live installation. The script uses two to six passes without shell escape until cross-references and bookmarks stabilize. The reference build uses TeX Live 2026, pdfTeX 1.40.29 and Poppler 25.02.0. See [build details](BUILD.md) for strict page-text comparisons and separate layout diagnostics.

## What to check

**C++ enumeration.** [The C++ program](repro/six/six-rectangles.cpp) and its [saved JSON](repro/six/six-checks.json) are supplied separately. The automated Python replay does not compile this code. With a C++17 compiler supporting 128-bit integers, copy the directory and run `g++ -std=c++17 -O3 six-rectangles.cpp -o six` followed by `./six regenerated.json`. Compare the parsed JSON to the saved object. The release replay with Zig 0.13.0 in C++17 mode reproduced the complete JSON object. It covered 8,008 supports at length two and 74,974,368 at length three. Neither run found a strict direction. The [output](repro/six/execution.txt) and [comparison record](repro/six/reproduction.json) are attached. This separate run is excluded from Python command counts.

## Calculations

The commands use Python 3.12 with assertions enabled. NumPy 2.3.5 was used for the numerical or array calculations. Install it with `python -m pip install numpy==2.3.5` in a separate environment if needed.

Run `python -B verify.py --replay` for the routine commands. Use `python -B verify.py --deep` to include the expensive reconstructions. For one group add `--suite packing`. The wrapper copies all inputs to a temporary directory. It checks exit codes, assertions and the values in regenerated JSON files when a reference copy is present. Timing, path and platform messages can differ. Numerical or illustrative checks do not certify general analytic steps.

Each command below runs inside the named subdirectory of `repro/` on a scratch copy. The table gives the local locations for programs cited under other directory names in the technical papers. Auxiliary files in these directories can be imported modules or inputs.

| Directory | Command | Run | Saved output |
|---|---|---|---|
| [packing](repro/packing/) | `python -B verify-word-packing.py` | Routine | [Log](repro/receipts/packing/verify-word-packing.py.txt) |
| [packing](repro/packing/) | `python -B verify-single-filter.py` | Routine | [Log](repro/receipts/packing/verify-single-filter.py.txt) |
| [tangent](repro/tangent/) | `python -B tangent-checks.py` | Routine | [Log](repro/receipts/tangent/tangent-checks.py.txt) |
| [books](repro/books/) | `python -B verify-books.py` | Extended | [Log](repro/receipts/books/verify-books.py.txt) |
| [five](repro/five/) | `python -B verify-five.py` | Extended | [Log](repro/receipts/five/verify-five.py.txt) |
| [affine](repro/affine/) | `python -B verify-affine.py` | Routine | [Log](repro/receipts/affine/verify-affine.py.txt) |

See the [entry review](REVIEW.md#execution-record) for the command IDs and results for this edition.

## Reading copy

[The reading copy](R06.pdf) contains the [article](article.pdf) followed by the complete local papers in the order shown in the [page map](EVIDENCE.md). The document check compiles the separate sources and compares each component to its own PDF.

## Execution record

The [local verification record](CHECKS.json) identifies the applicable programs, inputs and verification times for this edition. The certificate files referred to by the manuscripts are retained as fixed inputs. A successful integrity check verifies the distribution. Use the replay commands above for recalculation.

Run the supplementary calculations automatically with `python -B verify.py --supplementary` from this entry. For the C++ enumeration in R06, use a compiler with signed 128-bit support.
