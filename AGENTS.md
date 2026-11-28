# AGENTS.md — CV Project (Zhang Qingfeng)

## Project Overview

This is a personal Curriculum Vitae (CV) project for **Zhang Qingfeng** (张庆峰), a PhD candidate in Hydrology and Water Resources at Wuhan University. The project maintains his CV in multiple output formats (LaTeX/PDF and Word/DOCX), a personal academic website, and small utilities for document formatting and certificate text extraction.

## Directory Structure

```
cv-master/
├── CV/
│   ├── latex/
│   │   ├── cv.tex                          # Single authoritative CV source (XeLaTeX)
│   │   └── _build/                         # Compilation output (Git-ignored)
│   ├── current/                            # Current deliverables
│   │   ├── Qingfeng_Zhang_CV.pdf           # Current PDF
│   │   └── Qingfeng_Zhang_CV.docx          # Current DOCX
│   └── archive/                            # Historical versions (byte-for-byte preserved)
│       ├── 2026-01-01/                     # 260101 DOCX
│       ├── 2026-06-08/                     # 260608 tex/pdf/docx
│       ├── 2026-11-28_preacademic/         # 261128 tex/pdf/docx
│       └── 2026-11-28_academic/            # 261128_Academic tex/pdf/docx
├── Figure/                                 # Source portrait image
├── docs/
│   ├── lab-website-update.md               # Text + CV handoff for the lab website
│   └── CV_CHANGELOG.md                     # Version history
├── tools/
│   ├── extract_cert.py                     # Extract text from certificate PDFs
│   └── format_cv_docx.py                   # Pandoc DOCX layout pass (CLI arg)
├── .github/workflows/deploy.yml            # GitHub Pages deployment workflow
├── Website/                                # Personal academic website
│   ├── index.html                          # Single-page site (all CV sections)
│   ├── styles.css                          # Styles (blue academic theme)
│   ├── cv.pdf                              # Downloadable CV (byte-identical to current PDF)
│   ├── profile.jpg
│   ├── logo.svg
│   ├── favicon.png
│   └── apple-touch-icon.png
├── .gitignore
├── AGENTS.md                               # This file
└── README.md
```

Historical submission cover letters and certificate extracts are **not** stored in this public repository. They live in a private archive outside the repo.

## File Naming Convention

The current deliverables use stable names: `CV/latex/cv.tex`, `CV/current/Qingfeng_Zhang_CV.pdf`, `CV/current/Qingfeng_Zhang_CV.docx`, `Website/cv.pdf`.

Archived versions keep the pattern `cv-Zhang Qingfeng_YYMMDD.ext` under `CV/archive/<date>/`:

- `2026-01-01` = 260101 DOCX
- `2026-06-08` = 260608 tex/pdf/docx
- `2026-11-28_preacademic` = 261128 tex/pdf/docx
- `2026-11-28_academic` = 261128_Academic tex/pdf/docx

When updating the CV: edit `CV/latex/cv.tex`, recompile twice with XeLaTeX, regenerate the DOCX, then copy the PDF to `CV/current/` and `Website/cv.pdf`. Archive the previous current files before replacing them, and verify all three PDF copies share the same SHA-256.

## Technology Stack

### LaTeX / XeLaTeX

- **Compiler**: XeLaTeX (required — uses `fontspec` for system fonts)
- **TeX Distribution**: TeX Live 2025
- **Key Packages Used**:
  - `geometry` — A4, 18 mm left/right, 15 mm top, 14 mm bottom
  - `fontspec` — system font loading (Times New Roman for body, Arial for sans-serif)
  - `titlesec` — custom section heading formatting
  - `enumitem` — compact list spacing
  - `hyperref` — PDF hyperlinks and metadata
  - `fancyhdr` / `lastpage` — running header and page numbers
  - `xcolor` — custom colors (`sectioncolor` RGB 25,59,103)
- **Document class**: `article`, 10pt, A4 paper
- **Output**: 2-page PDF

### Website

- Plain static HTML5 + CSS3, no JavaScript, no build step. Single page with anchor navigation.
- Sections: About Me, Publications, Research Experience, Conference Presentations, Honors & Awards, Skills. The sidebar carries research interests, education, and contact.
- Responsive design (breakpoints 960px / 600px). Deployed via GitHub Pages.

### Python

- **Runtime**: Python 3.12
- **Dependency**: `PyPDF2` (used in `tools/extract_cert.py`), `python-docx` (used in `tools/format_cv_docx.py`)
- No `requirements.txt`, `pyproject.toml`, or virtual environment setup exists.

## Build and Test Commands

### Compile the CV (LaTeX → PDF)

