"""
cv_builder.py
=============
Generic engine that turns structured CV data into a polished, minimalist
one-page-style PDF (same look as Ismail_Anis_Cherrak_CV_dev_EN.docx).

This file defines:
  1. The DATA SCHEMA (dataclasses) — the "shape" every CV must follow.
  2. The RENDERING ENGINE (build_cv) — turns a CVData object into a PDF.

You should not need to touch this file when making a new CV.
Add new CVs by editing / extending `cv_data.py` instead.
"""

import os
from dataclasses import dataclass, field
from typing import List, Optional, Tuple

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib import colors
from reportlab.lib.utils import ImageReader
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    HRFlowable,
    Image,
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle


# ---------------------------------------------------------------------------
# 1. DATA SCHEMA
# ---------------------------------------------------------------------------


@dataclass
class Link:
    label: str
    url: str


@dataclass
class ContactInfo:
    first_names: str  # e.g. "Ismail Anis"
    last_name: str  # e.g. "CHERRAK"   (rendered upper-case, bold)
    title: str  # e.g. "Full-Stack Web Developer"
    location: str
    phone: str
    email: str
    links: List[Link] = field(default_factory=list)  # portfolio, LinkedIn, ...
    photo_path: Optional[str] = None  # e.g. "photo.png" — omit for no photo


@dataclass
class Entry:
    """A single item in PROJECT EXPERIENCE / EXPERIENCE sections."""

    title: str
    date: str
    bullets: List[str] = field(default_factory=list)
    tech_stack: Optional[str] = None  # "Tech Stack: React, Node.js"
    links: List[Link] = field(default_factory=list)  # GitHub / Demo links


@dataclass
class Education:
    degree: str
    date: str
    school: str


@dataclass
class SkillCategory:
    label: str  # "Frontend", "Backend", ...
    items: str  # "React.js, Next.js"


@dataclass
class LanguageSkill:
    name: str
    level: str


@dataclass
class CertGroup:
    """A labeled group of certifications, e.g. 'Certified:' or 'Studied:'."""

    label: str
    items: List[str] = field(default_factory=list)


@dataclass
class CVData:
    contact: ContactInfo
    summary: str
    entries: List[Entry] = field(default_factory=list)
    education: List[Education] = field(default_factory=list)
    skills: List[SkillCategory] = field(default_factory=list)
    languages: List[LanguageSkill] = field(default_factory=list)
    certifications: List[CertGroup] = field(default_factory=list)

    # Order in which sections are rendered. Reorder freely per-CV without
    # touching the engine — just list the section keys you want, in order.
    # Any section with no data is skipped automatically.
    section_order: List[str] = field(
        default_factory=lambda: [
            "summary",
            "education",
            "entries",
            "skills",
            "languages",
        ]
    )

    # Localized section headings so the same engine renders EN or FR
    # (or any other language) without code changes.
    section_titles: dict = field(
        default_factory=lambda: {
            "summary": "PROFESSIONAL SUMMARY",
            "entries": "PROJECT EXPERIENCE",
            "education": "EDUCATION",
            "skills": "TECHNICAL SKILLS",
            "languages": "LANGUAGES",
            "certifications": "CERTIFICATIONS",
        }
    )


# ---------------------------------------------------------------------------
# 2. RENDERING ENGINE
# ---------------------------------------------------------------------------

ACCENT = colors.HexColor("#1b3a5c")  # near-black, matches minimalist look
RULE_COLOR = colors.HexColor("#2e6da4")
MUTED = colors.HexColor("#33475b")

MARGIN = 16 * mm


