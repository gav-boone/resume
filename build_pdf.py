# /// script
# requires-python = ">=3.11"
# dependencies = ["reportlab"]
# ///

from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, HRFlowable
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import re

PDF_FILE = "Gavin_Boone_Resume.pdf"
MD_FILE = "resume.md"

# ── Colours ──────────────────────────────────────────────────────────────────
BLACK      = colors.HexColor("#111111")
DARK_GREY  = colors.HexColor("#333333")
MID_GREY   = colors.HexColor("#555555")
RULE_GREY  = colors.HexColor("#bbbbbb")

# ── Document ─────────────────────────────────────────────────────────────────
doc = SimpleDocTemplate(
    PDF_FILE,
    pagesize=LETTER,
    leftMargin=0.65 * inch,
    rightMargin=0.65 * inch,
    topMargin=0.55 * inch,
    bottomMargin=0.55 * inch,
)

# ── Styles ────────────────────────────────────────────────────────────────────
base = getSampleStyleSheet()

def style(name, **kw):
    return ParagraphStyle(name, **kw)

FONT = "Times-Roman"
FSIZE = 11
LEAD = 13.5

S_NAME = style("Name",
    fontName=FONT, fontSize=23, leading=27,
    textColor=BLACK, spaceAfter=2, alignment=1)

S_CONTACT = style("Contact",
    fontName=FONT, fontSize=FSIZE, leading=LEAD,
    textColor=BLACK, spaceAfter=8, alignment=1)

S_SECTION = style("Section",
    fontName=FONT, fontSize=FSIZE, leading=LEAD,
    textColor=BLACK, spaceBefore=10, spaceAfter=3)

S_JOB_TITLE = style("JobTitle",
    fontName=FONT, fontSize=FSIZE, leading=LEAD,
    textColor=BLACK, spaceBefore=0, spaceAfter=1)

S_DATE = style("Date",
    fontName=FONT, fontSize=FSIZE, leading=LEAD,
    textColor=BLACK, spaceAfter=2)

S_BODY = style("Body",
    fontName=FONT, fontSize=FSIZE, leading=LEAD,
    textColor=BLACK, spaceAfter=1)

S_BULLET = style("Bullet",
    fontName=FONT, fontSize=FSIZE, leading=LEAD,
    textColor=BLACK, leftIndent=24, firstLineIndent=-10, spaceAfter=1)

S_PROJECT_TITLE = style("ProjectTitle",
    fontName=FONT, fontSize=FSIZE, leading=LEAD,
    textColor=BLACK, spaceBefore=4, spaceAfter=1)

S_SKILLS_LABEL = style("SkillsLabel",
    fontName=FONT, fontSize=FSIZE, leading=LEAD,
    textColor=BLACK, spaceAfter=1)

# ── Helpers ───────────────────────────────────────────────────────────────────
def rule():
    return HRFlowable(width="100%", thickness=0.5, color=RULE_GREY,
                      spaceAfter=3, spaceBefore=0)

def inline_bold(text):
    """Strip **bold** markers."""
    return re.sub(r'\*\*(.*?)\*\*', r'\1', text)

def linkify(text):
    """Convert [label](url) to <a href> tags."""
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2" color="#111111">\1</a>', text)

def clean(text):
    return linkify(inline_bold(text))

# ── Parse markdown ────────────────────────────────────────────────────────────
with open(MD_FILE, encoding="utf-8") as f:
    lines = f.readlines()

story = []
i = 0

while i < len(lines):
    line = lines[i].rstrip()

    # H1 — name
    if line.startswith("# "):
        story.append(Paragraph(line[2:], S_NAME))
        i += 1
        # next non-blank line is the contact line
        while i < len(lines) and not lines[i].strip():
            i += 1
        if i < len(lines) and not lines[i].startswith("#"):
            story.append(Paragraph(clean(lines[i].strip()), S_CONTACT))
            i += 1
        continue

    # H2 — section heading
    if line.startswith("## "):
        story.append(rule())
        story.append(Paragraph(line[3:].upper(), S_SECTION))
        i += 1
        continue

    # H3 — sub-heading (not used in current md but kept for safety)
    if line.startswith("### "):
        story.append(Paragraph(clean(line[4:]), S_JOB_TITLE))
        i += 1
        continue

    # HR — skip
    if line.startswith("---"):
        i += 1
        continue

    # Bullet
    if line.startswith("- "):
        story.append(Paragraph("• " + clean(line[2:]), S_BULLET))
        i += 1
        continue

    # Bold-led lines (job titles / project titles in current md)
    if line.startswith("**"):
        # Decide style by content
        if "·" in line and any(yr in line for yr in ["20", "Present"]):
            story.append(Paragraph(clean(line), S_DATE))
        else:
            story.append(Paragraph(clean(line), S_JOB_TITLE))
        i += 1
        continue

    # Blank line
    if not line:
        i += 1
        continue

    # Default body
    story.append(Paragraph(clean(line), S_BODY))
    i += 1

# ── Build ─────────────────────────────────────────────────────────────────────
doc.build(story)
print(f"Created {PDF_FILE}")
