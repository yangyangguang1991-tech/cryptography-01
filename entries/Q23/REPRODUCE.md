# Q23 / Reproduction

This directory is independent. Use its own `verify.py` from the directory containing `record.json`. Keep all subdirectories. Run `python -B verify.py --strict` on a clean copy for an exact SHA-256 inventory. The integrity check uses the Python standard library. On a restricted system add `--work-dir .` to use a temporary subdirectory of the current working directory. A checksum identifies bytes and cannot authenticate their author.

## Reading order

Read the variations and parity proof for the score comparison. The other papers give restricted tests in their own models.

## Documents

Use the [proof guide](EVIDENCE.md) for the local derivations and scope.

The [entry source](article.tex) builds the [article](article.pdf). Run `python -B verify.py --rebuild` with pdfLaTeX and a full TeX Live installation. The script uses two to six passes without shell escape until cross-references and bookmarks stabilize. The reference build uses TeX Live 2026, pdfTeX 1.40.29 and Poppler 25.02.0. See [build details](BUILD.md) for strict page-text comparisons and separate layout diagnostics.

## What to check

**Transferred bounds.** The two extended center checks run in order. The second uses the cap established by the first. The independent single-sos check treats the 41-key certificate. Keep the saved inputs unchanged.

**Output records.** In addition to the console logs, a run directory may include its generated JSON reports. Timing fields and temporary paths can differ. These are records of the computation. The input files used by each program are under checks.

## Calculations

The commands use Python 3.12 with assertions enabled. NumPy 2.3.5 was used for the numerical or array calculations. Install it with `python -m pip install numpy==2.3.5` in a separate environment if needed.

Run `python -B verify.py --replay` for the routine commands. Use `python -B verify.py --deep` to include the expensive reconstructions. For one group add `--suite networks`. The wrapper copies all inputs to a temporary directory. It checks exit codes, assertions and the values in regenerated JSON files when a reference copy is present. Timing, path and platform messages can differ. Numerical or illustrative checks do not certify general analytic steps.

Each command below runs inside the named subdirectory of `repro/` on a scratch copy. The table gives the local locations for programs cited under other directory names in the technical papers. Auxiliary files in these directories can be imported modules or inputs.

| Directory | Command | Run | Saved output |
|---|---|---|---|
| [networks](repro/networks/) | `python -B verify-local-rows.py --write rows.json` | Routine | [Log](repro/receipts/networks/verify-local-rows.py.txt) |
| [networks](repro/networks/) | `python -B verify-moments.py --write moments.json` | Routine | [Log](repro/receipts/networks/verify-moments.py.txt) |
| [networks](repro/networks/) | `python -B verify-tree-parity.py --write tree.json` | Routine | [Log](repro/receipts/networks/verify-tree-parity.py.txt) |
| [networks](repro/networks/) | `python -B verify-parity-coupling.py --write coupling.json` | Routine | [Log](repro/receipts/networks/verify-parity-coupling.py.txt) |
| [rewire](repro/rewire/) | `python -B verify-rewiring.py --write replay.json` | Routine | [Log](repro/receipts/rewire/verify-rewiring.py.txt) |
| [incidence](repro/incidence/) | `python -B check.py` | Routine | [Log](repro/receipts/incidence/check.py.txt) |
| [memory-audit](repro/memory-audit/) | `python -B verify-clifford-overlap.py` | Routine | [Log](repro/receipts/memory-audit/verify-clifford-overlap.py.txt) |
| [memory-audit](repro/memory-audit/) | `python -B verify-clifford-memory.py` | Routine | [Log](repro/receipts/memory-audit/verify-clifford-memory.py.txt) |
| [sector-transfer](repro/sector-transfer/) | `python -B nov19-sector-average-check.py` | Routine | [Log](repro/receipts/sector-transfer/nov19-sector-average-check.py.txt) |
| [sector-transfer](repro/sector-transfer/) | `python -B nov19-center-independent-large.py` | Extended | [Log](repro/receipts/sector-transfer/nov19-center-independent-large.py.txt) |
| [sector-transfer](repro/sector-transfer/) | `python -B nov19-center-independent-extended.py` | Extended | [Log](repro/receipts/sector-transfer/nov19-center-independent-extended.py.txt) |
| [single-sos](repro/single-sos/) | `python -B verify-moe-degree4-sos.py` | Extended | [Log](repro/receipts/single-sos/verify-moe-degree4-sos.py.txt) |

## Additional moment certificates

From this directory run the [additional checker](proofs/support/check.py) using `python -B proofs/support/check.py`. It builds a temporary copy of the supporting files and imports the polynomial routines from the local sector-transfer suite. It verifies the 100-key positive moment point, the 48-, 256- and 4096-key rational bounds, completeness of the fourteen blocks at 4096, the positive degree-three point and the distinct-key negative square. The program uses the Python standard library. The 41-key square and the later spectral transfers remain in the command table above. See the [transfer proof](papers/transfer-moments/main.pdf) for the reduction from full Gram matrices to the finite tests.

See the [entry review](REVIEW.md#execution-record) for the command IDs and results for this edition.

## Reading copy

[The reading copy](Q23.pdf) contains the [article](article.pdf) followed by the complete local papers in the order shown in the [page map](EVIDENCE.md). The document check compiles the separate sources and compares each component to its own PDF.

## Execution record

The [local verification record](CHECKS.json) identifies the applicable programs, inputs and verification times for this edition. The certificate files referred to by the manuscripts are retained as fixed inputs. A successful integrity check verifies the distribution. Use the replay commands above for recalculation.

Run the supplementary calculations automatically with `python -B verify.py --supplementary` from this entry.

## Additional exact calculation

[S020](proofs/endpoint.py) · The 4,096-key coefficient check is rerun on a temporary copy. The program checks the Gram extraction, seven positive pivots, the remaining zero block, strict concavity and both endpoint signs over the rationals.

Run `python -B verify.py --supplementary` from this directory. The [execution record](CHECKS.json) identifies this run by its supplementary number.

## Additional exact check

From the entry folder run `python -I -B proofs/independent.py`. Compare the [program](proofs/independent.py) with the [expected output](proofs/independent.json). The calculation checks the finite inequalities after substitution of the cited 76-key bound. The literature result is an input.