def _styles():
    ss = getSampleStyleSheet()

    ss.add(
        ParagraphStyle(
            name="CVName",
            fontName="Helvetica",
            fontSize=17,
            leading=20,
            alignment=TA_CENTER,
            textColor=ACCENT,
            spaceAfter=2,
        )
    )
    ss.add(
        ParagraphStyle(
            name="CVTitle",
            fontName="Helvetica",
            fontSize=11.5,
            leading=14,
            alignment=TA_CENTER,
            textColor=MUTED,
            spaceAfter=4,
        )
    )
    ss.add(
        ParagraphStyle(
            name="CVContact",
            fontName="Helvetica",
            fontSize=9.3,
            leading=12,
            alignment=TA_CENTER,
            textColor=MUTED,
            spaceAfter=0,
        )
    )
    ss.add(
        ParagraphStyle(
            name="SectionHeader",
            fontName="Helvetica-Bold",
            fontSize=11,
            leading=13,
            alignment=TA_LEFT,
            textColor=ACCENT,
            spaceBefore=10,
            spaceAfter=4,
        )
    )
    ss.add(
        ParagraphStyle(
            name="Body",
            fontName="Helvetica",
            fontSize=9.6,
            leading=13,
            alignment=TA_LEFT,
            textColor=MUTED,
        )
    )
    ss.add(
        ParagraphStyle(
            name="EntryTitle",
            fontName="Helvetica-Bold",
            fontSize=10,
            leading=13,
            textColor=ACCENT,
        )
    )
    ss.add(
        ParagraphStyle(
            name="EntryDate",
            fontName="Helvetica-Oblique",
            fontSize=9.3,
            leading=13,
            alignment=2,  # right
            textColor=MUTED,
        )
    )
    ss.add(
        ParagraphStyle(
            name="CVBullet",
            fontName="Helvetica",
            fontSize=9.6,
            leading=13,
            leftIndent=10,
            bulletIndent=0,
            textColor=MUTED,
            spaceAfter=1,
        )
    )
    ss.add(
        ParagraphStyle(
            name="TechStack",
            fontName="Helvetica-Oblique",
            fontSize=9,
            leading=12,
            leftIndent=10,
            textColor=MUTED,
            spaceBefore=1,
        )
    )
    ss.add(
        ParagraphStyle(
            name="SkillLine",
            fontName="Helvetica",
            fontSize=9.6,
            leading=14,
            textColor=MUTED,
        )
    )
    ss.add(
        ParagraphStyle(
            name="CVNameLeft",
            fontName="Helvetica",
            fontSize=17,
            leading=20,
            alignment=TA_LEFT,
            textColor=ACCENT,
            spaceAfter=2,
        )
    )
    ss.add(
        ParagraphStyle(
            name="CVTitleLeft",
            fontName="Helvetica",
            fontSize=11.5,
            leading=14,
            alignment=TA_LEFT,
            textColor=MUTED,
            spaceAfter=4,
        )
    )
    ss.add(
        ParagraphStyle(
            name="CVContactLeft",
            fontName="Helvetica",
            fontSize=9.3,
            leading=12,
            alignment=TA_LEFT,
            textColor=MUTED,
            spaceAfter=0,
        )
    )
    ss.add(
        ParagraphStyle(
            name="CertGroupLabel",
            fontName="Helvetica-Oblique",
            fontSize=9.6,
            leading=13,
            textColor=ACCENT,
            spaceBefore=4,
            spaceAfter=1,
        )
    )
    return ss


def _rule(story):
    story.append(
        HRFlowable(
            width="100%", thickness=0.8, color=RULE_COLOR, spaceBefore=2, spaceAfter=8
        )
    )


def _section_title(story, styles, text):
    story.append(Paragraph(text, styles["SectionHeader"]))
    story.append(
        HRFlowable(
            width="100%", thickness=0.6, color=RULE_COLOR, spaceBefore=1, spaceAfter=5
        )
    )


def _links_to_text(links: List[Link]) -> str:
    return "  |  ".join(f'<link href="{l.url}">{l.label}</link>' for l in links)


def _entry_flowable(entry: Entry, styles, avail_width):
    title_p = Paragraph(entry.title, styles["EntryTitle"])
    date_p = Paragraph(entry.date, styles["EntryDate"])
    table = Table(
        [[title_p, date_p]],
        colWidths=[avail_width * 0.68, avail_width * 0.32],
    )
    table.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 0),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
            ]
        )
    )
    return table


