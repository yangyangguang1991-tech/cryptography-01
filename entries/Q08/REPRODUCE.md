# Q08 / Reproduction

This directory is independent. Use its own `verify.py` from the directory containing `record.json`. Keep all subdirectories. Run `python -B verify.py --strict` on a clean copy for an exact SHA-256 inventory. The integrity check uses the Python standard library. On a restricted system add `--work-dir .` to use a temporary subdirectory of the current working directory. A checksum identifies bytes and cannot authenticate their author.

## Reading order

Use the distance-eight paper and the spectral directory for the strict separation. The file raw100.json in the tail directory is a distinct fourth-level example. The spectral point, its positive congruences and the operator upper bound travel together.

**Exact reconstructions.** Run `python -B verify.py --suite spectral --replay` for the integer products and congruences. Use `python -B verify.py --suite spectral --deep` to rebuild the word coefficients and all 52 blocks. The two extended commands can take tens of minutes. Keep the archive and compressed congruences intact. The assigned calculation uses the commands in the table. Auxiliary scripts in the directory supply imported definitions.

## Documents

Use the [proof guide](EVIDENCE.md) for the local derivations and scope.

The [entry source](article.tex) builds the [article](article.pdf). Run `python -B verify.py --rebuild` with pdfLaTeX and a full TeX Live installation. The script uses two to six passes without shell escape until cross-references and bookmarks stabilize. The reference build uses TeX Live 2026, pdfTeX 1.40.29 and Poppler 25.02.0. See [build details](BUILD.md) for strict page-text comparisons and separate layout diagnostics.

## What to check

**Feasible functionals.** The marked-block check and seventeen individual Young-block checks use the included raw points at 71 through 85, 100 and 177. These test a relaxation. They cannot replace a physical construction.

**Output records.** In addition to the console logs, a run directory may include its generated JSON reports. Timing fields and temporary paths can differ. These are records of the computation. The input files used by each program are under checks.

## Calculations

The commands use Python 3.12 with assertions enabled. NumPy 2.3.5 was used for the numerical or array calculations. Install it with `python -m pip install numpy==2.3.5` in a separate environment if needed.

Run `python -B verify.py --replay` for the routine commands. Use `python -B verify.py --deep` to include the expensive reconstructions. For one group add `--suite four-gap`. The wrapper copies all inputs to a temporary directory. It checks exit codes, assertions and the values in regenerated JSON files when a reference copy is present. Timing, path and platform messages can differ. Numerical or illustrative checks do not certify general analytic steps.

Each command below runs inside the named subdirectory of `repro/` on a scratch copy. The table gives the local locations for programs cited under other directory names in the technical papers. Auxiliary files in these directories can be imported modules or inputs.

| Directory | Command | Run | Saved output |
|---|---|---|---|
| [four-gap](repro/four-gap/) | `python -B check.py` | Routine | [Log](repro/receipts/four-gap/check.py.txt) |
| [four-gap](repro/four-gap/) | `python -B young.py` | Routine | [Log](repro/receipts/four-gap/young.py.txt) |
| [tail](repro/tail/) | `python -B tail.py` | Routine | [Log](repro/receipts/tail/tail.py.txt) |
| [tail](repro/tail/) | `python -B marked.py` | Extended | [Log](repro/receipts/tail/marked.txt) |
| [tail](repro/tail/) | `python -B young.py 71` | Extended | [Log](repro/receipts/tail/young-71.txt) |
| [tail](repro/tail/) | `python -B young.py 72` | Extended | [Log](repro/receipts/tail/young-72.txt) |
| [tail](repro/tail/) | `python -B young.py 73` | Extended | [Log](repro/receipts/tail/young-73.txt) |
| [tail](repro/tail/) | `python -B young.py 74` | Extended | [Log](repro/receipts/tail/young-74.txt) |
| [tail](repro/tail/) | `python -B young.py 75` | Extended | [Log](repro/receipts/tail/young-75.txt) |
| [tail](repro/tail/) | `python -B young.py 76` | Extended | [Log](repro/receipts/tail/young-76.txt) |
| [tail](repro/tail/) | `python -B young.py 77` | Extended | [Log](repro/receipts/tail/young-77.txt) |
| [tail](repro/tail/) | `python -B young.py 78` | Extended | [Log](repro/receipts/tail/young-78.txt) |
| [tail](repro/tail/) | `python -B young.py 79` | Extended | [Log](repro/receipts/tail/young-79.txt) |
| [tail](repro/tail/) | `python -B young.py 80` | Extended | [Log](repro/receipts/tail/young-80.txt) |
| [tail](repro/tail/) | `python -B young.py 81` | Extended | [Log](repro/receipts/tail/young-81.txt) |
| [tail](repro/tail/) | `python -B young.py 82` | Extended | [Log](repro/receipts/tail/young-82.txt) |
| [tail](repro/tail/) | `python -B young.py 83` | Extended | [Log](repro/receipts/tail/young-83.txt) |
| [tail](repro/tail/) | `python -B young.py 84` | Extended | [Log](repro/receipts/tail/young-84.txt) |
| [tail](repro/tail/) | `python -B young.py 85` | Extended | [Log](repro/receipts/tail/young-85.txt) |
| [tail](repro/tail/) | `python -B young.py 100` | Extended | [Log](repro/receipts/tail/young-100.txt) |
| [tail](repro/tail/) | `python -B young.py 177` | Extended | [Log](repro/receipts/tail/young-177.txt) |
| [spectral](repro/spectral/) | `python -B dec01b-strong-gram.py` | Routine | [Log](repro/receipts/spectral/dec01b-strong-gram.py.txt) |
| [spectral](repro/spectral/) | `python -B dec01b-cut-audit.py` | Routine | [Log](repro/receipts/spectral/dec01b-cut-audit.py.txt) |
| [spectral](repro/spectral/) | `python -B dec01b-rebuild-word-tables.py . rebuilt.json 4` | Extended | [Log](repro/receipts/spectral/dec01b-rebuild-word-tables.py.txt) |
| [spectral](repro/spectral/) | `python -B sectors.py` | Extended | [Log](repro/receipts/spectral/sectors.py.txt) |
| [extra-gap](repro/extra-gap/) | `python -B extend.py` | Extended | [Log](repro/receipts/extra-gap/extend.py.txt) |

