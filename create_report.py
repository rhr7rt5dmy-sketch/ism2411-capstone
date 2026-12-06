
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image,
    PageBreak, Table, TableStyle
)
from reportlab.lib.enums import TA_CENTER
import os

OUTPUT_FILE = "finance_capstone_report.pdf"

doc = SimpleDocTemplate(
    OUTPUT_FILE,
    pagesize=letter,
    rightMargin=0.45 * inch,
    leftMargin=0.45 * inch,
    topMargin=0.35 * inch,
    bottomMargin=0.35 * inch
)

styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    "TitleCustom", parent=styles["Title"],
    fontSize=16, leading=18,
    alignment=TA_CENTER,
    textColor=colors.HexColor("#173B32"),
    spaceAfter=4
)

heading_style = ParagraphStyle(
    "HeadingCustom", parent=styles["Heading2"],
    fontSize=10, leading=12,
    textColor=colors.HexColor("#173B32"),
    spaceBefore=5, spaceAfter=2
)

body_style = ParagraphStyle(
    "BodyCustom", parent=styles["BodyText"],
    fontSize=7.5, leading=9,
    spaceAfter=3
)

story = []

with open("report_content.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

story.append(Paragraph(
    "Small-Business Loan Portfolio Analysis", title_style
))
story.append(Paragraph(
    "Finance Capstone Project", body_style
))
story.append(Spacer(1, 5))

for line in lines:
    line = line.strip()

    if not line or line.startswith("# "):
        continue

    if line.startswith("## "):
        story.append(Paragraph(line[3:], heading_style))
    else:
        story.append(Paragraph(line, body_style))

# Second page: six charts in two columns
story.append(PageBreak())
story.append(Paragraph("Supporting Visualizations", heading_style))

chart_sections = [
    ("Credit Scores by Loan Status", "charts/credit_score_by_status.png"),
    ("Interest Rates by Loan Status", "charts/interest_rate_by_status.png"),
    ("Profitability by Industry", "charts/profit_by_industry.png"),
    ("Loan Status by Industry", "charts/loan_status_by_industry.png"),
    ("Default Rates by Employee Group", "charts/default_rate_by_employee_group.png"),
    ("Default Rates by Credit Score and Employee Group",
     "charts/default_rate_by_credit_and_employee.png")
]

chart_cells = []

for title, path in chart_sections:
    if not os.path.exists(path):
        raise FileNotFoundError(f"Missing chart: {path}")

    img = Image(path)
    img._restrictSize(3.55 * inch, 1.65 * inch)

    cell = [
        Paragraph(title, heading_style),
        img,
        Spacer(1, 5)
    ]
    chart_cells.append(cell)

rows = []
for i in range(0, len(chart_cells), 2):
    rows.append([chart_cells[i], chart_cells[i + 1]])

chart_table = Table(
    rows,
    colWidths=[3.8 * inch, 3.8 * inch]
)

chart_table.setStyle(TableStyle([
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 3),
    ("RIGHTPADDING", (0, 0), (-1, -1), 3),
    ("TOPPADDING", (0, 0), (-1, -1), 3),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
]))

story.append(chart_table)

doc.build(story)

print(f"PDF created successfully: {OUTPUT_FILE}")
