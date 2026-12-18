# Reproducing this edition

[Independent checks by entry](AUDIT.md) · [Execution records for the 260 main commands and supplementary calculations](RUNS.json)

Start from one complete entry or the full checkout. On Windows keep the extraction path short. Keep nested data archives compressed. Do not normalize line endings. The attributes preserve exact bytes because some scripts verify hashes of their own inputs.

## Run from the CRY-01 directory

Begin in the folder containing volume.json, verify.py and the entries directory. The same layout applies to a checkout and the complete volume ZIP.

```text
python -B verify.py --strict
python -B verify.py --entry A03 --entry A04 --replay
python -B verify.py --entry K11 --rebuild
python -B verify.py --entry Q07 --deep
```

## Standalone entry

From inside any entry use `python -B verify.py --strict`. Run `python -B verify.py --rebuild` for the documents. Where applicable, `python -B verify.py --replay` runs the routine checks, and `python -B verify.py --deep` adds expensive calculations. Select a single group with `--suite` followed by its directory name. The local reproduction guide gives the precise commands, their outputs and their limits.

On a restricted system use `--work-dir .` if an interpreter cannot traverse the default temporary directory. The runner copies all inputs into a temporary folder and removes that folder on return. A separate writable folder can be specified instead. The integrity check verifies SHA-256 digests. Strict mode also checks inventory membership, ignoring Git metadata, local virtual environments and Python bytecode caches.

## Supplementary verification

Run `python -B verify.py --supplementary` inside an entry for its extra computations or add `--entry A03` from the volume. A full supplementary replay includes the large R06 enumeration and requires a C++17 compiler with signed 128-bit integers. The 44 supplementary runs are counted separately from the 260 main commands. They are listed in the local reproduction guides and can be run independently.

- [Q16](entries/Q16/REPRODUCE.md) checks the full and reduced graph calculations.
- [Q21](entries/Q21/REPRODUCE.md) checks the scalar identities.
- [H02](entries/H02/REPRODUCE.md) checks the 368 three-port games and the exceptional final-call policy.
- [Q04](entries/Q04/REPRODUCE.md) checks both agreement sectors at all thirty counts. Q02, Q03 and Q11 each include and execute their own copy of the reserve check. These three repeated runs are included in the 44 supplementary records.
- [Q23](entries/Q23/REPRODUCE.md) rechecks the transfer certificates and the rational Schur extraction at 4,096 keys.
- [H03](entries/H03/REPRODUCE.md) enumerates the 128 deterministic response tables for the three-holder example.
- In folders with a supplementary example runner use `python -B proofs/examples/run.py`. Read the local guide for dependencies and outputs. The folders are [F01](entries/F01/REPRODUCE.md), [F02](entries/F02/REPRODUCE.md), [F03](entries/F03/REPRODUCE.md), [F04](entries/F04/REPRODUCE.md), [F09](entries/F09/REPRODUCE.md), [F10](entries/F10/REPRODUCE.md), [F11](entries/F11/REPRODUCE.md), [F15](entries/F15/REPRODUCE.md), [F16](entries/F16/REPRODUCE.md).

## Test environment

- Python 3.12.14 with assertions enabled. The integrity check requires only the standard library.
- NumPy 2.3.5 for designated numerical and array suites. Node.js 24.12.0 for JavaScript and product expansions. No npm dependency is required.
- SciPy 1.16.3 is needed for the extended floating cross-check in Q01 and Q07. It is also used for the optional diagnostic in [Q07](entries/Q07/REPRODUCE.md). The exact proof uses integers. A C++17 compiler with 128-bit integer support is required to rerun the additional enumeration in [R06](entries/R06/REPRODUCE.md).
- TeX Live 2026 with pdfLaTeX and Poppler pdftotext 25.02.0 for the document test. The verifier disables shell escape and runs between two and six passes until references settle. The text comparison preserves page breaks and normalizes whitespace. PDF metadata and build times need not match.

The volume uses 131 named directories of checks or inputs. Across distinct suites there are 225 routine and 35 extended commands. Running all entries repeats shared work. The extended runs at large key counts can use several gigabytes and take many minutes. Schedule them individually on a machine with adequate resources.

## What success means

