#!/usr/bin/env python3
"""Write UTF-8 TSV or JSON as a checked, text-only XLSX. See --help for modes."""
from __future__ import annotations
import html
import math
import re
import runpy
import sys
from pathlib import Path
import zipfile
from xml.etree import ElementTree as ET

# Resolve the sibling by path, including in isolated Python and when loaded with runpy.
_table = runpy.run_path(str(Path(__file__).resolve().with_name("table_io.py")))


def read_tsv(path, mode="auto"):
    """Retain the original importable Excel reader, including worksheet limits."""
    rows = _table["read_tsv"](path, mode)
    check_sheets([(_table["DEFAULT_SHEET"], rows)])
    return rows


MAX_COLUMN_WIDTH = 80
MIN_COLUMN_WIDTH = 10
MAX_ROWS = 1_048_576
MAX_COLUMNS = 16_384
MAX_CELL_LENGTH = 32_767
INVALID_XML_CHARACTER = re.compile(r"[^\x09\x0A\x0D\x20-\uD7FF\uE000-\uFFFD\U00010000-\U0010FFFF]")


def check_sheets(sheets):
    if not sheets:
        raise ValueError("At least one worksheet is required.")
    names = set()
    for name, rows in sheets:
        if (not name.strip() or len(name) > 31 or re.search(r"[\\/*?:\[\]\x00-\x1f]", name)
                or name.startswith("'") or name.endswith("'") or INVALID_XML_CHARACTER.search(name)
                or name.casefold() in names):
            raise ValueError(f"Invalid or duplicate Excel worksheet name: {name!r}")
        names.add(name.casefold())
        _table["check_rows"](rows)
        if len(rows) > MAX_ROWS:
            raise ValueError(f"Row {MAX_ROWS+1}, column 1: Excel allows at most {MAX_ROWS} rows.")
        if len(rows[0]) > MAX_COLUMNS:
            raise ValueError(f"Row 1, column {MAX_COLUMNS+1}: Excel allows at most {MAX_COLUMNS} columns.")
        for r, row in enumerate(rows, 1):
            for c, value in enumerate(row, 1):
                match = INVALID_XML_CHARACTER.search(value)
                if match:
                    raise ValueError(f"Row {r}, column {c}: invalid XML character U+{ord(match[0]):04X}.")
                if len(value) > MAX_CELL_LENGTH:
                    raise ValueError(f"Row {r}, column {c}: Excel allows at most {MAX_CELL_LENGTH} characters per cell.")


def column_name(index: int) -> str:
    name = ""
    while index:
        index, remainder = divmod(index - 1, 26)
        name = chr(65 + remainder) + name
    return name


def xml_escape(value: str) -> str:
    return html.escape(value, quote=False).replace("\r", "&#13;")


def inline_string_cell(ref: str, value: str, style: int) -> str:
    escaped = xml_escape(value)
    return (
        f'<c r="{ref}" t="inlineStr" s="{style}">'
        f'<is><t xml:space="preserve">{escaped}</t></is>'
        "</c>"
    )


def estimate_width(values: list[str]) -> float:
    longest = max((len(line) for value in values for line in value.splitlines()), default=MIN_COLUMN_WIDTH)
    return min(MAX_COLUMN_WIDTH, max(MIN_COLUMN_WIDTH, longest * 1.15))


def build_sheet_xml(rows: list[list[str]]) -> str:
    row_count = len(rows)
    col_count = len(rows[0])
    last_cell = f"{column_name(col_count)}{row_count}"

    columns, widths = [], []
    for col_index in range(1, col_count + 1):
        values = [row[col_index - 1] for row in rows]
        width = estimate_width(values)
        widths.append(width)
        columns.append(
            f'<col min="{col_index}" max="{col_index}" width="{width:.1f}" '
            'customWidth="1"/>'
        )

    sheet_rows = []
    for row_index, row in enumerate(rows, start=1):
        style = 1 if row_index == 1 else 2
        lines = max(sum(max(1, math.ceil(len(line.expandtabs(4)) / max(1, width - 2)))
                        for line in (cell.splitlines() or [""])) for cell, width in zip(row, widths))
        height = min(405, max(24 if row_index == 1 else 120, lines * 17 + 7))
        cells = []
        for col_index, value in enumerate(row, start=1):
            ref = f"{column_name(col_index)}{row_index}"
            cells.append(inline_string_cell(ref, value, style))
        sheet_rows.append(
            f'<row r="{row_index}" ht="{height}" customHeight="1">'
            + "".join(cells)
            + "</row>"
        )

    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"
 xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
  <dimension ref="A1:{last_cell}"/>
  <sheetViews>
    <sheetView workbookViewId="0">
      <pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/>
      <selection pane="bottomLeft"/>
    </sheetView>
  </sheetViews>
  <sheetFormatPr defaultRowHeight="16"/>
  <cols>{''.join(columns)}</cols>
  <sheetData>{''.join(sheet_rows)}</sheetData>
  <autoFilter ref="A1:{last_cell}"/>
  <pageMargins left="0.7" right="0.7" top="0.75" bottom="0.75" header="0.3" footer="0.3"/>
