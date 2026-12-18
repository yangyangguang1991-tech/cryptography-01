# Q01 / Reproduction

This directory is independent. Use its own `verify.py` from the directory containing `record.json`. Keep all subdirectories. Run `python -B verify.py --strict` on a clean copy for an exact SHA-256 inventory. The integrity check uses the Python standard library. On a restricted system add `--work-dir .` to use a temporary subdirectory of the current working directory. A checksum identifies bytes and cannot authenticate their author.

## Documents

Use the [proof guide](EVIDENCE.md) for the local derivations and scope.

The [entry source](article.tex) builds the [article](article.pdf). Run `python -B verify.py --rebuild` with pdfLaTeX and a full TeX Live installation. The script uses two to six passes without shell escape until cross-references and bookmarks stabilize. The reference build uses TeX Live 2026, pdfTeX 1.40.29 and Poppler 25.02.0. See [build details](BUILD.md) for strict page-text comparisons and separate layout diagnostics.

## What to check

**Changed state at 179.** [integer.py](repro/cubic/integer.py) uses its own [state](repro/cubic/state.dat) and [rotation](repro/cubic/rot.dat). The lower score must be at least 537376682259633 divided by 10 to the power 15. The local matrix check alone does not imply this result. Allow several minutes and substantial RAM.

**Two distinct sizes.** In `collective`, the base program verifies 181 keys. The enhanced program uses the same module with changed parameters to verify 180.

**Remaining sizes.** In `bridge`, `edge.py` and `cross_edge.py` cover 182 by two calculations. The syndrome check covers 183 and above. The other two checks give auxiliary ranges starting at 214 and 216.

**Numerical cross-check.** The floating suite requires NumPy and SciPy 1.16.3. Its independent sparse calculation uses the local initial and big directories. Only the cubic integer score certifies the rational lower bound.

**Output records.** In addition to the console logs, a run directory may include its generated JSON reports. Timing fields and temporary paths can differ. These are records of the computation. The input files used by each program are under checks.

## Calculations

The commands use Python 3.12 with assertions enabled. NumPy 2.3.5 was used for the numerical or array calculations. Install it with `python -m pip install numpy==2.3.5` in a separate environment if needed.

Run `python -B verify.py --replay` for the routine commands. Use `python -B verify.py --deep` to include the expensive reconstructions. For one group add `--suite cubic`. The wrapper copies all inputs to a temporary directory. It checks exit codes, assertions and the values in regenerated JSON files when a reference copy is present. Timing, path and platform messages can differ. Numerical or illustrative checks do not certify general analytic steps.

Each command below runs inside the named subdirectory of `repro/` on a scratch copy. The table gives the local locations for programs cited under other directory names in the technical papers. Auxiliary files in these directories can be imported modules or inputs.

| Directory | Command | Run | Saved output |
|---|---|---|---|
| [cubic](repro/cubic/) | `python -B algebra.py` | Routine | [Log](repro/receipts/cubic/algebra.py.txt) |
| [cubic](repro/cubic/) | `python -B integer.py` | Extended | [Log](repro/cubic/integer.txt) |
| [collective](repro/collective/) | `python -B check.py` | Routine | [Log](repro/receipts/collective/check.py.txt) |
| [collective](repro/collective/) | `python -B enhanced.py` | Routine | [Log](repro/receipts/collective/enhanced.py.txt) |
| [basis](repro/basis/) | `python -B verify.py` | Routine | [Log](repro/receipts/basis/verify.py.txt) |
| [incidence](repro/incidence/) | `python -B check.py` | Routine | [Log](repro/receipts/incidence/check.py.txt) |
| [benchmark](repro/benchmark/) | `python -B benchmark.py` | Routine | [Log](repro/receipts/benchmark/benchmark.py.txt) |
| [bridge](repro/bridge/) | `python -B check.py` | Routine | [Log](repro/receipts/bridge/check.py.txt) |
| [bridge](repro/bridge/) | `python -B phase_check.py` | Routine | [Log](repro/receipts/bridge/phase_check.py.txt) |
| [bridge](repro/bridge/) | `python -B syndrome_check.py` | Routine | [Log](repro/receipts/bridge/syndrome_check.py.txt) |
| [bridge](repro/bridge/) | `python -B edge.py` | Routine | [Log](repro/receipts/bridge/edge.py.txt) |
| [bridge](repro/bridge/) | `python -B cross_edge.py` | Routine | [Log](repro/receipts/bridge/cross_edge.py.txt) |
| [reflection](repro/reflection/) | `python -B verify_clifford.py` | Routine | [Log](repro/receipts/reflection/verify_clifford.py.txt) |
| [reflection](repro/reflection/) | `python -B verify_gain.py` | Routine | [Log](repro/receipts/reflection/verify_gain.py.txt) |
| [reflection](repro/reflection/) | `python -B verify_physical.py` | Routine | [Log](repro/receipts/reflection/verify_physical.py.txt) |
| [memory](repro/memory/) | `python -B check.py` | Routine | [Log](repro/receipts/memory/check.py.txt) |
| [memory](repro/memory/) | `python -B physical.py` | Routine | [Log](repro/receipts/memory/physical.py.txt) |
| [floating](repro/floating/) | `python -B numeric.py` | Extended | [Log](repro/receipts/floating/numeric.py.txt) |

## Benchmark comparisons

C125 checks that the old-state bound is below the 179-key benchmark and the changed-state lower score is above it. The expected comparison outcomes are `False` and `True` in that order.

See the [entry review](REVIEW.md#execution-record) for the command IDs and results for this edition.

## Reading copy

[The reading copy](Q01.pdf) contains the [article](article.pdf) followed by the complete local papers in the order shown in the [page map](EVIDENCE.md). The document check compiles the separate sources and compares each component to its own PDF.

## Execution record

The [local verification record](CHECKS.json) identifies the applicable programs, inputs and verification times for this edition. The certificate files referred to by the manuscripts are retained as fixed inputs. A successful integrity check verifies the distribution. Use the replay commands above for recalculation.

## Additional computation

[S042](proofs/layers.py) · Repeat the 6,186 finite restrictions in Q31 using a self-contained local copy.

Run `python -B verify.py --supplementary` to repeat all supplementary checks in this folder. [Output](repro/receipts/S042-recalculation.txt).

## Local comparison with Appendix A

Run `python -I -B proofs/local_tables.py` from this folder. The [checker](proofs/local_tables.py) reads the actual [source table](papers/complementary-labels/main.tex). It compares both 12 by 12 matrices with the three blocks in [Botteron, Appendix A](https://arxiv.org/pdf/2612.27196v1#page=16) and checks the phase products on all sixteen summands. See [expected output](proofs/local_tables.json). This is a check of the local instance only.
