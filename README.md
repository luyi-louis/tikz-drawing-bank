# TikZ drawing bank

More than 3,000 drawings and plots in LaTeX (TikZ, pgfplots, circuitikz), ready to reuse in lecture notes, slides, papers and books. Apache 2.0.

![A sample of the bank](docs/preview.png)

| Folder | Drawings | Content |
|---|---|---|
| `drawings/` | 579 | university courses, one folder per subject: diffraction, interferometry, lasers, optical fibres, semiconductor devices, electromagnetic waves, analogue electronics, atomic physics and more |
| `formula-sheets/` | 2,404 | small drawings for formula sheets: mathematics, physics, chemistry, engineering, exercises |
| `thesis/` | 70 | algorithms, communication systems, diffraction gratings, fibres, polarisation |
| `Settings/` | | the colours, styles and macros they share |

Most labels are in French.

## Use a drawing

On its own, from the root of the repository:

```sh
python3 tools/compile_drawing.py drawings/laser/<name>.tex
```

The PDF goes to `build/`. It needs Python 3 and a TeX distribution with `pdflatex`.

In a document: load `Settings/` as `preamble.tex` does, then `\input` the drawing. For the drawings of `formula-sheets/`, load `Settings/sheets/Fiches.tex` instead. Those of `thesis/` also need the three `Settings/1_*.tex` files that `tools/compile_drawing.py` names. Drawings that plot a table read it from the `data/` folder beside them, by a path counted from the root of the repository.

## Colours

`dzUn` blue, `dzDeux` orange, `dzTrois` magenta, `dzQuatre` green: chosen to stay apart for a colour-blind reader. Curves also differ by their dashes. `dzRouge` is kept for light or objects that are really red.

## Where they come from

Most drawings were written or rewritten in 2026 with the help of an AI (Claude, by Anthropic), many of them from my own course notes, 2015 to 2020. They were compiled and looked at. **I have not checked every value and every curve.** A drawing that matters should be checked against a book.

When a drawing follows someone else's figure or data, its first lines say so.

**Found a mistake? Please open an issue.** The name of the file and what is wrong are enough. Suggestions are welcome too.

## Licence

Apache 2.0, ℓouis: see [LICENSE](LICENSE). You may use, change and redistribute the drawings, commercial use included, as long as you keep the licence and the notices and say what you changed. `MANIFEST.json` gives the licence and the SHA-256 of each file.
