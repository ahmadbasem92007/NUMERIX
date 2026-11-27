import os
from pathlib import Path
from datetime import datetime
from xml.sax.saxutils import escape

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.units import mm


# ==========================================
# GENERAL HELPERS
# ==========================================

def safe_value(value):

    if value is None:
        return "N/A"

    if hasattr(value, "tolist"):
        return safe_value(value.tolist())

    if hasattr(value, "item"):
        return safe_value(value.item())

    if isinstance(value, (list, tuple)):
        return ", ".join(str(safe_value(item)) for item in value)

    if isinstance(value, dict):
        return "; ".join(
            f"{key}: {safe_value(val)}"
            for key, val in value.items()
        )

    return str(value)


def safe_pdf_text(value):

    return escape(safe_value(value)).replace(
        "\n",
        "<br/>"
    )


def validate_export_data(columns, rows):

    if not columns:
        raise ValueError("Export columns cannot be empty.")

    normalized_rows = []

    for row in rows:

        row = list(row)

        if len(row) < len(columns):
            row.extend([None] * (len(columns) - len(row)))

        elif len(row) > len(columns):
            row = row[:len(columns)]

        normalized_rows.append(row)

    return normalized_rows


# ==========================================
# EXCEL EXPORT
# ==========================================

def export_excel(
    method,
    summary,
    columns,
    rows,
    filename,
    explanation=None
):

    rows = validate_export_data(columns, rows)

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "NUMERIX Results"

    # Theme
    navy = "172554"
    blue = "2563EB"
    light_blue = "DBEAFE"
    white = "FFFFFF"
    gray = "64748B"

    thin_border = Border(
        bottom=Side(
            style="thin",
            color="CBD5E1"
        )
    )

    # Report Header
    sheet.append(["NUMERIX | NUMERICAL METHODS STUDIO"])

    sheet.merge_cells(
        start_row=1,
        start_column=1,
        end_row=1,
        end_column=max(len(columns), 2)
    )

    title = sheet["A1"]
    title.font = Font(
        bold=True,
        size=18,
        color=white
    )
    title.fill = PatternFill(
        "solid",
        fgColor=navy
    )
    title.alignment = Alignment(
        horizontal="center",
        vertical="center"
    )

    sheet.row_dimensions[1].height = 35

    # Information
    sheet.append(["Method", safe_value(method)])
    sheet.append(["Final Result", safe_value(summary)])
    sheet.append([
        "Generated On",
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ])
    sheet.append([])

    # Calculation Table
    section_row = sheet.max_row + 1

    sheet.append(["CALCULATION TABLE"])

    sheet.merge_cells(
        start_row=section_row,
        start_column=1,
        end_row=section_row,
        end_column=max(len(columns), 2)
    )

    section_cell = sheet.cell(section_row, 1)
    section_cell.font = Font(
        bold=True,
        color=white
    )
    section_cell.fill = PatternFill(
        "solid",
        fgColor=blue
    )

    header_row = sheet.max_row + 1
    sheet.append(columns)

    for cell in sheet[header_row]:

        cell.font = Font(
            bold=True,
            color=white
        )

        cell.fill = PatternFill(
            "solid",
            fgColor=navy
        )

        cell.alignment = Alignment(
            horizontal="center",
            vertical="center",
            wrap_text=True
        )

    # Table Data
    for row in rows:

        sheet.append([
            safe_value(value)
            for value in row
        ])

    # Alternate Rows
    for row_number in range(
        header_row + 1,
        sheet.max_row + 1
    ):

        for cell in sheet[row_number]:

            cell.border = thin_border

            cell.alignment = Alignment(
                vertical="center",
                wrap_text=True
            )

            if row_number % 2 == 0:

                cell.fill = PatternFill(
                    "solid",
                    fgColor=light_blue
                )

    # Explanation
    if explanation:

        sheet.append([])
        explanation_row = sheet.max_row + 1

        sheet.append(["MATHEMATICAL EXPLANATION"])

        sheet.merge_cells(
            start_row=explanation_row,
            start_column=1,
            end_row=explanation_row,
            end_column=max(len(columns), 2)
        )

        cell = sheet.cell(explanation_row, 1)
        cell.font = Font(
            bold=True,
            color=white
        )
        cell.fill = PatternFill(
            "solid",
            fgColor=blue
        )

        for index, step in enumerate(
            explanation.get("steps", []),
            start=1
        ):

            sheet.append([
                f"Step {index}",
                safe_value(step)
            ])

    # Column Widths
    for column_cells in sheet.columns:

        column_letter = get_column_letter(
            column_cells[0].column
        )

        max_length = 0

        for cell in column_cells:

            if cell.value is not None:

                max_length = max(
                    max_length,
                    len(str(cell.value))
                )

        sheet.column_dimensions[column_letter].width = min(
            max(max_length + 4, 15),
            55
        )

    # Freeze Table Header
    sheet.freeze_panes = f"A{header_row + 1}"

    # Print Settings
    sheet.sheet_view.showGridLines = False
    sheet.page_setup.orientation = "landscape"
    sheet.page_setup.fitToWidth = 1
    sheet.sheet_properties.pageSetUpPr.fitToPage = True

    workbook.save(filename)


