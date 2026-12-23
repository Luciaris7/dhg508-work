# paper/ — how this was built

Everything here is generated or compiled from four hand-edited files:
`evidence.csv`, `main.tex`, `references.bib`, and `docs/make_schematic.py`
(one level up). Nothing in the table is typed by hand.

## Files

| File | Hand-edited? | What it is |
| --- | --- | --- |
| `evidence.csv` | **yes** | `claim,evidence,locator,level,limit`; `level` is 据 / 推断 / 设 |
| `main.tex` | **yes** | the paper, six sections, biblatex-chicago |
| `references.bib` | **yes** | three scholarly works (with reading status) + seven games + the live build |
| `make_evidence_table.py` | rarely | CSV → LaTeX; column widths tuned so file paths do not overrun the next column |
| `evidence-table.tex` | **no** | generated — `python make_evidence_table.py` |
| `schematic.png` | **no** | generated — `python ../docs/make_schematic.py` |
| `design-paper.pdf` | **no** | compiled |

## Overleaf build verified on 23 December 2026

The committed [six-page PDF](design-paper.pdf) was downloaded from Overleaf after compiling `main.tex` with XeLaTeX on TeX Live 2026. The upload contained the six source files listed below. Overleaf generated the bibliography from `references.bib`. The PDF contains the schematic, ten evidence rows, eight notes and eleven bibliography entries.

1. Zip `main.tex`, `references.bib`, `schematic.png`, `evidence.csv`, `evidence-table.tex` and `make_evidence_table.py` at the archive root.
2. In Overleaf, create a project from the ZIP file. Choose `main.tex` as the main document and **XeLaTeX** as the compiler in Settings.
3. Recompile. The first XeLaTeX run reached the free account's time limit. A second run with the cache intact produced the PDF.
4. Check the Chinese characters on pages 1 and 4 and the bibliography on page 6. The log reported three font warnings for CJK italic and monospaced variants and their fallback. The characters are legible in the downloaded copy.
5. Use **Download PDF** and save the output as `design-paper.pdf`. Keep any online source edits in sync with this directory.

The [November PDF](https://github.com/Luciaris7/dhg508-work/blob/22b041fa6ed2349161af5eb00e61db5860cf91fe/week11/paper/design-paper.pdf) and [original source](https://github.com/Luciaris7/dhg508-work/blob/22b041fa6ed2349161af5eb00e61db5860cf91fe/week11/paper/main.tex) remain in the earlier commit.

## Locally

Needs XeLaTeX plus `biber`, `biblatex-chicago`, `xeCJK`, `csquotes`, `setspace`,
`graphicx`, `booktabs`, `array`.

```bash
cd paper
python make_evidence_table.py
xelatex -interaction=nonstopmode main.tex
biber main
xelatex -interaction=nonstopmode main.tex
xelatex -interaction=nonstopmode main.tex   # 3rd pass resolves figure/table refs
cp main.pdf design-paper.pdf
```

On a Windows machine that has the Noto Serif CJK SC OTF files but where XeTeX's
font enumeration cannot see them yet, pass the directory on the command line:

```bash
xelatex -interaction=nonstopmode "\def\CJKFontPath{C:/path/to/fonts/}\input{main.tex}"
biber main
xelatex -interaction=nonstopmode "\def\CJKFontPath{C:/path/to/fonts/}\input{main.tex}"
```

`fonts/` only needs `NotoSerifCJKsc-Regular.otf` and `NotoSerifCJKsc-Bold.otf`.
The hook lives in `main.tex` right after the template's font chain and is inert on
Overleaf, where `\CJKFontPath` is undefined and the family resolves by name.
Without the hook a local build still succeeds — it simply falls back to SimSun,
which is what the earlier draft of this PDF used.

## Two things that will bite

- **`\autocite[page]{key}` goes after the punctuation**, not before it. Chicago
  notes style treats a note attached mid-sentence differently.
- **Page locators refer to the version actually read.** Two of the three articles
  were read as preprints / accepted manuscripts, so the page numbers in the text
  are those documents' pages, not the publisher's. `references.bib` records which
  version, per entry.
