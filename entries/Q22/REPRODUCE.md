# Q22 / Reproduction

This directory is independent. Use its own `verify.py` from the directory containing `record.json`. Keep all subdirectories. Run `python -B verify.py --strict` on a clean copy for an exact SHA-256 inventory. The integrity check uses the Python standard library. On a restricted system add `--work-dir .` to use a temporary subdirectory of the current working directory. A checksum identifies bytes and cannot authenticate their author.

## Reading order

The spectral and degree-six restrictions are proved in the local papers. The orbit-upper suite reproduces the four checks of the limiting coefficient certificate. Run the inner verify.py from its own checks directory or use the entry wrapper.

## Documents

Use the [proof guide](EVIDENCE.md) for the local derivations and scope.

The [entry source](article.tex) builds the [article](article.pdf). Run `python -B verify.py --rebuild` with pdfLaTeX and a full TeX Live installation. The script uses two to six passes without shell escape until cross-references and bookmarks stabilize. The reference build uses TeX Live 2026, pdfTeX 1.40.29 and Poppler 25.02.0. See [build details](BUILD.md) for strict page-text comparisons and separate layout diagnostics.

## What to check

**Limiting coefficient table.** The four orbit-upper commands read the same fine4.json. The optional search program refine.py requires NumPy and SciPy. Search output is unnecessary for reproducing the certificate.

**Output records.** In addition to the console logs, a run directory may include its generated JSON reports. Timing fields and temporary paths can differ. These are records of the computation. The input files used by each program are under checks.

## Calculations

The commands use Python 3.12 with assertions enabled. NumPy 2.3.5 was used for the numerical or array calculations. Install it with `python -m pip install numpy==2.3.5` in a separate environment if needed.

Run `python -B verify.py --replay` for the routine commands. Use `python -B verify.py --deep` to include the expensive reconstructions. For one group add `--suite central`. The wrapper copies all inputs to a temporary directory. It checks exit codes, assertions and the values in regenerated JSON files when a reference copy is present. Timing, path and platform messages can differ. Numerical or illustrative checks do not certify general analytic steps.

Each command below runs inside the named subdirectory of `repro/` on a scratch copy. The table gives the local locations for programs cited under other directory names in the technical papers. Auxiliary files in these directories can be imported modules or inputs.

| Directory | Command | Run | Saved output |
|---|---|---|---|
| [central](repro/central/) | `python -B check.py` | Routine | [Log](repro/receipts/central/check.py.txt) |
| [finite](repro/finite/) | `python -B check.py` | Routine | [Log](repro/receipts/finite/check.py.txt) |
| [basis](repro/basis/) | `python -B verify.py` | Routine | [Log](repro/receipts/basis/verify.py.txt) |
| [orbit-upper](repro/orbit-upper/) | `python -B verify.py fine4.json` | Extended | [Log](repro/receipts/orbit-upper/verify.py.txt) |
| [orbit-upper](repro/orbit-upper/) | `python -B independent.py fine4.json` | Extended | [Log](repro/receipts/orbit-upper/independent.py.txt) |
| [orbit-upper](repro/orbit-upper/) | `python -B permuted.py fine4.json` | Extended | [Log](repro/receipts/orbit-upper/permuted.py.txt) |
| [orbit-upper](repro/orbit-upper/) | `python -B second.py fine4.json` | Extended | [Log](repro/receipts/orbit-upper/second.py.txt) |

See the [entry review](REVIEW.md#execution-record) for the command IDs and results for this edition.

## Reading copy

[The reading copy](Q22.pdf) contains the [article](article.pdf) followed by the complete local papers in the order shown in the [page map](EVIDENCE.md). The document check compiles the separate sources and compares each component to its own PDF.

## Execution record

The [local verification record](CHECKS.json) identifies the applicable programs, inputs and verification times for this edition. The certificate files referred to by the manuscripts are retained as fixed inputs. A successful integrity check verifies the distribution. Use the replay commands above for recalculation.

## Additional computation

[S040](proofs/vectors.py) · Reconstruct the coherent and projected vectors in an exact quartic number field.

Run `python -B verify.py --supplementary` to repeat all supplementary checks in this folder. [Output](repro/receipts/S040-recalculation.txt).

## Exact example

Bracket the first integer passing the moment penalty with all four tolerances included. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.

S040 also tests the separate score comparison at 525 keys. The calculation here checks the tighter endpoint at 523.

## Local comparison with Appendix A

Run `python -I -B proofs/local_tables.py` from this folder. The [checker](proofs/local_tables.py) reads the actual [source table](papers/complementary-labels/main.tex). It compares both 12 by 12 matrices with the three blocks in [Botteron, Appendix A](https://arxiv.org/pdf/2612.27196v1#page=16) and checks the phase products on all sixteen summands. See [expected output](proofs/local_tables.json). This is a check of the local instance only.

## Finite scope check

Run `python -I -B proofs/scope.py` in this entry folder. The [calculation](proofs/scope.py) uses only the Python standard library. Compare its output with the [reference values](proofs/scope.json). This check illustrates a condition in the argument. The claim and proof are in the local papers.