</worksheet>
"""


def styles_xml() -> str:
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">
  <fonts count="3">
    <font><sz val="11"/><name val="Aptos"/></font>
    <font><b/><sz val="11"/><color rgb="FFFFFFFF"/><name val="Aptos"/></font>
    <font><sz val="10"/><name val="Aptos"/></font>
  </fonts>
  <fills count="3">
    <fill><patternFill patternType="none"/></fill>
    <fill><patternFill patternType="gray125"/></fill>
    <fill><patternFill patternType="solid"><fgColor rgb="FF05325F"/><bgColor indexed="64"/></patternFill></fill>
  </fills>
  <borders count="2">
    <border><left/><right/><top/><bottom/><diagonal/></border>
    <border>
      <left style="thin"><color rgb="FFD7E5EF"/></left>
      <right style="thin"><color rgb="FFD7E5EF"/></right>
      <top style="thin"><color rgb="FFD7E5EF"/></top>
      <bottom style="thin"><color rgb="FFD7E5EF"/></bottom>
      <diagonal/>
    </border>
  </borders>
  <cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>
  <cellXfs count="3">
    <xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>
    <xf numFmtId="0" fontId="1" fillId="2" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1">
      <alignment horizontal="center" vertical="center" wrapText="1"/>
    </xf>
    <xf numFmtId="0" fontId="2" fillId="0" borderId="1" xfId="0" applyBorder="1" applyAlignment="1">
      <alignment vertical="top" wrapText="1"/>
    </xf>
  </cellXfs>
  <cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles>
  <dxfs count="0"/>
  <tableStyles count="0" defaultTableStyle="TableStyleMedium2" defaultPivotStyle="PivotStyleLight16"/>
</styleSheet>
"""


def workbook_xml(names=("Content Table",)):
    tags = "".join(f'<sheet name="{html.escape(name)}" sheetId="{n}" r:id="rId{n}"/>'
                   for n, name in enumerate(names, 1))
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
            'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
            f'<sheets>{tags}</sheets></workbook>')


def workbook_rels_xml(count=1):
    types = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/"
    parts = [f'<Relationship Id="rId{n}" Type="{types}worksheet" Target="worksheets/sheet{n}.xml"/>'
             for n in range(1, count+1)]
    parts.append(f'<Relationship Id="rId{count+1}" Type="{types}styles" Target="styles.xml"/>')
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            + "".join(parts) + "</Relationships>")


def root_rels_xml() -> str:
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>
</Relationships>
"""


def content_types_xml(count=1):
    t = "application/vnd.openxmlformats-officedocument.spreadsheetml."
    tags = "".join(f'<Override PartName="/xl/worksheets/sheet{n}.xml" ContentType="{t}worksheet+xml"/>'
                   for n in range(1, count+1))
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
            '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
            '<Default Extension="xml" ContentType="application/xml"/>'
            f'<Override PartName="/xl/workbook.xml" ContentType="{t}sheet.main+xml"/>'
            f'<Override PartName="/xl/styles.xml" ContentType="{t}styles+xml"/>'
            f'{tags}</Types>')


def write_workbook(sheets, path):
    check_sheets(sheets)
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("[Content_Types].xml", content_types_xml(len(sheets)))
        archive.writestr("_rels/.rels", root_rels_xml())
        archive.writestr("xl/workbook.xml", workbook_xml([name for name, _ in sheets]))
        archive.writestr("xl/_rels/workbook.xml.rels", workbook_rels_xml(len(sheets)))
        archive.writestr("xl/styles.xml", styles_xml())
        for n, (_, rows) in enumerate(sheets, 1):
            archive.writestr(f"xl/worksheets/sheet{n}.xml", build_sheet_xml(rows))


def write_xlsx(rows, path):
    write_workbook([(_table["DEFAULT_SHEET"], rows)], path)


def validate_xlsx(path, expected=None):
    with zipfile.ZipFile(path) as archive:
        if archive.testzip() is not None:
            raise ValueError("XLSX CRC mismatch.")
        for item in ("[Content_Types].xml", "_rels/.rels", "xl/_rels/workbook.xml.rels", "xl/styles.xml"):
            ET.fromstring(archive.read(item))
        labels = ET.fromstring(archive.read("xl/workbook.xml")).findall(".//{*}sheet")
        names = [x.get("name") for x in labels]
        if not names or (expected is not None and names != [name for name, _ in expected]):
            raise ValueError("XLSX sheet names or order differ from the input.")
        for n, name in enumerate(names, 1):
            sheet = ET.fromstring(archive.read(f"xl/worksheets/sheet{n}.xml"))
            if expected is not None:
                actual = [["".join(cell.itertext()) for cell in row.findall("{*}c")]
                          for row in sheet.findall(".//{*}row")]
                if actual != expected[n-1][1]:
                    raise ValueError(f"XLSX read-back differs in {name!r}.")


def _checked(sheets, path):
    write_workbook(sheets, path)
    validate_xlsx(path, sheets)


def main(argv=None):
    return _table["export"](_checked, "XLSX", argv)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, ET.ParseError, zipfile.BadZipFile) as error:
        sys.exit(str(error))
