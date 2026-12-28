#!/usr/bin/env python3
"""Compile drawings on their own: python3 -B tools/compile_drawing.py drawings/laser/x.tex [...] ; the PDF goes to build/, same path."""
# Copyright 2015-2026 ℓouis
# SPDX-License-Identifier: Apache-2.0
import re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

BANK = Path(__file__).resolve().parents[1]
SHEET = "\\documentclass[10pt]{article}\n\\input{Settings/sheets/Fiches}\n\\usepackage[active,tightpage]{preview}\\PreviewEnvironment{tikzpicture}\\setlength\\PreviewBorder{4pt}\\pagestyle{empty}\n"
THESIS = "\\input{preamble}\n\\usepackage{pdflscape}\n\\newcommand{\\Emph}[1]{\\textcolor{redTelecom}{#1}}\n" + "".join(f"\\input{{Settings/{n}}}\n" for n in ("1_ALGO-Organigrammes", "1_COMNUM-Constellations", "1_OPTIQUE-FibresComposants"))


def compile_one(name):
    path = Path(name).resolve().relative_to(BANK)
    folder = BANK / "build" / path.parent
    folder.mkdir(parents=True, exist_ok=True)
    head = {"formula-sheets": SHEET, "thesis": THESIS}.get(path.parts[0], "\\input{preamble}\n")
    source = folder / path.name
    source.write_text(head + "\\begin{document}\\ifdefined\\shorthandoff\\shorthandoff{:;!?}\\fi\n\\input{" + path.with_suffix("").as_posix() + "}\n\\end{document}\n", encoding="utf-8")
    try:
        run = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", f"-output-directory={folder}", str(source)], cwd=BANK, capture_output=True, text=True, errors="replace", timeout=180)
    except subprocess.TimeoutExpired:
        return path, "more than 3 minutes"
    for end in (".aux", ".log", ".tex"):
        source.with_suffix(end).unlink(missing_ok=True)
    return path, "" if run.returncode == 0 else " ".join(re.findall(r"^!.*(?:\n.*)?", run.stdout, re.M)[:1])[:160] or "failed"


if __name__ == "__main__":
    with ThreadPoolExecutor(3) as pool:
        results = list(pool.map(compile_one, sys.argv[1:]))
    bad = [r for r in results if r[1]]
    print(f"{len(results) - len(bad)} compiled, {len(bad)} failed")
    print("\n".join(f"- {p}: {why}" for p, why in bad))
    sys.exit(bool(bad))