An integer certificate establishes the encoded finite inequalities subject to its assumptions and verifier. It does not justify an unverified mathematical reduction. The text comparison checks source alignment. It cannot detect every formula or visual error. The local scope paragraphs identify other qualifications. Do not infer that every mathematical assertion has been independently proved.

The [catalog](CATALOG.md) lists the entry structure. A local `record.json` lists input groups, command argument vectors, expected outputs and reference links. Saved output captures the release run. It may include machine-dependent timings, floating digits and normalized paths. The separate C++ enumeration in R06 reproduced the full reference JSON for both lengths. For the two directions of the physical comparison in Q08 use its [spectral calculation](entries/Q08/REPRODUCE.md). The independent full word and block reconstructions are extended commands. The [proof inventory](proof-coverage.csv) maps every statement to its local papers and check directories.

## How to interpret a replay

Every entry includes mathematical manuscripts and a routine executable check. The checks range from demonstrations of particular identities to exhaustive finite certificates. General analytic claims require the reasoning in the manuscripts and the cited results with their stated hypotheses. The local proof guide distinguishes the uses of the material. Search scripts for discovering candidates are unnecessary for verifying fixed witnesses.

Some research papers use older working titles in historical remarks or references to companion manuscripts. The local proof guides use descriptive filenames. The command tables and the input directories are the operational instructions. No earlier checkout, research directory, or remote data download is needed for the listed calculations.

## CRY-01 layout

The [catalog](catalog.json) maps short codes to permanent ICCQ identifiers. The reading copy contains the article followed by all local papers. The article source is `article.tex` and the supporting sources are under `papers`. The scripts use relative folders under `repro`. Published output appears under `repro/receipts` or alongside the certificate. [Q07](entries/Q07/REPRODUCE.md) adds an exact nodal interpolation check in `proofs/grid.py`. Each supplementary check uses a separate working copy. The repeated_placements field of RUNS.json also records 18 replays in entries with different accompanying files.

## Exact projection check for Q24

The [independent program](entries/Q24/proofs/projections.py) reconstructs two rank-four minors and all sixteen joint probabilities using integer and rational arithmetic. The probabilities sum to one and give success 6548962500861/13085741926084. See the [calculation output](entries/Q24/proofs/projections.log) and [entry instructions](entries/Q24/REPRODUCE.md). This supplementary calculation has its own record in [RUNS.json](RUNS.json).

## A03 and the ordered three-of-four exclusion

The [entry guide](entries/A03/REPRODUCE.md) gives both commands. One reconstructs the 1,703 clauses and checks a 329-node tree. The [other](entries/A03/repro/sharing/support_search.py) searches partial supports independently. See the [output](entries/A03/repro/receipts/sharing/support_search.py.txt), [source comparison](entries/A03/COMPARISON.md) and [verification data](verification.json). Five negative controls reject an empty root, a missing clause, an invalid split, a missing branch and an invalid positive control. This supplementary search is recorded separately from the routine and extended commands.


## Examples at the limits of the hypotheses

These ten tests are included in the 44 supplementary records. Each uses exact arithmetic. From the entry directory run `python -B verify.py --supplementary`.