See the [entry review](REVIEW.md#execution-record) for the command IDs and results for this edition.

## Reading copy

[The reading copy](Q08.pdf) contains the [article](article.pdf) followed by the complete local papers in the order shown in the [page map](EVIDENCE.md). The document check compiles the separate sources and compares each component to its own PDF.

## Execution record

The [local verification record](CHECKS.json) identifies the applicable programs, inputs and verification times for this edition. The certificate files referred to by the manuscripts are retained as fixed inputs. A successful integrity check verifies the distribution. Use the replay commands above for recalculation.

## Exact example

Match both 100-key witnesses by word and recompute their scores. This checks the identities of the inputs. The block tests certify positivity separately. Run `python -B proofs/edge_cases.py` in this folder. Compare the [program](proofs/edge_cases.py) and its [expected output](proofs/edge_cases.json). This finite example is separate from the numbered replay suite.

## Interpretation of the checks

The registered spectral commands use imported definitions. In the spectral directory, the archived modules for the previous point, center tests, level-four reduction and degree-four sums of squares have additional command-line modes for historical inputs. Use the listed commands only. In particular, the old entry points in nov19-d8-audit.py, nov19-d8-centers.py, verify-moe-degree4-sos.py, verify-moe-level4-reduction.py and dec01b-spectrum-check.py are outside the replay suite. The included point is dec01b-strong-point.json.

## An independent check by leading principal minors

From this entry folder run `python -I -B proofs/principal_minors.py`. The [checker](proofs/principal_minors.py) uses only the standard library. Compare its JSON output with the [reference values](proofs/principal_minors.json). This separate calculation can take several minutes. It reads the strong point and the archive verified against the words by D029. It uses no stored matrix factorization. The 53 archived matrices include a redundant sector. D030 reconstructs 52 inequivalent blocks.

For each matrix, multiplication by the positive common denominator gives an integer matrix. Let $`D_k`$ denote the determinant of its leading submatrix of order $`k`$, with $`D_0=1`$. After $`k`$ eliminations the remaining cell in row $`i`$ and column $`j`$ is the determinant obtained by bordering this submatrix with row $`i`$ and column $`j`$. This is true initially for the matrix entries. The two-row bordered determinant identity gives the next cell by multiplying the old cell by the pivot, subtracting the product of the corresponding pivot column and pivot row entries, and dividing by $`D_k`$. This is the Schur complement identity applied to the common leading submatrix. Each pivot is therefore $`D_{k+1}`$. A nonpositive pivot stops the computation. The checker also rejects nonexact divisions.

All 1,652 pivots are positive, so Sylvester's criterion gives positive definiteness. For each matrix the output records the SHA-256 digest of the pivots, one lowercase hexadecimal integer per line, without a prefix, with LF after the last line. Singular and indefinite matrices serve as negative controls.

This calculation also distinguishes the preliminary linear upper bound from the stricter quadratic bound. It checks the inversion interval using exact rational arithmetic and the target from the second certificate. The sum of squares calculation in the paper establishes the target itself. The strict gap exceeds $`409407/10^{11}`$ because the physical score lies strictly below the upper endpoint. No physical realization of the formal point follows.

## Additional exact check

From the entry folder run `python -I -B proofs/independent.py`. Compare the [program](proofs/independent.py) with the [expected output](proofs/independent.json). The test exercises the metadata check on one valid and several altered inputs before the longer Gram calculation.
