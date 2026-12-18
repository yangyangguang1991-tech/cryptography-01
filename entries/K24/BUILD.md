# Rebuilding the manuscripts

The first edition was typeset with TeX Live 2026, pdfTeX 3.141592653-2.6-1.40.29, kpathsea 6.4.2 and the bundled fonts. Text was extracted with Poppler pdftotext 25.02.0 using UTF-8 and layout mode. Use a full TeX Live installation. Engine, font and PDF extractor versions can affect line breaks and reading order. 

Run `python -B verify.py --rebuild` from the directory containing the verifier. Each source is copied to a separate temporary directory as `source.tex`. Shell escape is disabled. Every file is compiled at least twice and up to six times to settle references and bookmarks. A missing PDF text extractor produces a build-only report.

For a strict text comparison run `python -B verify.py --exact-text`. The check requires Poppler and identical page counts and page text after whitespace normalization. Raw PDF bytes can differ with document metadata. The distribution inventory separately checks the exact delivered files.

In the ordinary rebuild mode, differing text is reported with page numbers. The optional fallback requires PyMuPDF. It compares dimensions and pairs every non-whitespace character on the same page with an identical character at most five points away. Positions are paired one to one. The report labels this result **LAYOUT ONLY**. It cannot establish reading order or mathematical equality. Inspect any flagged pages against the supplied PDF. A missing character, changed page count or threshold violation fails the check.

Paper references to other entries use permanent publication targets. Every local proof listed in the evidence map is included. Use the local PDFs and TeX for offline reading.

## Build records

The [document register](BUILD-REPORT.json) gives the hashes of the source and reference PDF, the page count and the comparison result for each manuscript. It records the primary TeX packages and a second build with pdfTeX 1.40.27 from TinyTeX 2025. The older installation searched its own distribution first and used a small set of package directories from TeX Live 2026 as fallbacks. Both runs used the same Poppler extractor. This comparison does not cover every engine or extractor combination.

A fresh build using the strict page comparison in the supplied verifier checks the primary release for every distinct TeX source. Identical local copies share that test. The comparison uses the text of each page after replacing runs of whitespace with a single space. Binary PDF identity is not required.

The alternate result **text** indicates a match after whitespace normalization on every page. The label **layout** marks an extraction difference. In that case the register lists the affected pages and the maximum matched displacement in points. The values are measured on the separate manuscripts before binding. An entry register contains only its own article and supporting papers.