def build_cv(cv: CVData, output_path: str):
    """Render a CVData object into a PDF at output_path."""
    styles = _styles()

    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        leftMargin=MARGIN,
        rightMargin=MARGIN,
        topMargin=14 * mm,
        bottomMargin=14 * mm,
        title=f"{cv.contact.first_names} {cv.contact.last_name} - CV",
    )
    avail_width = doc.width

    story = []

    # --- Header -------------------------------------------------------
    full_name = f"{cv.contact.first_names} <b>{
        cv.contact.last_name.upper()}</b>"
    contact_bits = [cv.contact.location, cv.contact.phone, cv.contact.email]
    contact_line = "  |  ".join(contact_bits)

    has_photo = bool(
        cv.contact.photo_path and os.path.exists(cv.contact.photo_path))

    if has_photo:
        # Left column: name / title / contact / links, left-aligned.
        # Right column: the photo, fixed height, aspect-ratio preserved.
        photo_size = 32 * mm
        reader = ImageReader(cv.contact.photo_path)
        iw, ih = reader.getSize()
        scaled_w = photo_size * (iw / ih) if ih else photo_size
        photo_flowable = Image(cv.contact.photo_path,
                               width=scaled_w, height=photo_size)

        left_cell = [
            Paragraph(full_name, styles["CVNameLeft"]),
            Paragraph(cv.contact.title, styles["CVTitleLeft"]),
            Paragraph(contact_line, styles["CVContactLeft"]),
        ]
        if cv.contact.links:
            left_cell.append(
                Paragraph(_links_to_text(cv.contact.links),
                          styles["CVContactLeft"])
            )

        header_table = Table(
            [[left_cell, photo_flowable]],
            colWidths=[avail_width - scaled_w - 4 * mm, scaled_w],
        )
        header_table.setStyle(
            TableStyle(
                [
                    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                    ("ALIGN", (1, 0), (1, 0), "RIGHT"),
                    ("LEFTPADDING", (0, 0), (-1, -1), 0),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                    ("TOPPADDING", (0, 0), (-1, -1), 0),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
                ]
            )
        )
        story.append(header_table)
    else:
        story.append(Paragraph(full_name, styles["CVName"]))
        story.append(Paragraph(cv.contact.title, styles["CVTitle"]))
        story.append(Paragraph(contact_line, styles["CVContact"]))
        if cv.contact.links:
            story.append(
                Paragraph(_links_to_text(cv.contact.links),
                          styles["CVContact"])
            )

    story.append(Spacer(1, 6))
    _rule(story)

    # --- Section renderers ------------------------------------------------
    # Each renderer only runs if there is data for it, and section order is
    # driven entirely by cv.section_order — reorder there, not here.

    def render_summary():
        _section_title(
            story, styles, cv.section_titles.get(
                "summary", "PROFESSIONAL SUMMARY")
        )
        story.append(Paragraph(cv.summary, styles["Body"]))

    def render_entries():
        _section_title(
            story, styles, cv.section_titles.get(
                "entries", "PROJECT EXPERIENCE")
        )
        for i, entry in enumerate(cv.entries):
            story.append(_entry_flowable(entry, styles, avail_width))
            for b in entry.bullets:
                story.append(Paragraph(f"- {b}", styles["CVBullet"]))
            extra_bits = []
            if entry.tech_stack:
                extra_bits.append(f"Tech Stack: {entry.tech_stack}")
            if entry.links:
                extra_bits.append(_links_to_text(entry.links))
            if extra_bits:
                story.append(Paragraph("  |  ".join(
                    extra_bits), styles["TechStack"]))
            story.append(Spacer(1, 6 if i < len(cv.entries) - 1 else 2))

    def render_education():
        _section_title(story, styles, cv.section_titles.get(
            "education", "EDUCATION"))
        for i, edu in enumerate(cv.education):
            row = Table(
                [
                    [
                        Paragraph(f"<b>{edu.degree}</b>",
                                  styles["EntryTitle"]),
                        Paragraph(edu.date, styles["EntryDate"]),
                    ]
                ],
                colWidths=[avail_width * 0.68, avail_width * 0.32],
            )
            row.setStyle(
                TableStyle(
                    [
                        ("VALIGN", (0, 0), (-1, -1), "TOP"),
                        ("LEFTPADDING", (0, 0), (-1, -1), 0),
                        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                        ("TOPPADDING", (0, 0), (-1, -1), 0),
                        ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
                    ]
                )
            )
            story.append(row)
            story.append(Paragraph(edu.school, styles["Body"]))
            story.append(Spacer(1, 4 if i < len(cv.education) - 1 else 2))

    def render_certifications():
        _section_title(
            story, styles, cv.section_titles.get(
                "certifications", "CERTIFICATIONS")
        )
        for group in cv.certifications:
            story.append(Paragraph(group.label, styles["CertGroupLabel"]))
            for item in group.items:
                story.append(Paragraph(f"- {item}", styles["CVBullet"]))

    def render_skills():
        _section_title(
            story, styles, cv.section_titles.get("skills", "TECHNICAL SKILLS")
        )
        for skill in cv.skills:
            story.append(
                Paragraph(f"<b>{skill.label}: </b>{skill.items}",
                          styles["SkillLine"])
            )

    def render_languages():
        _section_title(story, styles, cv.section_titles.get(
            "languages", "LANGUAGES"))
        for lang in cv.languages:
            story.append(
                Paragraph(f"<b>{lang.name}: </b>{lang.level}",
                          styles["SkillLine"])
            )

    section_renderers = {
        "summary": (render_summary, lambda: bool(cv.summary)),
        "entries": (render_entries, lambda: bool(cv.entries)),
        "education": (render_education, lambda: bool(cv.education)),
        "certifications": (render_certifications, lambda: bool(cv.certifications)),
        "skills": (render_skills, lambda: bool(cv.skills)),
        "languages": (render_languages, lambda: bool(cv.languages)),
    }

    for key in cv.section_order:
        renderer = section_renderers.get(key)
        if renderer is None:
            continue
        render_fn, has_data = renderer
        if has_data():
            render_fn()

    doc.build(story)
    return output_path
