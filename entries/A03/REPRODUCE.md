# A03 / Reproduction

This directory is independent. Use its own `verify.py` from the directory containing `record.json`. Keep all subdirectories. Run `python -B verify.py --strict` on a clean copy for an exact SHA-256 inventory. The integrity check uses the Python standard library. On a restricted system add `--work-dir .` to use a temporary subdirectory of the current working directory. A checksum identifies bytes and cannot authenticate their author.

## Reading order

Read the reduction before inspecting the tree. Verify every leaf and every split. The four-symbol construction supplies the upper bound.

## Documents

Use the [proof guide](EVIDENCE.md) for the local derivations and scope.

The [entry source](article.tex) builds the [article](article.pdf). Run `python -B verify.py --rebuild` with pdfLaTeX and a full TeX Live installation. The script uses two to six passes without shell escape until cross-references and bookmarks stabilize. The reference build uses TeX Live 2026, pdfTeX 1.40.29 and Poppler 25.02.0. See [build details](BUILD.md) for strict page-text comparisons and separate layout diagnostics.

## What to check

**Ternary exclusion.** The [329-node tree](repro/sharing/wp-ternary-certificate.json) and [checker](repro/sharing/verify-wp-ternary.py) travel together. Read the reduction and the alphabet-four construction in the entry note.

## Calculations

The commands use Python 3.12 with assertions enabled.

Run `python -B verify.py --replay` for the routine commands. For one group add `--suite sharing`. The wrapper copies all inputs to a temporary directory. It checks exit codes, assertions and the values in regenerated JSON files when a reference copy is present. Timing, path and platform messages can differ. Numerical or illustrative checks do not certify general analytic steps.

Each command below runs inside the named subdirectory of `repro/` on a scratch copy. The table gives the local locations for programs cited under other directory names in the technical papers. Auxiliary files in these directories can be imported modules or inputs.

| Directory | Command | Run | Saved output |
|---|---|---|---|
| [sharing](repro/sharing/) | `python -B verify-wp-ternary.py` | Routine | [Log](repro/receipts/sharing/verify-wp-ternary.py.txt) |

See the [entry review](REVIEW.md#execution-record) for the command IDs and results for this edition.

## Reading copy

[The reading copy](A03.pdf) contains the [article](article.pdf) followed by the complete local papers in the order shown in the [page map](EVIDENCE.md). The document check compiles the separate sources and compares each component to its own PDF.

## Ordered support search

From this entry directory run `python -I -B repro/sharing/support_search.py` with Python 3.10 or later. No external libraries are required. This supplementary command is separate from `--replay`. Compare the [saved output](repro/receipts/sharing/support_search.py.txt) with the new run. The [program](repro/sharing/support_search.py) branches over ordered supports without reading the proof tree. It also checks both four-symbol constructions.

For the tree check run `python -I -B repro/sharing/verify-wp-ternary.py` with assertions enabled. The default input is next to the script. As a negative control, save a copy of the JSON certificate in a temporary directory, replace its `proof` value by an empty object, and pass that copy as the final argument. Rejection with a nonzero exit status is expected. Leave the released input intact. See the [comparison](COMPARISON.md).

## Execution record

The [local verification record](CHECKS.json) identifies the applicable programs, inputs and verification times for this edition. The certificate files referred to by the manuscripts are retained as fixed inputs. A successful integrity check verifies the distribution. Use the replay commands above for recalculation.

The supplementary command checks five damaged variants of the proof certificate as well as the independent support search. The validator must reject each variant for the specified reason. See [the local record](CHECKS.json) for their hashes.

Run the supplementary calculations automatically with `python -B verify.py --supplementary` from this entry.

## Interpretation of the checks

The independent ternary checker validates the parameters and the two control alphabets, reconstructs all clauses and checks 329 visited nodes and 165 closures. Its standalone entry point refuses optimized Python (-O and -OO). The [negative tests](proofs/negative_controls.json) specify both ordinary and optimized invocations. Run `python -I -B proofs/test_controls.py` to repeat those checks.
