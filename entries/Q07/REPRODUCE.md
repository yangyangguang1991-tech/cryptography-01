# Q07 / Reproduction

This directory is independent. Use its own `verify.py` from the directory containing `record.json`. Keep all subdirectories. Run `python -B verify.py --strict` on a clean copy for an exact SHA-256 inventory. The integrity check uses the Python standard library. On a restricted system add `--work-dir .` to use a temporary subdirectory of the current working directory. A checksum identifies bytes and cannot authenticate their author.

## Reading order

The original state exclusion and the alternative score have different resources. Read the two arguments separately, then compare their input hashes and replay instructions.

## Documents

Use the [proof guide](EVIDENCE.md) for the local derivations and scope.

The [entry source](article.tex) builds the [article](article.pdf). Run `python -B verify.py --rebuild` with pdfLaTeX and a full TeX Live installation. The script uses two to six passes without shell escape until cross-references and bookmarks stabilize. The reference build uses TeX Live 2026, pdfTeX 1.40.29 and Poppler 25.02.0. See [build details](BUILD.md) for strict page-text comparisons and separate layout diagnostics.

## What to check

**Fixed resource.** [box.py](repro/spectator/box.py) imports the adjacent [integer action](repro/physical/check.py) and reads its two input files. The extended replay regenerates [box.log](repro/spectator/box.log) in memory, compares the three SHA-256 digests, the normalization and twelve coefficients with the archive, then runs [domain.py](repro/spectator/domain.py) on the new log. Its 40 by 40 partition and 25 coefficients per cell require exactly 40,000 integer comparisons. Read the [domain output](repro/spectator/domain.log) for the maximizing indices. The routine replay uses the archived coefficients.

The float comparison uses [orthobox.log](repro/spectator/orthobox.log). To regenerate that optional diagnostic, run `python -B orthobox.py` in `repro/spectator` with NumPy and SciPy. It is independent of the exact bound. The sibling `physical` directory supplies the action. Running its stand-alone score entry point is unnecessary for the box proof.

**Changed state at 179.** [integer.py](repro/cubic/integer.py) uses its own [state](repro/cubic/state.dat) and [rotation](repro/cubic/rot.dat). The lower score must be at least 537376682259633 divided by 10 to the power 15. The local matrix check alone does not imply this result. Allow several minutes and substantial RAM.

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
| [spectator](repro/spectator/) | `python -B box.py` | Extended | [Log](repro/spectator/box.log) |
| [spectator](repro/spectator/) | `python -B domain.py --compare` | Routine | [Log](repro/receipts/spectator/domain.py.txt) |
| [floating](repro/floating/) | `python -B numeric.py` | Extended | [Log](repro/receipts/floating/numeric.py.txt) |

## Independent nodal calculation

Run `python -B proofs/grid.py` from this folder. To test a fresh coefficient file directly, append its path as the last argument. The program reads the integer output of box.py and uses exact interpolation. See the [derivation](REVIEW.md#additional-checks) and the [execution log](repro/receipts/grid.txt). The separate physical score requires the cubic suite.

See the [entry review](REVIEW.md#execution-record) for the command IDs and results for this edition.

## Reading copy

[The reading copy](Q07.pdf) contains the [article](article.pdf) followed by the complete local papers in the order shown in the [page map](EVIDENCE.md). The document check compiles the separate sources and compares each component to its own PDF.

## Execution record

The [local verification record](CHECKS.json) identifies the applicable programs, inputs and verification times for this edition. The certificate files referred to by the manuscripts are retained as fixed inputs. A successful integrity check verifies the distribution. Use the replay commands above for recalculation.

Run the supplementary calculations automatically with `python -B verify.py --supplementary` from this entry.
