# A05 / Reproduction

This directory is independent. Use its own `verify.py` from the directory containing `record.json`. Keep all subdirectories. Run `python -B verify.py --strict` on a clean copy for an exact SHA-256 inventory. The integrity check uses the Python standard library. On a restricted system add `--work-dir .` to use a temporary subdirectory of the current working directory. A checksum identifies bytes and cannot authenticate their author.

## Reading order

Read both the pair separation and the face envelope. The pair comparison uses the actual envelope winners, so the enumeration is part of the dependency chain.

**Interior ties.** The eight-bit directory also includes the tie verifier. It reads the eight-bit table and checks the tied extremal data separately from the independent attainment calculation.

## Documents

Use the [proof guide](EVIDENCE.md) for the local derivations and scope.

The [entry source](article.tex) builds the [article](article.pdf). Run `python -B verify.py --rebuild` with pdfLaTeX and a full TeX Live installation. The script uses two to six passes without shell escape until cross-references and bookmarks stabilize. The reference build uses TeX Live 2026, pdfTeX 1.40.29 and Poppler 25.02.0. See [build details](BUILD.md) for strict page-text comparisons and separate layout diagnostics.

## What to check

**Erasure envelope.** The [seven-bit certificate](repro/seven/erasure-envelope.json) includes the small odd dimensions. The [eight-bit certificate](repro/eight/erasure-eight.json) has two upper-envelope rows. Check the enumeration and face traversal first. The [Sturm check](repro/crossings/crossings.py) reads both local tables, isolates all interior pairwise crossings in rational intervals and prints a winner in each open cell. Endpoint ties are covered by the closed-interval Bernstein tests. Recomputing the nine coefficients of B by itself only verifies attainment.

## Calculations

The commands use Python 3.12 with assertions enabled. NumPy 2.3.5 was used for the numerical or array calculations. Install it with `python -m pip install numpy==2.3.5` in a separate environment if needed.

Run `python -B verify.py --replay` for the routine commands. For one group add `--suite seven`. The wrapper copies all inputs to a temporary directory. It checks exit codes, assertions and the values in regenerated JSON files when a reference copy is present. Timing, path and platform messages can differ. Numerical or illustrative checks do not certify general analytic steps.

Each command below runs inside the named subdirectory of `repro/` on a scratch copy. The table gives the local locations for programs cited under other directory names in the technical papers. Auxiliary files in these directories can be imported modules or inputs.

| Directory | Command | Run | Saved output |
|---|---|---|---|
| [seven](repro/seven/) | `python -B verify-erasure.py` | Routine | [Log](repro/receipts/seven/verify-erasure.py.txt) |
| [seven](repro/seven/) | `python -B verify-envelope.py` | Routine | [Log](repro/receipts/seven/verify-envelope.py.txt) |
| [seven](repro/seven/) | `python -B verify-reflection.py` | Routine | [Log](repro/receipts/seven/verify-reflection.py.txt) |
| [eight](repro/eight/) | `python -B verify-erasure-eight.py` | Routine | [Log](repro/receipts/eight/verify-erasure-eight.py.txt) |
| [eight](repro/eight/) | `python -B verify-faces.py` | Routine | [Log](repro/receipts/eight/verify-faces.py.txt) |
| [crossings](repro/crossings/) | `python -B crossings.py` | Routine | [Log](repro/receipts/crossings/crossings.py.txt) |
| [pairs](repro/pairs/) | `python -B verify-pair-swaps.py` | Routine | [Log](repro/receipts/pairs/verify-pair-swaps.py.txt) |
| [eight](repro/eight/) | `python -B verify-ties.py` | Routine | [Log](repro/receipts/eight/verify-ties.py.txt) |

See the [entry review](REVIEW.md#execution-record) for the command IDs and results for this edition.

## Reading copy

[The reading copy](A05.pdf) contains the [article](article.pdf) followed by the complete local papers in the order shown in the [page map](EVIDENCE.md). The document check compiles the separate sources and compares each component to its own PDF.

## Execution record

The [local verification record](CHECKS.json) identifies the applicable programs, inputs and verification times for this edition. The certificate files referred to by the manuscripts are retained as fixed inputs. A successful integrity check verifies the distribution. Use the replay commands above for recalculation.

## Exact example

Evaluate the eight-bit difference at a separating parameter and at the half endpoint. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.
