#!/usr/bin/env python3
"""
build.py
========
CLI to render one or all CVs defined in cv_data.py into PDFs.

Usage:
    python3 build.py                 # builds all CVs in CVS registry
    python3 build.py CV_DEV_EN       # builds just one
    python3 build.py CV_DEV_EN CV_DEV_FR   # builds a specific subset

Output PDFs are written next to this script, named after the variable
(e.g. CV_DEV_EN.pdf), unless you edit OUTPUT_DIR below.
"""

import sys
import os

from cv_builder import build_cv
from cv_data import CVS

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))


def main():
    targets = sys.argv[1:] or list(CVS.keys())

    for name in targets:
        if name not in CVS:
            print(f"[skip] Unknown CV '{name}'. Available: {', '.join(CVS.keys())}")
            continue
        cv = CVS[name]
        out_path = os.path.join(OUTPUT_DIR, f"{name}.pdf")
        build_cv(cv, out_path)
        print(f"[ok] {name} -> {out_path}")


if __name__ == "__main__":
    main()
