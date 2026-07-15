#!/usr/bin/env python3
"""
build.py — Build CV PDFs from the LaTeX project in this folder.

Data files live in data/<profile>_<lang>.tex, e.g. data/fullstack_en.tex
Any file matching that pattern is auto-discovered — to add a new CV
(e.g. a UI/UX profile), just add data/uiux_en.tex and data/uiux_fr.tex
and this script will pick it up automatically. Files starting with an
underscore (like _template_en.tex) are ignored.

Usage:
  python3 build.py                             # build everything, both with/without photo
  python3 build.py --profile fullstack          # only the fullstack profile
  python3 build.py --lang en                    # only English
  python3 build.py --profile fullstack --lang en --photo yes
  python3 build.py --list                       # show discovered profile/lang combos

Output PDFs are written to output/ as:
  Ismail_Anis_Cherrak_CV_<Profile>_<LANG>.pdf          (with photo)
  Ismail_Anis_Cherrak_CV_<Profile>_<LANG>_NoPhoto.pdf  (without photo)
"""

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
OUTPUT_DIR = ROOT / "output"
BUILD_DIR = ROOT / ".build"

PERSON_NAME = "Ismail_Anis_Cherrak"

# Maps the short profile key (from the filename) to a nice label used in
# the output filename. Add entries here as you add new profiles.
PROFILE_LABELS = {
    "fullstack": "FullStack",
    "network": "NetworkEngineer",
    "cyber": "Cybersecurity",
}

LANG_LABELS = {
    "en": "EN",
    "fr": "FR",
    "de": "DE",
}

DATA_FILE_RE = re.compile(r"^([a-zA-Z0-9]+)_([a-z]{2})\.tex$")


def discover_combos():
    """Scan data/ and return sorted list of (profile, lang) tuples."""
    combos = []
    for f in DATA_DIR.glob("*.tex"):
        if f.name.startswith("_"):
            continue
        m = DATA_FILE_RE.match(f.name)
        if m:
            combos.append((m.group(1), m.group(2)))
    return sorted(combos)


def profile_label(profile):
    return PROFILE_LABELS.get(profile, profile.capitalize())


def lang_label(lang):
    return LANG_LABELS.get(lang, lang.upper())


def compile_one(profile, lang, photo):
    """Compile a single PDF. photo is bool. Returns path to final PDF."""
    BUILD_DIR.mkdir(exist_ok=True)
    OUTPUT_DIR.mkdir(exist_ok=True)

    photo_flag = "1" if photo else "0"
    suffix = "" if photo else "_NoPhoto"
    out_name = f"{PERSON_NAME}_CV_{profile_label(profile)}_{lang_label(lang)}{suffix}"
    jobname = out_name  # keep the pdf name identical to the final name

    tex_expr = (
        f"\\def\\CVPROFILE{{{profile}}}"
        f"\\def\\CVLANG{{{lang}}}"
        f"\\def\\CVPHOTO{{{photo_flag}}}"
        f"\\input{{main.tex}}"
    )

    cmd = [
        "pdflatex",
        "-interaction=nonstopmode",
        "-halt-on-error",
        f"-output-directory={BUILD_DIR}",
        f"-jobname={jobname}",
        tex_expr,
    ]

    # Run twice so hyperref/section links & spacing settle.
    for _ in range(2):
        result = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        if result.returncode != 0:
            log_path = BUILD_DIR / f"{jobname}.log"
            print(f"\n✗ FAILED: {profile}/{lang} (photo={photo})")
            print(f"  See log: {log_path}")
            tail = "\n".join(result.stdout.splitlines()[-25:])
            print(tail)
            return None

    built_pdf = BUILD_DIR / f"{jobname}.pdf"
    final_pdf = OUTPUT_DIR / f"{out_name}.pdf"
    shutil.copy(built_pdf, final_pdf)
    print(f"✓ {final_pdf.relative_to(ROOT)}")
    return final_pdf


def main():
    parser = argparse.ArgumentParser(description="Build CV PDFs.")
    parser.add_argument("--profile", help="Only build this profile key (e.g. fullstack)")
    parser.add_argument("--lang", help="Only build this language code (e.g. en, fr, de)")
    parser.add_argument(
        "--photo",
        choices=["yes", "no", "both"],
        default="both",
        help="Include photo, omit it, or build both variants (default: both)",
    )
    parser.add_argument("--list", action="store_true", help="List discovered profile/lang combos and exit")
    args = parser.parse_args()

    combos = discover_combos()
    if not combos:
        print(f"No data files found in {DATA_DIR}. Expected files like data/fullstack_en.tex")
        sys.exit(1)

    if args.list:
        print("Discovered profile/lang combinations:")
        for profile, lang in combos:
            print(f"  - {profile} / {lang}  ->  {profile_label(profile)}_{lang_label(lang)}")
        return

    if args.profile:
        combos = [c for c in combos if c[0] == args.profile]
    if args.lang:
        combos = [c for c in combos if c[1] == args.lang]

    if not combos:
        print("No matching profile/lang combos found for the given filters.")
        sys.exit(1)

    photo_variants = {"yes": [True], "no": [False], "both": [True, False]}[args.photo]

    print(f"Building {len(combos)} profile/lang combo(s) x {len(photo_variants)} photo variant(s)...\n")
    failures = 0
    for profile, lang in combos:
        for photo in photo_variants:
            if compile_one(profile, lang, photo) is None:
                failures += 1

    print()
    if failures:
        print(f"Done with {failures} failure(s). Check the .build/ logs above.")
        sys.exit(1)
    else:
        print(f"All done. PDFs are in {OUTPUT_DIR}/")


if __name__ == "__main__":
    main()
