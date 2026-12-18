# Q32 / Reproduction

This directory is independent. Use its own `verify.py` from the directory containing `record.json`. Keep all subdirectories. Run `python -B verify.py --strict` on a clean copy for an exact SHA-256 inventory. The integrity check uses the Python standard library. On a restricted system add `--work-dir .` to use a temporary subdirectory of the current working directory. A checksum identifies bytes and cannot authenticate their author.

## Documents

Use the [proof guide](EVIDENCE.md) for the local derivations and scope.

The [entry source](article.tex) builds the [article](article.pdf). Run `python -B verify.py --rebuild` with pdfLaTeX and a full TeX Live installation. The script uses two to six passes without shell escape until cross-references and bookmarks stabilize. The reference build uses TeX Live 2026, pdfTeX 1.40.29 and Poppler 25.02.0. See [build details](BUILD.md) for strict page-text comparisons and separate layout diagnostics.

## What to check

**Two distinct sizes.** In `collective`, the base program verifies 181 keys. The enhanced program uses the same module with changed parameters to verify 180.

## Calculations

The commands use Python 3.12 with assertions enabled. NumPy 2.3.5 was used for the numerical or array calculations. Install it with `python -m pip install numpy==2.3.5` in a separate environment if needed.

Run `python -B verify.py --replay` for the routine commands. For one group add `--suite collective`. The wrapper copies all inputs to a temporary directory. It checks exit codes, assertions and the values in regenerated JSON files when a reference copy is present. Timing, path and platform messages can differ. Numerical or illustrative checks do not certify general analytic steps.

Each command below runs inside the named subdirectory of `repro/` on a scratch copy. The table gives the local locations for programs cited under other directory names in the technical papers. Auxiliary files in these directories can be imported modules or inputs.

| Directory | Command | Run | Saved output |
|---|---|---|---|
| [collective](repro/collective/) | `python -B check.py` | Routine | [Log](repro/receipts/collective/check.py.txt) |
| [collective](repro/collective/) | `python -B enhanced.py` | Routine | [Log](repro/receipts/collective/enhanced.py.txt) |
| [basis](repro/basis/) | `python -B verify.py` | Routine | [Log](repro/receipts/basis/verify.py.txt) |
| [memory](repro/memory/) | `python -B check.py` | Routine | [Log](repro/receipts/memory/check.py.txt) |
| [memory](repro/memory/) | `python -B physical.py` | Routine | [Log](repro/receipts/memory/physical.py.txt) |

See the [entry review](REVIEW.md#execution-record) for the command IDs and results for this edition.

## Reading copy

[The reading copy](Q32.pdf) contains the [article](article.pdf) followed by the complete local papers in the order shown in the [page map](EVIDENCE.md). The document check compiles the separate sources and compares each component to its own PDF.

## Execution record

The [local verification record](CHECKS.json) identifies the applicable programs, inputs and verification times for this edition. The certificate files referred to by the manuscripts are retained as fixed inputs. A successful integrity check verifies the distribution. Use the replay commands above for recalculation.

## Additional computation

[S043](proofs/layers.py) · Repeat the 6,186 finite restrictions in Q31 using a self-contained local copy.

Run `python -B verify.py --supplementary` to repeat all supplementary checks in this folder. [Output](repro/receipts/S043-recalculation.txt).

## Local comparison with Appendix A

Run `python -I -B proofs/local_tables.py` from this folder. The [checker](proofs/local_tables.py) reads the actual [source table](papers/complementary-labels/main.tex). It compares both 12 by 12 matrices with the three blocks in [Botteron, Appendix A](https://arxiv.org/pdf/2612.27196v1#page=16) and checks the phase products on all sixteen summands. See [expected output](proofs/local_tables.json). This is a check of the local instance only.
