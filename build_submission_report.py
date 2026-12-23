from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

from pathlib import Path
from xml.sax.saxutils import escape

import markdown
from bs4 import BeautifulSoup, NavigableString, Tag

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak,
    Table,
    TableStyle,
    Preformatted,
    KeepTogether,
)

pdfmetrics.registerFont(
    TTFont("Arial", r"C:\Windows\Fonts\arial.ttf")
)
pdfmetrics.registerFont(
    TTFont("Arial-Bold", r"C:\Windows\Fonts\arialbd.ttf")
)

pdfmetrics.registerFontFamily(
    "Arial",
    normal="Arial",
    bold="Arial-Bold",
    italic="Arial",
    boldItalic="Arial-Bold",
)

ROOT = Path(__file__).resolve().parent
REPORTS = ROOT / "reports"
OUTPUT = REPORTS / "Zippto_Night_Owl_Submission_Report.pdf"

REPORT_ORDER = [
    ("CFO Decision Memo", "CFO_Decision_Memo.md"),
    ("Data Quality Report", "Data_Quality_Report.md"),
    ("Unit Economics Report", "Unit_Economics_Report.md"),
    ("Business Questions and Answers", "Business_Questions_Answers.md"),
    ("Experiment Analysis Report", "Experiment_Analysis_Report.md"),
    ("AI Judgment", "AI_Judgment.md"),
]

styles = getSampleStyleSheet()

styles.add(ParagraphStyle(
    name="CoverTitle",
    parent=styles["Title"],
    fontName="Arial-Bold",
    fontSize=25,
    leading=31,
    alignment=TA_CENTER,
    textColor=colors.HexColor("#17365D"),
    spaceAfter=18,
))

styles.add(ParagraphStyle(
    name="CoverSubtitle",
    parent=styles["Normal"],
    fontName="Arial",
    fontSize=12,
    leading=18,
    alignment=TA_CENTER,
    textColor=colors.HexColor("#46566B"),
))

styles.add(ParagraphStyle(
    name="ReportH1",
    parent=styles["Heading1"],
    fontName="Arial-Bold",
    fontSize=17,
    leading=21,
    textColor=colors.HexColor("#17365D"),
    spaceBefore=12,
    spaceAfter=9,
))

styles.add(ParagraphStyle(
    name="ReportH2",
    parent=styles["Heading2"],
    fontName="Arial-Bold",
    fontSize=13,
    leading=17,
    textColor=colors.HexColor("#24527A"),
    spaceBefore=10,
    spaceAfter=6,
))

styles.add(ParagraphStyle(
    name="ReportH3",
    parent=styles["Heading3"],
    fontName="Arial-Bold",
    fontSize=11,
    leading=14,
    textColor=colors.HexColor("#334E68"),
    spaceBefore=8,
    spaceAfter=5,
))

styles.add(ParagraphStyle(
    name="ReportBody",
    parent=styles["BodyText"],
    fontName="Arial",
    fontSize=8.7,
    leading=12.2,
    spaceAfter=6,
))

styles.add(ParagraphStyle(
    name="ReportBullet",
    parent=styles["ReportBody"],
    leftIndent=14,
    firstLineIndent=-8,
    spaceAfter=3,
))

styles.add(ParagraphStyle(
    name="ReportCode",
    parent=styles["Code"],
    fontName="Courier",
    fontSize=7,
    leading=9,
    backColor=colors.HexColor("#F1F4F8"),
    borderPadding=6,
    spaceBefore=5,
    spaceAfter=8,
))

styles.add(ParagraphStyle(
    name="TableCell",
    parent=styles["ReportBody"],
    fontSize=7,
    leading=9,
    spaceAfter=1,
))

styles.add(ParagraphStyle(
    name="TableHeader",
    parent=styles["TableCell"],
    fontName="Arial-Bold",
    textColor=colors.white,
))


def inline_markup(node):
    """Convert inline Markdown HTML into ReportLab paragraph markup."""
    if isinstance(node, NavigableString):
        text = escape(str(node))
        text = text.replace("\u207b\u00b9\u2070", "<super>-10</super>")
        text = text.replace("\u207b\u00b9\u2077\u2074", "<super>-174</super>")
        return text

    if not isinstance(node, Tag):
        return ""

    content = "".join(inline_markup(child) for child in node.children)
    tag = node.name
    if tag in ("strong", "b"):
        return f"<b>{content}</b>"
    if tag in ("em", "i"):
        return f"<i>{content}</i>"
    if tag == "code":
        return f'<font name="Courier" size="8">{content}</font>'
    if tag == "a":
        href = escape(node.get("href", ""), {'"': "&quot;"})
        return f'<link href="{href}" color="#1769AA">{content}</link>'
    if tag == "br":
        return "<br/>"
    if tag in ("del", "s"):
        return f"<strike>{content}</strike>"

    return content


