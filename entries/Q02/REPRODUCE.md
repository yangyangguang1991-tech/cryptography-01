# Q02 / Reproduction

This directory is independent. Use its own `verify.py` from the directory containing `record.json`. Keep all subdirectories. Run `python -B verify.py --strict` on a clean copy for an exact SHA-256 inventory. The integrity check uses the Python standard library. On a restricted system add `--work-dir .` to use a temporary subdirectory of the current working directory. A checksum identifies bytes and cannot authenticate their author.

## Documents

Use the [proof guide](EVIDENCE.md) for the local derivations and scope.

The [entry source](article.tex) builds the [article](article.pdf). Run `python -B verify.py --rebuild` with pdfLaTeX and a full TeX Live installation. The script uses two to six passes without shell escape until cross-references and bookmarks stabilize. The reference build uses TeX Live 2026, pdfTeX 1.40.29 and Poppler 25.02.0. See [build details](BUILD.md) for strict page-text comparisons and separate layout diagnostics.

## What to check

**Dual products.** `seventy` stores the JSON certificates in three ZIP files. Keep them compressed. The full run calls the local Node.js expansion script, compares the default 41 through 69 run with the stored table and then checks 70 separately. The agreement test uses both directions at every count. For a single parameter, run `python -B check.py 70` in `repro/seventy`. An agreement check alone is insufficient for equality. Allow time and memory for four worker processes.

**Output records.** In addition to the console logs, a run directory may include its generated JSON reports. Timing fields and temporary paths can differ. These are records of the computation. The input files used by each program are under checks.

**Small keys.** The levels-audit suite checks all nine dual tables for 8 through 16, the author-model dictionary at 17 and the independent reconstruction at 17. The positive and negative directions have separate certificates. The npa_reduced_general.py file supplies definitions imported by these commands.

**Two finite checks.** The forty and face-audit suites separately evaluate the supplied integer factors. The E files are inputs. Iterative searches for those factors are outside the required proof.

## Calculations

The commands use Python 3.12 with assertions enabled. NumPy 2.3.5 was used for the numerical or array calculations. Install it with `python -m pip install numpy==2.3.5` in a separate environment if needed. Have Node.js 24 available as `node`. No npm packages are required.

Run `python -B verify.py --replay` for the routine commands. Use `python -B verify.py --deep` to include the expensive reconstructions. For one group add `--suite seventy`. The wrapper copies all inputs to a temporary directory. It checks exit codes, assertions and the values in regenerated JSON files when a reference copy is present. Timing, path and platform messages can differ. Numerical or illustrative checks do not certify general analytic steps.

Each command below runs inside the named subdirectory of `repro/` on a scratch copy. The table gives the local locations for programs cited under other directory names in the technical papers. Auxiliary files in these directories can be imported modules or inputs.

| Directory | Command | Run | Saved output |
|---|---|---|---|
| [seventy](repro/seventy/) | `python -B check.py` | Extended | [Log](repro/seventy/range.txt) |
| [seventy](repro/seventy/) | `python -B check.py 70` | Extended | [Log](repro/seventy/endpoint.txt) |
| [seventy](repro/seventy/) | `python -B agreement.py` | Routine | [Log](repro/receipts/seventy/agreement.py.txt) |
| [forty](repro/forty/) | `python -B exact.py` | Routine | [Log](repro/receipts/forty/exact.py.txt) |
| [four-gap](repro/four-gap/) | `python -B check.py` | Routine | [Log](repro/receipts/four-gap/check.py.txt) |
| [four-gap](repro/four-gap/) | `python -B young.py` | Routine | [Log](repro/receipts/four-gap/young.py.txt) |
| [nine](repro/nine/) | `python -B verify-moe9-certificate.py` | Routine | [Log](repro/receipts/nine/verify-moe9-certificate.py.txt) |
| [nine](repro/nine/) | `python -B verify-moe9-blocks.py` | Routine | [Log](repro/receipts/nine/verify-moe9-blocks.py.txt) |
| [level-two](repro/level-two/) | `python -B check.py` | Routine | [Log](repro/receipts/level-two/check.py.txt) |
| [level-two](repro/level-two/) | `python -B fixed.py` | Routine | [Log](repro/receipts/level-two/fixed.py.txt) |
| [nine-audit](repro/nine-audit/) | `python -B verify-moe9-blocks-independent.py` | Routine | [Log](repro/receipts/nine-audit/verify-moe9-blocks-independent.py.txt) |
| [nine-audit](repro/nine-audit/) | `python -B verify-moe9-independent.py` | Routine | [Log](repro/receipts/nine-audit/verify-moe9-independent.py.txt) |
| [levels-audit](repro/levels-audit/) | `python -B npa17_author_model_audit.py` | Routine | [Log](repro/receipts/levels-audit/npa17_author_model_audit.py.txt) |
| [levels-audit](repro/levels-audit/) | `python -B npa17_full_reynolds.py` | Routine | [Log](repro/receipts/levels-audit/npa17_full_reynolds.py.txt) |
| [levels-audit](repro/levels-audit/) | `python -B verify-moe8-16-duals-independent.py` | Routine | [Log](repro/receipts/levels-audit/verify-moe8-16-duals-independent.py.txt) |
| [face-audit](repro/face-audit/) | `python -B face_alt.py` | Routine | [Log](repro/receipts/face-audit/face_alt.py.txt) |

See the [entry review](REVIEW.md#execution-record) for the command IDs and results for this edition.

## Reading copy

[The reading copy](Q02.pdf) contains the [article](article.pdf) followed by the complete local papers in the order shown in the [page map](EVIDENCE.md). The document check compiles the separate sources and compares each component to its own PDF.

## Execution record

The [local verification record](CHECKS.json) identifies the applicable programs, inputs and verification times for this edition. The certificate files referred to by the manuscripts are retained as fixed inputs. A successful integrity check verifies the distribution. Use the replay commands above for recalculation.

## Additional exact calculation

[S022](proofs/reserve.py) · Both modified agreement blocks for every count from 41 to 70. The subtraction is $`10^{-16}`$ for 41 through 69 and $`10^{-10}`$ for 70. This checks the diagonal reserve after congruence. Use the separate polynomial tests for the identities.

Run `python -B verify.py --supplementary` from this directory. The [execution record](CHECKS.json) identifies this run by its supplementary number.
