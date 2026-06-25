"""
Shared PDF generator for DSA sorting practice questions.
Usage: python3 generate_pdf.py <topic>
  topic: bubble | insertion | selection
"""

import os
import re
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Preformatted,
    Table, TableStyle, HRFlowable, KeepTogether
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER

# ─── Theme Definitions ────────────────────────────────────────────────────────
THEMES = {
    "bubble": {
        "name":       "Bubble Sort",
        "md_file":    "bubble-sort/bubble_sort_questions.md",
        "pdf_file":   "bubble-sort/bubble_sort_questions.pdf",
        "footer":     "Bubble Sort — DSA Practice",
        "accent":     "#F59E0B",   # amber
        "h1":         "#B45309",
        "h2":         "#D97706",
        "h3":         "#F59E0B",
        "table_h":    "#92400E",
        "table_alt":  "#FFFBEB",
        "grid":       "#FDE68A",
        "code_bg":    "#1C1917",   # warm dark
        "code_text":  "#FEF3C7",
        "code_border":"#F59E0B",
    },
    "insertion": {
        "name":       "Insertion Sort",
        "md_file":    "insertion-sort/insertion_sort_questions.md",
        "pdf_file":   "insertion-sort/insertion_sort_questions.pdf",
        "footer":     "Insertion Sort — DSA Practice",
        "accent":     "#10B981",   # emerald
        "h1":         "#065F46",
        "h2":         "#047857",
        "h3":         "#10B981",
        "table_h":    "#064E3B",
        "table_alt":  "#ECFDF5",
        "grid":       "#6EE7B7",
        "code_bg":    "#0F1A14",   # dark green-tinted
        "code_text":  "#D1FAE5",
        "code_border":"#10B981",
    },
    "selection": {
        "name":       "Selection Sort",
        "md_file":    "selection-sort/selection_sort_questions.md",
        "pdf_file":   "selection-sort/selection_sort_questions.pdf",
        "footer":     "Selection Sort — DSA Practice",
        "accent":     "#8B5CF6",   # violet
        "h1":         "#4C1D95",
        "h2":         "#6D28D9",
        "h3":         "#8B5CF6",
        "table_h":    "#3B0764",
        "table_alt":  "#F5F3FF",
        "grid":       "#C4B5FD",
        "code_bg":    "#130F20",   # dark purple-tinted
        "code_text":  "#EDE9FE",
        "code_border":"#8B5CF6",
    },
}


def build_styles(t):
    """Build paragraph styles using the given theme dictionary t."""
    suffix = t["name"].replace(" ", "_")
    s = {}

    s["h1"] = ParagraphStyle(
        f"h1_{suffix}", fontName="Helvetica-Bold", fontSize=22,
        textColor=colors.HexColor(t["h1"]),
        spaceAfter=6, spaceBefore=16, alignment=TA_CENTER, leading=28
    )
    s["h2"] = ParagraphStyle(
        f"h2_{suffix}", fontName="Helvetica-Bold", fontSize=16,
        textColor=colors.HexColor(t["h2"]),
        spaceAfter=4, spaceBefore=14, leading=22
    )
    s["h3"] = ParagraphStyle(
        f"h3_{suffix}", fontName="Helvetica-Bold", fontSize=13,
        textColor=colors.HexColor(t["h3"]),
        spaceAfter=3, spaceBefore=10, leading=18
    )
    s["h4"] = ParagraphStyle(
        f"h4_{suffix}", fontName="Helvetica-Bold", fontSize=11,
        textColor=colors.HexColor(t["accent"]),
        spaceAfter=2, spaceBefore=8, leading=16
    )
    s["body"] = ParagraphStyle(
        f"body_{suffix}", fontName="Helvetica", fontSize=10.5,
        textColor=colors.HexColor("#1E293B"),
        spaceAfter=4, spaceBefore=2, leading=16
    )
    s["blockquote"] = ParagraphStyle(
        f"bq_{suffix}", fontName="Helvetica-Oblique", fontSize=10,
        textColor=colors.HexColor("#475569"),
        leftIndent=16, spaceAfter=4, spaceBefore=4, leading=15
    )
    s["bullet"] = ParagraphStyle(
        f"bullet_{suffix}", fontName="Helvetica", fontSize=10.5,
        textColor=colors.HexColor("#1E293B"),
        leftIndent=20, spaceAfter=2, bulletIndent=8, leading=15
    )
    return s


