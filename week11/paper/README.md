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

## On Overleaf

1. **New Project → Upload Project** and upload a zip of this folder.
2. **Menu → Compiler → XeLaTeX**.
3. **Recompile** — Biber runs automatically, then twice more for the page refs.
4. **Download PDF**, save over `design-paper.pdf`; if you edited text there, also
   **Menu → Download → Source** and copy `main.tex` / `references.bib` back.

The December revision runs to six pages, including the bibliography. Its PDF was built locally with XeLaTeX and biblatex-chicago. Biber failed to start on this Windows installation. For this build only, the bibliography data were converted from the 11 entries in `references.bib` into a temporary `main.bbl`. No generated bibliography cache is included in the source. A fresh Overleaf or Biber build remains to be checked for line breaks and pagination.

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
