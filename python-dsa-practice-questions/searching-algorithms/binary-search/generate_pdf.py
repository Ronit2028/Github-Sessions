"""
Converts binary_search_questions.md to a styled PDF using reportlab.
"""

import os
import re
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Preformatted,
    Table, TableStyle, HRFlowable, KeepTogether
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER

MD_FILE  = "binary_search_questions.md"
PDF_FILE = "binary_search_questions.pdf"

# ─── Colour Palette (teal/emerald theme for binary search) ────────────────────
C_ACCENT    = colors.HexColor("#0EA5E9")   # sky blue
C_ACCENT2   = colors.HexColor("#10B981")   # emerald
C_CODE_BG   = colors.HexColor("#0F172A")   # very dark
C_CODE_TEXT = colors.HexColor("#E2E8F0")
C_TABLE_H   = colors.HexColor("#0369A1")   # deep sky
C_TABLE_ALT = colors.HexColor("#F0F9FF")
C_HR        = colors.HexColor("#0EA5E9")
C_BODY      = colors.HexColor("#1E293B")
C_H1        = colors.HexColor("#0369A1")
C_H2        = colors.HexColor("#0284C7")
C_H3        = colors.HexColor("#0EA5E9")


def build_styles():
    styles = {}
    styles["h1"] = ParagraphStyle(
        "h1_bs", fontName="Helvetica-Bold", fontSize=22,
        textColor=C_H1, spaceAfter=6, spaceBefore=16,
        alignment=TA_CENTER, leading=28
    )
    styles["h2"] = ParagraphStyle(
        "h2_bs", fontName="Helvetica-Bold", fontSize=16,
        textColor=C_H2, spaceAfter=4, spaceBefore=14, leading=22
    )
    styles["h3"] = ParagraphStyle(
        "h3_bs", fontName="Helvetica-Bold", fontSize=13,
        textColor=C_H3, spaceAfter=3, spaceBefore=10, leading=18
    )
    styles["h4"] = ParagraphStyle(
        "h4_bs", fontName="Helvetica-Bold", fontSize=11,
        textColor=C_ACCENT, spaceAfter=2, spaceBefore=8, leading=16
    )
    styles["body"] = ParagraphStyle(
        "body_bs", fontName="Helvetica", fontSize=10.5,
        textColor=C_BODY, spaceAfter=4, spaceBefore=2, leading=16
    )
    styles["blockquote"] = ParagraphStyle(
        "blockquote_bs", fontName="Helvetica-Oblique", fontSize=10,
        textColor=colors.HexColor("#475569"),
        leftIndent=16, spaceAfter=4, spaceBefore=4, leading=15
    )
    styles["bullet"] = ParagraphStyle(
        "bullet_bs", fontName="Helvetica", fontSize=10.5,
        textColor=C_BODY, leftIndent=20, spaceAfter=2,
        bulletIndent=8, leading=15
    )
    # Inner style for code text — dark text on dark bg via Table wrapper
    styles["code_inner"] = ParagraphStyle(
        "code_inner_bs", fontName="Courier", fontSize=9,
        textColor=C_CODE_TEXT, leading=14, spaceAfter=0, spaceBefore=0
    )
    return styles


def md_inline(text, style_name, styles):
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
    text = re.sub(r'`(.+?)`', r'<font name="Courier" color="#0EA5E9">\1</font>', text)
    return Paragraph(text, styles[style_name])


def parse_table(lines):
    rows = []
    for line in lines:
        if re.match(r'^\s*\|[-| :]+\|\s*$', line):
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        rows.append(cells)
    return rows