def md_inline(text, style, accent_hex):
    """Escape XML and convert inline markdown (**bold**, `code`) to RML tags."""
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
    text = re.sub(r'`(.+?)`',
                  rf'<font name="Courier" color="{accent_hex}">\1</font>', text)
    text = re.sub(r'\*(.+?)\*', r'<i>\1</i>', text)
    return Paragraph(text, style)


def parse_table(lines):
    rows = []
    for line in lines:
        if re.match(r'^\s*\|[-| :]+\|\s*$', line):
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        rows.append(cells)
    return rows


def build_table_flowable(rows, t):
    if not rows:
        return Spacer(1, 2)

    header = rows[0]
    data_rows = rows[1:]
    C_TABLE_H   = colors.HexColor(t["table_h"])
    C_TABLE_ALT = colors.HexColor(t["table_alt"])
    C_GRID      = colors.HexColor(t["grid"])

    th_style = ParagraphStyle(
        "th_inner", fontName="Helvetica-Bold", fontSize=8.5,
        textColor=colors.white, alignment=TA_CENTER, leading=12
    )
    td_style = ParagraphStyle(
        "td_inner", fontName="Helvetica", fontSize=8,
        textColor=colors.HexColor("#1E293B"), leading=11
    )

    table_data = [[Paragraph(f"<b>{h}</b>", th_style) for h in header]]
    for row in data_rows:
        table_data.append([Paragraph(c, td_style) for c in row])

    col_width = (A4[0] - 40*mm) / len(header)
    tbl = Table(table_data, colWidths=[col_width]*len(header), repeatRows=1)
    tbl.setStyle(TableStyle([
        ('BACKGROUND',    (0, 0), (-1, 0),  C_TABLE_H),
        ('TEXTCOLOR',     (0, 0), (-1, 0),  colors.white),
        ('ALIGN',         (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN',        (0, 0), (-1, -1), 'MIDDLE'),
        ('ROWBACKGROUND', (0, 1), (-1, -1),
            [colors.white, C_TABLE_ALT] * (len(data_rows) // 2 + 1)),
        ('GRID',          (0, 0), (-1, -1), 0.4, C_GRID),
        ('TOPPADDING',    (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING',   (0, 0), (-1, -1), 6),
        ('RIGHTPADDING',  (0, 0), (-1, -1), 6),
    ]))
    return tbl


def build_code_block(code_lines, t):
    """Wrap Preformatted in a Table so the dark background actually renders."""
    pre_style = ParagraphStyle(
        "pre_code", fontName="Courier", fontSize=9,
        textColor=colors.HexColor(t["code_text"]),
        leading=14, spaceAfter=0, spaceBefore=0
    )
    pre = Preformatted('\n'.join(code_lines), pre_style)
    code_tbl = Table([[pre]], colWidths=[A4[0] - 40*mm])
    code_tbl.setStyle(TableStyle([
        ('BACKGROUND',    (0, 0), (-1, -1), colors.HexColor(t["code_bg"])),
        ('TOPPADDING',    (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
        ('LEFTPADDING',   (0, 0), (-1, -1), 14),
        ('RIGHTPADDING',  (0, 0), (-1, -1), 10),
        ('LINEBEFORE',    (0, 0), (0, -1), 4, colors.HexColor(t["code_border"])),
    ]))
    return code_tbl


def md_to_flowables(md_text, styles, t):
    lines = md_text.split('\n')
    flowables = []
    in_code = False
    code_lines = []
    table_lines = []
    C_ACCENT = t["accent"]
    C_HR     = colors.HexColor(t["accent"])
    i = 0

    while i < len(lines):
        line = lines[i]

        # ── Code block ──────────────────────────────────────────────────────
        if line.strip().startswith("```"):
            if in_code:
                flowables.append(Spacer(1, 6))
                flowables.append(build_code_block(code_lines, t))
                flowables.append(Spacer(1, 8))
                in_code = False
                code_lines = []
            else:
                in_code = True
            i += 1
            continue

        if in_code:
            code_lines.append(line)
            i += 1
            continue

        # ── Table ───────────────────────────────────────────────────────────
        if line.strip().startswith('|'):
            table_lines.append(line)
            i += 1
            continue
        elif table_lines:
            flowables.append(Spacer(1, 4))
            flowables.append(build_table_flowable(parse_table(table_lines), t))
            flowables.append(Spacer(1, 6))
            table_lines = []

        stripped = line.strip()

        # ── Horizontal rule ──────────────────────────────────────────────────
        if re.match(r'^-{3,}$', stripped):
            flowables += [Spacer(1, 6),
                          HRFlowable(width="100%", thickness=1.2,
                                     color=C_HR, spaceAfter=6)]
            i += 1; continue

        # ── Headings ─────────────────────────────────────────────────────────
        if stripped.startswith("# "):
            flowables.append(Spacer(1, 8))
            flowables.append(md_inline(stripped[2:].strip(), styles["h1"], C_ACCENT))
            flowables.append(HRFlowable(width="80%", thickness=2,
                                         color=C_HR, spaceAfter=4))
            i += 1; continue
        if stripped.startswith("## "):
            flowables += [Spacer(1, 6),
                          md_inline(stripped[3:].strip(), styles["h2"], C_ACCENT)]
            i += 1; continue
        if stripped.startswith("### "):
            flowables.append(md_inline(stripped[4:].strip(), styles["h3"], C_ACCENT))
            i += 1; continue
        if stripped.startswith("#### "):
            flowables.append(md_inline(stripped[5:].strip(), styles["h4"], C_ACCENT))
            i += 1; continue

        # ── Blockquote ───────────────────────────────────────────────────────
        if stripped.startswith("> "):
            text = stripped[2:].replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
            text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
            flowables.append(Paragraph(text, styles["blockquote"]))
            i += 1; continue

        # ── Bullet list ──────────────────────────────────────────────────────
        if re.match(r'^[-*+] ', stripped):
            text = stripped[2:].replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
            text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
            text = re.sub(r'`(.+?)`',
                          rf'<font name="Courier" color="{C_ACCENT}">\1</font>', text)
            flowables.append(Paragraph(f"• {text}", styles["bullet"]))
            i += 1; continue

        # ── Numbered list ────────────────────────────────────────────────────
        if re.match(r'^\d+\. ', stripped):
            text = re.sub(r'^\d+\. ', '', stripped)
            text = text.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
            text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
            flowables.append(Paragraph(f"   {text}", styles["bullet"]))
            i += 1; continue

        # ── Empty line ───────────────────────────────────────────────────────
        if not stripped:
            flowables.append(Spacer(1, 4))
            i += 1; continue

        # ── Body paragraph ───────────────────────────────────────────────────
        text = stripped.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
        text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
        text = re.sub(r'`(.+?)`',
                      rf'<font name="Courier" color="{C_ACCENT}">\1</font>', text)
        text = re.sub(r'\*(.+?)\*', r'<i>\1</i>', text)
        flowables.append(Paragraph(text, styles["body"]))
        i += 1

    # Flush remaining table
    if table_lines:
        flowables.append(build_table_flowable(parse_table(table_lines), t))
        flowables.append(Spacer(1, 6))

    return flowables


def make_page_decorator(t):
    accent_color = colors.HexColor(t["accent"])
    footer_text  = t["footer"]

    def decorate(canvas_obj, doc):
        canvas_obj.saveState()
        canvas_obj.setFont("Helvetica", 8)
        canvas_obj.setFillColor(colors.HexColor("#94A3B8"))
        page_num = canvas_obj.getPageNumber()
        canvas_obj.drawCentredString(
            A4[0] / 2, 12*mm, f"{footer_text}   |   Page {page_num}")
        canvas_obj.setStrokeColor(accent_color)
        canvas_obj.setLineWidth(2)
        canvas_obj.line(15*mm, A4[1] - 12*mm, A4[0] - 15*mm, A4[1] - 12*mm)
        canvas_obj.restoreState()

    return decorate


def generate(topic_key):
    if topic_key not in THEMES:
        print(f"Unknown topic '{topic_key}'. Choose from: {list(THEMES.keys())}")
        sys.exit(1)

    t = THEMES[topic_key]
    script_dir = os.path.dirname(os.path.abspath(__file__))
    md_path  = os.path.join(script_dir, t["md_file"])
    pdf_path = os.path.join(script_dir, t["pdf_file"])

    with open(md_path, "r", encoding="utf-8") as f:
        md_text = f.read()

    doc = SimpleDocTemplate(
        pdf_path, pagesize=A4,
        leftMargin=20*mm, rightMargin=20*mm,
        topMargin=22*mm, bottomMargin=22*mm,
        title=f"{t['name']} — DSA Practice Questions",
        author="DSA Practice",
    )

    styles    = build_styles(t)
    flowables = md_to_flowables(md_text, styles, t)
    decorator = make_page_decorator(t)
    doc.build(flowables, onFirstPage=decorator, onLaterPages=decorator)
    print(f"✅  PDF generated: {pdf_path}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        # Generate all topics if no argument given
        for key in THEMES:
            generate(key)
    else:
        generate(sys.argv[1])