def cell_paragraph(cell, header=False):
    content = "".join(inline_markup(child) for child in cell.children)
    style = styles["TableHeader"] if header else styles["TableCell"]
    return Paragraph(content or " ", style)


def convert_table(tag):
    rows = []

    for tr in tag.find_all("tr"):
        cells = tr.find_all(["th", "td"], recursive=False)
        is_header = any(cell.name == "th" for cell in cells)
        rows.append([
            cell_paragraph(cell, is_header)
            for cell in cells
        ])

    if not rows:
        return []

    column_count = max(len(row) for row in rows)
    for row in rows:
        while len(row) < column_count:
            row.append(Paragraph(" ", styles["TableCell"]))

    available_width = A4[0] - 34 * mm
    table = Table(
        rows,
        colWidths=[available_width / column_count] * column_count,
        repeatRows=1,
        hAlign="LEFT",
    )

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#17365D")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#CCD5DF")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, colors.HexColor("#F4F7FA")]),
    ]))

    return [table, Spacer(1, 7)]


def convert_blocks(parent):
    story = []

    for node in parent.children:
        if isinstance(node, NavigableString):
            if str(node).strip():
                story.append(Paragraph(escape(str(node).strip()),
                                       styles["ReportBody"]))
            continue

        if not isinstance(node, Tag):
            continue

        tag = node.name

        if tag in ("h1", "h2", "h3"):
            style = {
                "h1": styles["ReportH1"],
                "h2": styles["ReportH2"],
                "h3": styles["ReportH3"],
            }[tag]
            story.append(Paragraph(inline_markup(node), style))

        elif tag == "p":
            story.append(Paragraph(inline_markup(node),
                                   styles["ReportBody"]))

        elif tag in ("ul", "ol"):
            for index, item in enumerate(node.find_all("li", recursive=False), 1):
                bullet = "•" if tag == "ul" else f"{index}."
                story.append(Paragraph(
                    f"{bullet} {inline_markup(item)}",
                    styles["ReportBullet"],
                ))

        elif tag == "table":
            story.extend(convert_table(node))

        elif tag == "pre":
            code = node.get_text()
            story.append(Preformatted(code, styles["ReportCode"]))

        elif tag == "blockquote":
            story.append(Paragraph(
                inline_markup(node),
                styles["ReportBody"],
            ))

        elif tag == "hr":
            story.append(Spacer(1, 8))

        else:
            story.extend(convert_blocks(node))

    return story


def add_page_number(canvas, doc):
    canvas.saveState()
    canvas.setFont("Arial", 8)
    canvas.setFillColor(colors.HexColor("#667085"))
    canvas.drawString(17 * mm, 12 * mm, "Zippto Night Owl | Submission Report")
    canvas.drawRightString(A4[0] - 17 * mm, 12 * mm, f"Page {doc.page}")
    canvas.restoreState()


def main():
    story = []

    # Cover page
    story.append(Spacer(1, 48 * mm))
    story.append(Paragraph("ZIPPTO NIGHT OWL", styles["CoverTitle"]))
    story.append(Paragraph(
        "Night Delivery Business Analysis",
        styles["CoverSubtitle"],
    ))
    story.append(Spacer(1, 15 * mm))
    story.append(Paragraph(
        "Project Submission Report",
        styles["CoverSubtitle"],
    ))
    story.append(Spacer(1, 8 * mm))
    story.append(Paragraph(
        "Data Quality | Unit Economics | SQL Analysis | "
        "Experiment Evaluation | Business Recommendations",
        styles["CoverSubtitle"],
    ))
    story.append(Spacer(1, 25 * mm))
    story.append(Paragraph(
        "Prepared by: Lakshika Chaudhary",
        styles["CoverSubtitle"],
    ))
    story.append(PageBreak())

    # Report contents
    for index, (title, filename) in enumerate(REPORT_ORDER):
        path = REPORTS / filename

        if not path.exists():
            raise FileNotFoundError(f"Missing report: {path}")

        source = path.read_text(encoding="utf-8")
        html = markdown.markdown(
            source,
            extensions=["tables", "fenced_code", "sane_lists"],
        )
        soup = BeautifulSoup(html, "html.parser")

        story.append(Paragraph(escape(title), styles["ReportH1"]))
        story.extend(convert_blocks(soup))

        if index < len(REPORT_ORDER) - 1:
            story.append(PageBreak())

    doc = SimpleDocTemplate(
        str(OUTPUT),
        pagesize=A4,
        rightMargin=17 * mm,
        leftMargin=17 * mm,
        topMargin=17 * mm,
        bottomMargin=20 * mm,
        title="Zippto Night Owl - Submission Report",
        author="Lakshika Chaudhary",
    )

    doc.build(
        story,
        onFirstPage=add_page_number,
        onLaterPages=add_page_number,
    )

    print("PDF created successfully:")
    print(OUTPUT)
    print(f"File size: {OUTPUT.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
