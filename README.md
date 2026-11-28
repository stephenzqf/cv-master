# cv-master

Academic CV and personal website for Qingfeng Zhang (Wuhan University).

## Layout

- `CV/latex/cv.tex` — authoritative CV source (XeLaTeX).
- `CV/latex/_build/` — compilation output (ignored by Git).
- `CV/current/` — current PDF and DOCX deliverables.
- `CV/archive/` — frozen historical versions.
- `Website/` — hand-edited static site and `cv.pdf`; GitHub Pages root.
- `docs/` — lab-website handoff text and changelog.
- `tools/` — DOCX layout pass and certificate text extraction.

## Build

```powershell
cd CV\latex
xelatex -interaction=nonstopmode -halt-on-error -output-directory=_build cv.tex
xelatex -interaction=nonstopmode -halt-on-error -output-directory=_build cv.tex

cd ..\..
pandoc "CV/latex/cv.tex" -o "$env:TEMP/cv_raw.docx" --from latex
python tools/format_cv_docx.py "$env:TEMP/cv_raw.docx"
Copy-Item "$env:TEMP/cv_raw.docx" "CV/current/Qingfeng_Zhang_CV.docx" -Force
Copy-Item "CV/latex/_build/cv.pdf" "CV/current/Qingfeng_Zhang_CV.pdf" -Force
Copy-Item "CV/latex/_build/cv.pdf" "Website/cv.pdf" -Force
```

Verify the PDF is two pages, has no `Overfull \hbox`, and that the three PDF copies share one SHA-256.

## Notes

- Do not commit or push without explicit approval; pushing to `main` triggers the GitHub Pages deployment.
- Historical cover letters and certificate extracts are kept outside this public repository.
