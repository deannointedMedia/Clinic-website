from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak


ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "PROJECT_REPORT.md"
OUTPUT = ROOT / "BrightCare_Clinic_Project_Report.pdf"


styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="CoverTitle", parent=styles["Title"], alignment=TA_CENTER, fontSize=24, leading=30, textColor=colors.HexColor("#123d50"), spaceAfter=20))
styles.add(ParagraphStyle(name="CoverDetail", parent=styles["Normal"], alignment=TA_CENTER, fontSize=11, leading=16))
styles.add(ParagraphStyle(name="SectionTitle", parent=styles["Heading1"], fontSize=17, leading=21, textColor=colors.HexColor("#123d50"), spaceBefore=12, spaceAfter=8))
styles.add(ParagraphStyle(name="SubsectionTitle", parent=styles["Heading2"], fontSize=13, leading=17, textColor=colors.HexColor("#1d6f82"), spaceBefore=8, spaceAfter=5))
styles.add(ParagraphStyle(name="BodyTextCustom", parent=styles["BodyText"], fontSize=10, leading=14, textColor=colors.HexColor("#18313a"), spaceAfter=7))
styles.add(ParagraphStyle(name="BulletCustom", parent=styles["BodyText"], fontSize=10, leading=14, leftIndent=18, firstLineIndent=-8, bulletIndent=8, spaceAfter=4))


def escape(value):
    return value.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def add_header_footer(canvas, document):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#dce7e4"))
    canvas.line(0.65 * inch, 0.55 * inch, 8.05 * inch, 0.55 * inch)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#64757b"))
    canvas.drawString(0.65 * inch, 0.35 * inch, "BrightCare Clinic - Project Report")
    canvas.drawRightString(7.85 * inch, 0.35 * inch, str(document.page))
    canvas.restoreState()


story = [
    Spacer(1, 1.2 * inch),
    Paragraph("BrightCare Clinic Website", styles["CoverTitle"]),
    Spacer(1, 0.25 * inch),
]

cover_details = [
    "<b>Course title and code:</b> [Enter course title and code]",
    "<b>School:</b> [Enter school name]",
    "<b>Names and matriculation numbers:</b><br/>[Enter all group member names and matriculation numbers]",
    "<b>Lecturer in charge:</b> [Enter lecturer's name]",
    "<b>Submission date:</b> 20 December 2026",
]
for detail in cover_details:
    story.append(Paragraph(detail, styles["CoverDetail"]))
    story.append(Spacer(1, 0.12 * inch))

story.append(PageBreak())

lines = SOURCE.read_text(encoding="utf-8").splitlines()
index = 0
while index < len(lines):
    line = lines[index].strip()
    if not line:
        index += 1
        continue

    if line.startswith("# "):
        index += 1
        continue
    if line.startswith("## "):
        story.append(Paragraph(escape(line[3:].strip()), styles["SectionTitle"]))
    elif line.startswith("### "):
        story.append(Paragraph(escape(line[4:].strip()), styles["SubsectionTitle"]))
    elif line.startswith("|") and line.endswith("|"):
        table_rows = []
        while index < len(lines) and lines[index].strip().startswith("|"):
            row = [cell.strip() for cell in lines[index].strip().strip("|").split("|")]
            if not all(set(cell) <= {"-", ":"} for cell in row):
                table_rows.append(row)
            index += 1
        if table_rows:
            table = Table([[escape(cell) for cell in row] for row in table_rows], repeatRows=1, hAlign="LEFT")
            table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#123d50")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
                ("FONTSIZE", (0, 0), (-1, -1), 8),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#dce7e4")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f7faf8")]),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ]))
            story.append(table)
            story.append(Spacer(1, 8))
        continue
    elif line.startswith("- "):
        story.append(Paragraph("• " + escape(line[2:].strip()), styles["BulletCustom"]))
    elif line.startswith("```"):
        code_lines = []
        index += 1
        while index < len(lines) and not lines[index].strip().startswith("```"):
            code_lines.append(escape(lines[index]))
            index += 1
        code_text = "<br/>".join(code_lines)
        code_style = ParagraphStyle(name="CodeCustom", parent=styles["Code"], fontName="Courier", fontSize=8, leading=11, leftIndent=10, rightIndent=10, borderPadding=8, backColor=colors.HexColor("#f0f4f3"))
        story.append(Paragraph(code_text, code_style))
        story.append(Spacer(1, 6))
    elif line.startswith("!["):
        story.append(Paragraph("<i>[Screenshot placeholder - insert image before submission]</i>", styles["BodyTextCustom"]))
    elif line.startswith("**") and line.endswith("**"):
        story.append(Paragraph("<b>" + escape(line.strip("*")) + "</b>", styles["BodyTextCustom"]))
    else:
        cleaned = line
        cleaned = cleaned.replace("`", "")
        story.append(Paragraph(escape(cleaned), styles["BodyTextCustom"]))
    index += 1

document = SimpleDocTemplate(
    str(OUTPUT),
    pagesize=A4,
    rightMargin=0.65 * inch,
    leftMargin=0.65 * inch,
    topMargin=0.65 * inch,
    bottomMargin=0.7 * inch,
    title="BrightCare Clinic Project Report",
    author="BrightCare Clinic Group",
)
document.build(story, onFirstPage=add_header_footer, onLaterPages=add_header_footer)
print(OUTPUT)
