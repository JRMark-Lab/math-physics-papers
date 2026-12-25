# Reading, checking and citing the papers

## Verify a result

In a paper directory, run the following commands with Python 3.11 or newer and a TeX distribution that provides TikZ, Latin Modern and the standard AMS packages.

```sh
python -I -B checks/verify.py
pdflatex -no-shell-escape -halt-on-error paper.tex
pdflatex -no-shell-escape -halt-on-error paper.tex
```

The Python checks use the standard library and require no network access. Run them with assertions enabled. The paper page lists the checks and the parts of the argument that require mathematical review. Two TeX passes resolve references. TeX timestamps and font versions can change the PDF bytes.

## Cite a version

Each note includes a BibTeX citation in `cite.bib`. Its URL uses a tag such as `mpn-001-v1.0` so later edits to the main branch do not change the cited text. The number identifies a paper across revisions. Each note is also archived on Zenodo with a DOI, which is given on its page. Significant corrections receive a new version and a dated explanation on the paper page.

## How this collection is organized

```text
papers/
  <year>/
    <number>-<short-title>/
      README.md
      paper.pdf
      paper.tex
      cite.bib
      checks/
        verify.py
```

A note may include a bibliography, figures, small public datasets, or machine-checked proofs alongside the manuscript. A numerical paper should specify its inputs, observables, error estimates and the commands that regenerate its figures. Theoretical notes should name the precise assumptions, identify any unproved inputs and separate supporting calculations from proofs.

The abstract pages, `index.html` and `sitemap.xml` are generated from `tools/papers.json`. After adding or revising a note, update that file and run `python -I tools/build_site.py`.

## Provenance

The author is J. R. Ma. The collection is maintained under the JRMark-Lab account. OpenAI Codex and Anthropic Claude contributed to exploring examples, deriving bounds and checking arguments. The AI systems are tools and are not listed as authors. Codex prepared the public text and verification scripts of MPN-001 and MPN-002. Claude prepared those of MPN-003 to MPN-005 and the version 1.1 revisions. Each version records its review status. No institutional affiliation or external endorsement is claimed.

For corrections, give the shortest reproducible counterexample or point to the exact inference in question. Keep private data and credentials out of issue reports.