# ==========================================
# PDF EXPORT
# ==========================================

def export_pdf(
    method,
    summary,
    columns,
    rows,
    filename,
    explanation=None
):

    rows = validate_export_data(columns, rows)

    document = SimpleDocTemplate(
        filename,
        pagesize=landscape(A4),
        rightMargin=15 * mm,
        leftMargin=15 * mm,
        topMargin=18 * mm,
        bottomMargin=18 * mm
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "NumerixTitle",
        parent=styles["Title"],
        fontSize=20,
        leading=25,
        textColor=colors.HexColor("#172554"),
        spaceAfter=12
    )

    heading_style = ParagraphStyle(
        "NumerixHeading",
        parent=styles["Heading2"],
        fontSize=13,
        textColor=colors.HexColor("#2563EB"),
        spaceBefore=14,
        spaceAfter=9
    )

    normal_style = ParagraphStyle(
        "NumerixNormal",
        parent=styles["Normal"],
        fontSize=9,
        leading=14
    )

    step_style = ParagraphStyle(
        "NumerixStep",
        parent=styles["Normal"],
        fontSize=8,
        leading=13,
        backColor=colors.HexColor("#F1F5F9"),
        borderPadding=8,
        spaceAfter=9
    )

    content = []

    # Header
    content.append(
        Paragraph(
            "NUMERIX | NUMERICAL METHODS STUDIO",
            title_style
        )
    )

    content.append(
        Paragraph(
            "<b>COMPUTATION REPORT</b>",
            heading_style
        )
    )

    content.append(
        Paragraph(
            f"<b>Method:</b> {safe_pdf_text(method)}",
            normal_style
        )
    )

    content.append(Spacer(1, 7))

    content.append(
        Paragraph(
            f"<b>Final Result:</b> {safe_pdf_text(summary)}",
            normal_style
        )
    )

    content.append(Spacer(1, 7))

    content.append(
        Paragraph(
            f"<b>Generated On:</b> "
            f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            normal_style
        )
    )

    # Calculation Table
    content.append(
        Paragraph(
            "Calculation Table",
            heading_style
        )
    )

    table_data = [
        [
            Paragraph(
                safe_pdf_text(column),
                normal_style
            )
            for column in columns
        ]
    ]

    for row in rows:

        table_data.append([
            Paragraph(
                safe_pdf_text(value),
                normal_style
            )
            for value in row
        ])

    available_width = landscape(A4)[0] - 30 * mm
    column_count = len(columns)
    column_width = available_width / column_count

    table = Table(
        table_data,
        colWidths=[column_width] * column_count,
        repeatRows=1,
        hAlign="LEFT"
    )

    table.setStyle(
        TableStyle([
            (
                "BACKGROUND",
                (0, 0),
                (-1, 0),
                colors.HexColor("#172554")
            ),
            (
                "TEXTCOLOR",
                (0, 0),
                (-1, 0),
                colors.white
            ),
            (
                "GRID",
                (0, 0),
                (-1, -1),
                0.5,
                colors.HexColor("#CBD5E1")
            ),
            (
                "ALIGN",
                (0, 0),
                (-1, -1),
                "CENTER"
            ),
            (
                "VALIGN",
                (0, 0),
                (-1, -1),
                "MIDDLE"
            ),
            (
                "ROWBACKGROUNDS",
                (0, 1),
                (-1, -1),
                [
                    colors.white,
                    colors.HexColor("#EFF6FF")
                ]
            ),
            (
                "LEFTPADDING",
                (0, 0),
                (-1, -1),
                6
            ),
            (
                "RIGHTPADDING",
                (0, 0),
                (-1, -1),
                6
            ),
            (
                "TOPPADDING",
                (0, 0),
                (-1, -1),
                7
            ),
            (
                "BOTTOMPADDING",
                (0, 0),
                (-1, -1),
                7
            )
        ])
    )

    content.append(table)

    # Mathematical Explanation
    if explanation:

        content.append(Spacer(1, 18))

        content.append(
            Paragraph(
                "Step-by-Step Mathematical Explanation",
                heading_style
            )
        )

        for index, step in enumerate(
            explanation.get("steps", []),
            start=1
        ):

            content.append(
                Paragraph(
                    f"<b>STEP {index}</b><br/>"
                    f"{safe_pdf_text(step)}",
                    step_style
                )
            )

    # Footer
    def add_footer(canvas, doc):

        canvas.saveState()

        page_width, _ = landscape(A4)

        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(
            colors.HexColor("#64748B")
        )

        canvas.drawString(
            15 * mm,
            9 * mm,
            "NUMERIX 2.0 | Numerical Methods Studio"
        )

        canvas.drawRightString(
            page_width - 15 * mm,
            9 * mm,
            f"Page {doc.page}"
        )

        canvas.restoreState()

    document.build(
        content,
        onFirstPage=add_footer,
        onLaterPages=add_footer
    )