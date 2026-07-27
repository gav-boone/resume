# /// script
# requires-python = ">=3.11"
# dependencies = ["reportlab"]
# ///

from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, HRFlowable
import re

MD_FILE = "portfolio.md"
PDF_FILE = "Gavin_Boone_Portfolio.pdf"

BLACK     = colors.HexColor("#111111")
RULE_GREY = colors.HexColor("#bbbbbb")

doc = SimpleDocTemplate(
    PDF_FILE,
    pagesize=LETTER,
    leftMargin=0.65 * inch,
    rightMargin=0.65 * inch,
    topMargin=0.55 * inch,
    bottomMargin=0.55 * inch,
)

def style(name, **kw):
    return ParagraphStyle(name, **kw)

FONT  = "Times-Roman"
FSIZE = 11
LEAD  = 13.5

S_NAME      = style("Name",    fontName=FONT, fontSize=23, leading=27, textColor=BLACK, spaceAfter=2, alignment=1)
S_CONTACT   = style("Contact", fontName=FONT, fontSize=FSIZE, leading=LEAD, textColor=BLACK, spaceAfter=8, alignment=1)
S_SECTION   = style("Section", fontName=FONT, fontSize=FSIZE, leading=LEAD, textColor=BLACK, spaceBefore=10, spaceAfter=3)
S_PROJECT   = style("Project", fontName=FONT, fontSize=FSIZE, leading=LEAD, textColor=BLACK, spaceBefore=6, spaceAfter=2)
S_BODY      = style("Body",    fontName=FONT, fontSize=FSIZE, leading=LEAD, textColor=BLACK, spaceAfter=2)

def rule():
    return HRFlowable(width="100%", thickness=0.5, color=RULE_GREY, spaceAfter=4, spaceBefore=0)

def inline_bold(text):
    return re.sub(r'\*\*(.*?)\*\*', r'\1', text)

def linkify(text):
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2" color="#111111">\1</a>', text)

def clean(text):
    return linkify(inline_bold(text))

with open(MD_FILE, encoding="utf-8") as f:
    lines = f.readlines()

story = []
i = 0

while i < len(lines):
    line = lines[i].rstrip()

    if line.startswith("# "):
        story.append(Paragraph(line[2:], S_NAME))
        i += 1
        while i < len(lines) and not lines[i].strip():
            i += 1
        if i < len(lines) and not lines[i].startswith("#"):
            story.append(Paragraph(clean(lines[i].strip()), S_CONTACT))
            i += 1
        continue

    if line.startswith("## "):
        story.append(rule())
        story.append(Paragraph(line[3:].upper(), S_SECTION))
        i += 1
        continue

    if line.startswith("---"):
        story.append(rule())
        i += 1
        continue

    if not line:
        i += 1
        continue

    # Bold-led lines are project titles
    if line.startswith("**"):
        story.append(Paragraph(clean(line), S_PROJECT))
    else:
        story.append(Paragraph(clean(line), S_BODY))
    i += 1

doc.build(story)
print(f"Created {PDF_FILE}")
