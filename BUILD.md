# Build notes for the released PDF

The released `paper/main.pdf` is the byte output of one build of `paper/main.tex` with the data
availability paragraph carrying the two archival identifiers of this release:

```sh
cd paper
SOURCE_DATE_EPOCH=1795132800 tectonic -X compile --keep-logs main.tex
```

Tectonic `0.17.0` (Windows x86_64 release, `xtask -X compile`), TeX Live bundle fetched by
Tectonic. The fixed epoch makes the build reproducible: a second build of the same sources in a
separate empty directory produced identical bytes, SHA-256
`6db9ec08d65d130dfd906e170da75fac9d6af7c90336a25462acb553d0823966`, 397040 bytes, MD5
`8e329318bbc57f7db8881ffd88da1eab`, 32 pages.

Log statistics of the released build (`main.log`, 20090 bytes):

- exit code `0`, `Output written on main.xdv (32 pages, 258220 bytes)`
- `0` overfull boxes, `0` underfull boxes
- `0` undefined references or citations, `0` LaTeX or package warnings, `0` missing glyphs
- empty bibliography log apart from the plain BibTeX banner (`main.blg`, 185 bytes)

The released PDF carries five external links, extracted from its own link annotations:
`https://doi.org/10.5281/zenodo.24433375`, `https://doi.org/10.5281/zenodo.24433377`,
`https://github.com/SuperMatics-Inc/penson-kolb-holstein-pair-odlro`, and the two cited release
identifiers `https://doi.org/10.5281/zenodo.24428099` and `https://doi.org/10.5281/zenodo.24428101`.

The readable revision of `paper/main.tex` (SHA-256
`fd8318701fbf4b1a83e9f133a3ed70a1853418cc2ccd7808af9c772661fc1fb6`) reorganizes the reviewed
manuscript (`origin/main` SHA-256 `f1f024f48cec33549b2a653531b194aa8c1e260a84b404c95748c09550ac3ab7`)
with an Overview section, summary table, and figures, and moves the full proofs verbatim to
Appendix C (see `CHANGES-READABLE.md`). `paper/refs.bib` is unchanged,
SHA-256 `d856455dd8ce068d6f491f35175b98153d829388b97f718a4c99b528360bc8bd`.