```bash
# From within CV/latex directory
cd CV/latex
xelatex -interaction=nonstopmode -halt-on-error -output-directory=_build cv.tex

# To ensure bookmarks resolve correctly (from .out), run twice:
xelatex -interaction=nonstopmode -halt-on-error -output-directory=_build cv.tex
```

The first comment line (`% !TEX program = xelatex`) serves as a directive for editors like TeXstudio to auto-select the XeLaTeX compiler.

Acceptance checks: exit code 0, `Output written ... (2 pages)`, no `!` errors, no `Overfull \hbox`.

### Regenerate the DOCX (LaTeX → Word)

```bash
pandoc "CV/latex/cv.tex" -o "$env:TEMP/cv_raw.docx" --from latex
python tools/format_cv_docx.py "$env:TEMP/cv_raw.docx"
Copy-Item "$env:TEMP/cv_raw.docx" "CV/current/Qingfeng_Zhang_CV.docx" -Force
```

The layout pass sets A4/margins, Times New Roman 10.5 pt, section colors, and a page-number footer. Verify the result with Word COM page count only; do not require pixel parity with the PDF.

### Run the Certificate Extraction Script

```bash
python tools/extract_cert.py <path-to-certificate.pdf>
```

The script takes the PDF path as a CLI argument (no more hardcoded path) and prints each page's text with UTF-8 output.

## CV Content Sections

The CV is organized into the following sections (in order):

1. **Header** — Name, title line (Urban Hydroclimate & Scientific AI), affiliation, email/website/research-group links
2. **Education** — Ph.D. in Hydrology and Water Resources at Wuhan University (2024–present, supervisor Prof. Jiyun Song), B.Eng. at Northwest A&F University (2020–2024, supervisor Prof. Yi Li)
3. **Research Interests** — 4 items (urban hydroclimate and heat extremes; urban climate modeling and NWP; physics-informed ML and scientific AI; climate adaptation)
4. **Publications** — 2 peer-reviewed (Building and Environment 2026; Water 2022) + 3 under review (Science Advances; Sustainable Cities and Society; Building and Environment)
5. **Doctoral Research** — 3 subprojects (urban expansion and heatwaves; HyperClim-Former; UrbanNowCast)
6. **Selected Conference Presentations** — 7 selected in CV; complete list of 11 on the website
7. **Honors & Awards** — 8 selected in CV; complete list of 12 on the website
8. **Technical Skills** — 5 categories (numerical modeling and HPC; scientific AI; scientific programming; geospatial data; languages)
9. **Additional Research Experience** — 2 undergraduate projects (Yellow River Basin; robot vision)

## Custom LaTeX Commands

The `.tex` file defines two convenience commands:

- `\pubdoi{doi}` — Renders a non-breaking, clickable `doi:` link.
- `\project{title}{date}` — Renders a research subproject heading with a right-aligned date.

## Code Style Guidelines

### LaTeX

- The `.tex` file uses single-line commenting (no block comments) with `% === SECTION NAME ===` style section dividers.
- Indentation: 4 spaces inside environments, except `itemize` bodies which use 4 spaces as well.
- The file encoding is UTF-8 (required for XeLaTeX with `fontspec`).
- Line endings: LF (Unix-style), though the environment is Windows.
- When editing: **do not change the `% !TEX program = xelatex` magic comment** on line 1.

### Python

- `tools/extract_cert.py` uses a flat procedural style with no function definitions. Keep it simple.
- Line endings: LF. Output is UTF-8 via `sys.stdout.reconfigure`.
- Basic error handling: missing argument, unreadable PDF, per-page extraction errors.

### Website

- Content is authored in `index.html` directly; `styles.css` holds all styling. No templates or generators.
- **Keep the website in sync with the LaTeX CV** — the LaTeX source is the authoritative content source. When the CV changes, update the site sections (publications, conferences, awards) to match.

## Security Considerations

- The CV contains personal information (email, academic history, awards). Keep `AGENTS.md` general — do not duplicate sensitive content in this file.
- No credentials or secrets are present in this repository. Do not commit tokens or absolute local paths.

## Notes

- There is **no test suite**, but a GitHub Actions workflow (`.github/workflows/deploy.yml`) deploys `Website/` to GitHub Pages on every push to `main`.
- `CV/latex/cv.tex` is the single authoritative content source. DOCX is regenerated via pandoc plus `tools/format_cv_docx.py`; the website is edited by hand and must be kept in sync with the LaTeX source.
- `CV/latex/_build/` holds all compilation artifacts (`.aux`, `.log`, `.out`, `.pdf`) and is ignored by Git.
- Three PDF copies (`CV/latex/_build/cv.pdf`, `CV/current/Qingfeng_Zhang_CV.pdf`, `Website/cv.pdf`) must be byte-identical; verify with SHA-256 after every update.
- The website is deployed to GitHub Pages from this repository's `Website/` folder.
