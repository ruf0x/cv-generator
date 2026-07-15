# Notes:
```
python3 build.py --profile fullstack --lang en --photo yes
python3 build.py --list   # see everything it detects
```
# CV LaTeX Project

Generates your CV as PDFs, per profile (job type) and per language, with or
without your photo — all from one LaTeX template.

## 1. Install LaTeX on Ubuntu

```bash
sudo apt update
sudo apt install -y texlive-latex-base texlive-latex-extra texlive-latex-recommended texlive-lang-french texlive-lang-german
```

- `texlive-latex-base` / `texlive-latex-extra` / `texlive-latex-recommended`: the LaTeX packages this project uses (helvet, titlesec, enumitem, hyperref, ragged2e, etc.)
- `texlive-lang-french` / `texlive-lang-german`: needed for correct French/German typography (accents, spacing, hyphenation) via `babel`. Skip `texlive-lang-german` if you never build a `_de` CV.

You also need Python 3 (already on Ubuntu by default) — no extra pip packages required, `build.py` only uses the standard library.

## 2. Project layout

```
cv-latex/
├── cv.cls              # the CV design (colors, fonts, layout) — edit once, applies to all CVs
├── main.tex            # driver file, do not edit for day-to-day use
├── build.py             # the build script — run this
├── data/
│   ├── fullstack_en.tex   # Full-Stack Developer CV, English
│   ├── fullstack_fr.tex   # Full-Stack Developer CV, French
│   ├── network_en.tex     # Network Engineer CV, English (placeholder — fill in)
│   ├── network_fr.tex     # Network Engineer CV, French  (placeholder — fill in)
│   ├── cyber_en.tex       # Cybersecurity CV, English    (placeholder — fill in)
│   ├── cyber_fr.tex       # Cybersecurity CV, French     (placeholder — fill in)
│   ├── _template_en.tex   # blank template to copy for a NEW profile (English)
│   └── _template_fr.tex   # blank template to copy for a NEW profile (French)
├── img/
│   └── image.png        # <- put your photo here, named exactly "image.png"
└── output/               # <- built PDFs land here
```

Each data file is named `<profile>_<lang>.tex`. `build.py` auto-discovers
every file matching that pattern — you never have to register a file
manually.

## 3. Add your photo

Drop a photo into the project as:

```
img/image.png
```

Portrait orientation works best (the layout expects roughly a 3.1cm × 3.6cm
box, so a headshot cropped to a similar ratio looks best — it'll be scaled
to fit either way).

## 4. Build the CVs

```bash
cd cv-latex
python3 build.py
```

That builds **every** profile × language combination found in `data/`,
each **with and without** the photo, into `output/`, for example:

```
output/Ismail_Anis_Cherrak_CV_FullStack_EN.pdf
output/Ismail_Anis_Cherrak_CV_FullStack_EN_NoPhoto.pdf
output/Ismail_Anis_Cherrak_CV_FullStack_FR.pdf
output/Ismail_Anis_Cherrak_CV_FullStack_FR_NoPhoto.pdf
output/Ismail_Anis_Cherrak_CV_NetworkEngineer_EN.pdf
... etc.
```

### Build only what you need

```bash
# List every profile/lang combo it can see
python3 build.py --list

# Only the full-stack dev CV
python3 build.py --profile fullstack

# Only English versions
python3 build.py --lang en

# One specific PDF, with photo only
python3 build.py --profile fullstack --lang en --photo yes

# One specific PDF, no photo
python3 build.py --profile cyber --lang fr --photo no
```

`--photo` accepts `yes`, `no`, or `both` (default `both`).

## 5. Add a new profile later (e.g. UI/UX)

1. Copy the templates:
   ```bash
   cp data/_template_en.tex data/uiux_en.tex
   cp data/_template_fr.tex data/uiux_fr.tex
   ```
2. Fill in `uiux_en.tex` / `uiux_fr.tex` with your real content (job title,
   summary, projects, skills — see any existing file for the exact command
   syntax: `\cventry{}{}{}`, `\cvskillrow{}{}`, etc.)
3. (Optional) In `build.py`, add a nicer output label:
   ```python
   PROFILE_LABELS = {
       "fullstack": "FullStack",
       "network": "NetworkEngineer",
       "cyber": "Cybersecurity",
       "uiux": "UIUXDesigner",   # <- add this line
   }
   ```
   If you skip this step it still works — it'll just title-case the key,
   e.g. `Uiux`.
4. Build it:
   ```bash
   python3 build.py --profile uiux
   ```

## 6. Add a new language later (e.g. German)

1. Add `data/<profile>_de.tex` (copy an existing `_en.tex` file and
   translate it).
2. `main.tex` already knows how to typeset German via `babel` — nothing
   else to configure. Just make sure `texlive-lang-german` is installed
   (see step 1).
3. Build with `python3 build.py --lang de`.

## 7. Editing the design (colors, fonts, spacing)

Everything visual lives in `cv.cls`:

- `cvblue` / `cvgray` / `cvline` — the three colors used (accent blue,
  body gray, the thin rule under section headers)
- `\titleformat{\section}` — section header style
- `\cvheader` — the top block (name, title, contact lines, photo)
- `\cventry` — a project/experience block with bullets

Edit `cv.cls` once and every CV (every profile, every language) picks up
the change automatically next time you run `build.py`.

## Troubleshooting

- **"File `img/image.png` not found" but photo still doesn't show**:
  `\cvheader` silently skips a missing photo (via `\IfFileExists`) rather
  than erroring, so double check the exact filename/path and that you
  passed `--photo yes` (or the default `both`).
- **`! Package babel Error: Unknown option 'french'`**: install
  `texlive-lang-french` (and `texlive-lang-german` for German).
- **Want to see the raw LaTeX log for a failed build**: check
  `.build/<jobname>.log` after a failed run — `build.py` also prints the
  tail of it to the terminal.