| Entry | Example | Scope |
| --- | --- | --- |
| [Q10](entries/Q10/REPRODUCE.md) | [S026](entries/Q10/proofs/example.py) | With a fair bit and no stored information, enumerate the four deterministic decoders for two keys. A common constant answer attains one half. The analytic proof treats every key count. |
| [Q14](entries/Q14/REPRODUCE.md) | [S027](entries/Q14/proofs/example.py) | A two-key example uses real Pauli matrices and prior weights three and four. The calculation evaluates the Born probabilities of both signs and compares the copied measurement output with constant guesses. |
| [F18](entries/F18/REPRODUCE.md) | [S028](entries/F18/proofs/example.py) | Enumerate ternary faces on the constrained coordinates for one to three disjoint equality pairs. Unconstrained coordinates contribute a factor of one to success. |
| [F24](entries/F24/REPRODUCE.md) | [S029](entries/F24/proofs/example.py) | For singleton sets, distinct normalized columns are necessary and sufficient. Check every ordered five-column assignment in dimension two over the four-element field and exhibit five distinct columns in dimension three. |
| [K20](entries/K20/REPRODUCE.md) | [S030](entries/K20/proofs/example.py) | Reconstruct the four-letter source at parameter one half, condition on each Eve label, and compute the one-site harmonic expectation outside the theorem's range. |
| [L02](entries/L02/REPRODUCE.md) | [S031](entries/L02/proofs/example.py) | For two opposite atoms sharing one local observation, enumerate every cut of the five-vertex flow graph. The finite cut through an internal arc has cost two and the minimum has cost one half. |
| [L04](entries/L04/REPRODUCE.md) | [S032](entries/L04/proofs/example.py) | Both players observe the same fair bit, independent of a fair target sign. Enumerate up to five copies and maximize unanimous success at each observed string of the disconnected example. |
| [H01](entries/H01/REPRODUCE.md) | [S033](entries/H01/proofs/example.py) | For two maximal sets sharing one forced port and fair background calls, enumerate every deterministic depth-three query tree. Accept exactly the leaves compatible with a positive instance. |
| [H05](entries/H05/REPRODUCE.md) | [S034](entries/H05/proofs/example.py) | For two point masses, enumerate the ordered support inclusions. Check one-sample copying and the failure of mutual absolute continuity on the off-diagonal pairs. |
| [H06](entries/H06/REPRODUCE.md) | [S035](entries/H06/proofs/example.py) | Compute every row and column response in the five-port game. Verify the matching value one half and the obstruction to simultaneous retention two fifths at ports one and four. |

## Evidence files

[RUNS.json](RUNS.json) and each local CHECKS.json distinguish reference outputs from the current replay using the replay_output and replay_sha256 fields. The program hashes identify the executed sources. Shared commands have one execution record and a copy in every applicable folder. All checks in this edition were performed with assertions enabled. See the [per-entry counts](AUDIT.md).


## Additional arithmetic examples

Run `python -B tools/boundary.py` for exact comparisons of selected endpoints in 18 entries, including the two four-point spectra, the weighted eight-bit witness, the finite list problem and the two rational score comparisons at 179 keys. The [recorded results](tools/boundary.json) are separate from the 260 registered commands and 44 supplementary runs. These spot checks do not substitute for general proofs.

For the complete volume ZIP, use `python -B tools/check_citations.py PATH_TO_ARCHIVE --pdf`. The optional PDF annotation comparison requires pypdf. The [rendering register](PAGE-CHECKS.json) records page counts and image checks for the distinct typeset documents.


## Exact checks for the hypotheses

The 44 supplementary runs include the [A08 lifts](entries/A08/REPRODUCE.md), [F25 affine planes](entries/F25/REPRODUCE.md), [Q05](entries/Q05/REPRODUCE.md) and [Q14](entries/Q14/REPRODUCE.md) flag tests, [Q22 vectors](entries/Q22/REPRODUCE.md), [K02 rescalings](entries/K02/REPRODUCE.md) and local copies of the Q31 layer check in Q01, Q32 and Q33. For the TeX engine, diagnostic modes and cross-version limits see [Build details](BUILD.md).

## Additional controls

In [A03](entries/A03/REPRODUCE.md) the independent checker requires ordinary Python execution. It explicitly rejects optimized modes. The separate control driver covers a clean input and eight altered certificates under three interpreter settings.

The table comparison in [Q01](entries/Q01/REPRODUCE.md) and the other six entries using the same local data reads the TeX table in its own folder. It compares both matrices with [Botteron, Appendix A](https://arxiv.org/pdf/2612.27196v1#page=16), including all zero entries, two register permutations and the signs on the sixteen source terms. These tests are independent of the numbered command register.

Sixteen entries also supply a short calculation in `proofs/scope.py` and reference values in `proofs/scope.json`. These examples check the role of hypotheses or illustrate counterexamples. See the individual reproduction instructions and the corresponding arguments in the papers.

## Additional rational and structural checks

For [Q08](entries/Q08/REPRODUCE.md), [Q23](entries/Q23/REPRODUCE.md), [F18](entries/F18/REPRODUCE.md) and [H02](entries/H02/REPRODUCE.md), the entry command `python -I -B proofs/independent.py` checks specific derivations. These checks supplement the numbered runs. In the eight-bit face proof both copies of the validator now require the odd-family comparison to hold. The spectral reconstruction separately checks shapes, parities, tableau columns and seed domains.
