# Readable revision summary (`penson-kolb-holstein-pair-odlro`)

## What moved where
- Added an opening unnumbered **Overview** section (`paper/main.tex`) before the table of contents summarizing the problem, key modifications, scope, and limitations in plain language.
- Added **Table 1** (`tab:glance`, *Results at a glance*) in the Overview section; the original 15-point table (`tab:rows`) is now **Table 2**.
- Added **Figure 1** (`paper/figures/pk_holstein_mechanism.pdf`) and **Figure 2** (`paper/figures/pk_holstein_results.pdf`) in the Overview section.
- Moved all eleven `\begin{proof}...\end{proof}` blocks verbatim from Sections 2–6 into **Appendix C** (*Proofs*) in `paper/main.tex`, leaving short proof pointers (`Proof in Appendix~\ref{app:proofs}.`) in the main text.
- Updated the byline in `paper/main.tex` to include `% AFFILIATION: confirm with Davis at submission` and `davisrens@gmail.com`.
- Added a plain-language **Summary**, key PNG figure (`paper/figures/pk_holstein_results.png`), and compact results table at the top of `README.md` while keeping all existing DOIs, replay instructions, licence, and citations below.

## New figures and data sources
- `paper/figures/pk_holstein_mechanism.pdf` (+ `.png`, 1311 px wide): Bipartite reflection-positivity schematic with odd-sublattice phonon parity and 3-stage proof pipeline. Source: `paper/main.tex` Sections 3–6 and Appendix A; generator `paper/figures/make_figures.py`.
- `paper/figures/pk_holstein_results.pdf` (+ `.png`, 1358 px wide): Panel A plots certified lower bounds $m_{\mathrm{ODLRO}}^2$ and $m_0^2$ with $T_0/J$ across all 15 parameter points; Panel B decomposes the sum-rule cost $c(r,e,\beta_0)$ at the coupling boundary ($U=0,\kappa=0,\alpha=\frac12,T_0=0.06J$). Source: `paper/main.tex` Table 2 (`tab:rows`), `replay/probe_xover.txt`, `replay/probe_static.txt`; generator `paper/figures/make_figures.py`.

## Build, page counts, and PDF hash
- Build command: `cd paper && SOURCE_DATE_EPOCH=1795132800 tectonic -X compile --keep-logs main.tex` (exit code 0, zero undefined references, zero overfull warnings, zero underfull boxes).
- Page count before: 28 pages.
- Page count after: 32 pages.
- Final PDF (`paper/main.pdf`) SHA-256: `6db9ec08d65d130dfd906e170da75fac9d6af7c90336a25462acb553d0823966` (397040 bytes).

## Verbatim check
Command:
```sh
python -c "import subprocess, re, pathlib; old=subprocess.check_output(['git','show','origin/main:paper/main.tex'], text=True); new=pathlib.Path('paper/main.tex').read_text(); pat=re.compile(r'\\\\begin\\{(theorem|lemma|proposition|corollary|definition|remark|proof)\\}.*?\\\\end\\{\\1\\}', re.S); a=[re.sub(r'\\s+',' ',m.group(0)).strip() for m in pat.finditer(old)]; b=[re.sub(r'\\s+',' ',m.group(0)).strip() for m in pat.finditer(new)]; print('old:', len(a), 'new:', len(b), 'set-equal:', set(a)==set(b), 'multiset-equal:', sorted(a)==sorted(b))"
```
Output:
```text
old: 34 new: 34 set-equal: True multiset-equal: True
```