def build_table_flowable(rows):
    if not rows:
        return Spacer(1, 2)
    header = rows[0]
    data_rows = rows[1:]
    th_style = ParagraphStyle(
        "th", fontName="Helvetica-Bold", fontSize=8.5,
        textColor=colors.white, alignment=TA_CENTER, leading=12
    )
    td_style = ParagraphStyle(
        "td", fontName="Helvetica", fontSize=8,
        textColor=C_BODY, leading=11
    )
    table_data = [[Paragraph(f"<b>{h}</b>", th_style) for h in header]]
    for row in data_rows:
        table_data.append([Paragraph(c, td_style) for c in row])

    col_count = len(header)
    col_width = (A4[0] - 40*mm) / col_count
    t = Table(table_data, colWidths=[col_width]*col_count, repeatRows=1)
    t.setStyle(TableStyle([
        ('BACKGROUND',    (0, 0), (-1, 0),  C_TABLE_H),
        ('TEXTCOLOR',     (0, 0), (-1, 0),  colors.white),
        ('ALIGN',         (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN',        (0, 0), (-1, -1), 'MIDDLE'),
        ('ROWBACKGROUND', (0, 1), (-1, -1),
            [colors.white, C_TABLE_ALT] * (len(data_rows) // 2 + 1)),
        ('GRID',          (0, 0), (-1, -1), 0.4, colors.HexColor("#BAE6FD")),
        ('TOPPADDING',    (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING',   (0, 0), (-1, -1), 6),
        ('RIGHTPADDING',  (0, 0), (-1, -1), 6),
    ]))
    return t


def md_to_flowables(md_text, styles):
    lines = md_text.split('\n')
    flowables = []
    in_code_block = False
    code_lines = []
    table_lines = []
    i = 0

    while i < len(lines):
        line = lines[i]

        # Code block toggle
        if line.strip().startswith("```"):
            if in_code_block:
                # Wrap Preformatted in a Table so BACKGROUND actually renders.
                # ReportLab ignores backColor on Preformatted ParagraphStyle.
                pre_style = ParagraphStyle(
                    "pre_inner_bs", fontName="Courier", fontSize=9,
                    textColor=C_CODE_TEXT, leading=14,
                    spaceAfter=0, spaceBefore=0
                )
                pre = Preformatted('\n'.join(code_lines), pre_style)
                code_table = Table(
                    [[pre]],
                    colWidths=[A4[0] - 40*mm],
                )
                code_table.setStyle(TableStyle([
                    ('BACKGROUND',    (0, 0), (-1, -1), C_CODE_BG),
                    ('TOPPADDING',    (0, 0), (-1, -1), 10),
                    ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
                    ('LEFTPADDING',   (0, 0), (-1, -1), 12),
                    ('RIGHTPADDING',  (0, 0), (-1, -1), 12),
                    # Accent left border
                    ('LINEAFTER',     (0, 0), (0, -1), 0, colors.transparent),
                    ('LINEBEFORE',    (0, 0), (0, -1), 4, C_ACCENT),
                    ('ROUNDEDCORNERS', [4, 4, 4, 4]),
                ]))
                flowables.append(Spacer(1, 6))
                flowables.append(code_table)
                flowables.append(Spacer(1, 8))
                in_code_block = False
                code_lines = []
            else:
                in_code_block = True
            i += 1
            continue

        if in_code_block:
            code_lines.append(line)
            i += 1
            continue

        # Table
        if line.strip().startswith('|'):
            table_lines.append(line)
            i += 1
            continue
        else:
            if table_lines:
                flowables.append(Spacer(1, 4))
                flowables.append(build_table_flowable(parse_table(table_lines)))
                flowables.append(Spacer(1, 6))
                table_lines = []

        stripped = line.strip()

        if re.match(r'^-{3,}$', stripped):
            flowables.append(Spacer(1, 6))
            flowables.append(HRFlowable(width="100%", thickness=1.2,
                                         color=C_HR, spaceAfter=6))
            i += 1
            continue

        if stripped.startswith("# "):
            flowables.append(Spacer(1, 8))
            flowables.append(md_inline(stripped[2:].strip(), "h1", styles))
            flowables.append(HRFlowable(width="80%", thickness=2,
                                         color=C_ACCENT, spaceAfter=4))
            i += 1; continue
        if stripped.startswith("## "):
            flowables.append(Spacer(1, 6))
            flowables.append(md_inline(stripped[3:].strip(), "h2", styles))
            i += 1; continue
        if stripped.startswith("### "):
            flowables.append(md_inline(stripped[4:].strip(), "h3", styles))
            i += 1; continue
        if stripped.startswith("#### "):
            flowables.append(md_inline(stripped[5:].strip(), "h4", styles))
            i += 1; continue

        if stripped.startswith("> "):
            text = stripped[2:].replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
            flowables.append(Paragraph(text, styles["blockquote"]))
            i += 1; continue

        if re.match(r'^[-*+] ', stripped):
            text = stripped[2:].replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
            text = re.sub(r'`(.+?)`', r'<font name="Courier" color="#0EA5E9">\1</font>', text)
            flowables.append(Paragraph(f"• {text}", styles["bullet"]))
            i += 1; continue

        if re.match(r'^\d+\. ', stripped):
            text = re.sub(r'^\d+\. ', '', stripped)
            text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
            flowables.append(Paragraph(f"   {text}", styles["bullet"]))
            i += 1; continue

        if not stripped:
            flowables.append(Spacer(1, 4))
            i += 1; continue

        text = stripped.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
        text = re.sub(r'`(.+?)`', r'<font name="Courier" color="#0EA5E9">\1</font>', text)
        text = re.sub(r'\*(.+?)\*', r'<i>\1</i>', text)
        flowables.append(Paragraph(text, styles["body"]))
        i += 1

    if table_lines:
        flowables.append(build_table_flowable(parse_table(table_lines)))
        flowables.append(Spacer(1, 6))

    return flowables


def add_page_decor(canvas_obj, doc):
    canvas_obj.saveState()
    canvas_obj.setFont("Helvetica", 8)
    canvas_obj.setFillColor(colors.HexColor("#94A3B8"))
    page_num = canvas_obj.getPageNumber()
    canvas_obj.drawCentredString(A4[0] / 2, 12*mm,
        f"Binary Search — DSA Practice   |   Page {page_num}")
    canvas_obj.setStrokeColor(C_ACCENT)
    canvas_obj.setLineWidth(2)
    canvas_obj.line(15*mm, A4[1] - 12*mm, A4[0] - 15*mm, A4[1] - 12*mm)
    canvas_obj.restoreState()


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    md_path  = os.path.join(script_dir, MD_FILE)
    pdf_path = os.path.join(script_dir, PDF_FILE)

    with open(md_path, "r", encoding="utf-8") as f:
        md_text = f.read()

    doc = SimpleDocTemplate(
        pdf_path, pagesize=A4,
        leftMargin=20*mm, rightMargin=20*mm,
        topMargin=22*mm, bottomMargin=22*mm,
        title="Binary Search — DSA Practice Questions",
        author="DSA Practice",
    )

    styles   = build_styles()
    flowables = md_to_flowables(md_text, styles)
    doc.build(flowables, onFirstPage=add_page_decor, onLaterPages=add_page_decor)
    print(f"✅ PDF generated: {pdf_path}")


if __name__ == "__main__":
    main()
