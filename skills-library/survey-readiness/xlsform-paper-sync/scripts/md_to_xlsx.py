#!/usr/bin/env python3
"""Turn Markdown tables into an Excel workbook: one sheet per '## heading'. Changes no input.

Usage:
  md_to_xlsx.py INPUT.md OUTPUT.xlsx

Each '## name' starts a sheet. The first Markdown table after it fills the sheet (more tables under
the same heading are appended below with a blank row). Write a pipe inside a cell as \\|.
Used for discrepancies.xlsx. For an XLSForm, build the file from the SurveyCTO skill's template instead.
"""
import re
import sys

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

SPLIT = re.compile(r"(?<!\\)\|")


def parse(text):
    sheets, name, rows = [], None, []
    for line in text.splitlines():
        if line.startswith("## "):
            if name is not None:
                sheets.append((name, rows))
            name, rows = line[3:].strip(), []
        elif line.strip().startswith("|") and name is not None:
            cells = [c.strip().replace("\\|", "|") for c in SPLIT.split(line.strip())[1:-1]]
            if cells and all(re.fullmatch(r":?-{2,}:?|-+", c) or c == "" for c in cells) and any(cells):
                continue
            rows.append(cells)
        elif not line.strip() and rows and rows[-1] != []:
            rows.append([])
    if name is not None:
        sheets.append((name, rows))
    return sheets


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sheets = parse(open(sys.argv[1], encoding="utf-8").read())
    if not sheets:
        sys.exit("No '## heading' with a table found.")
    wb = Workbook()
    wb.remove(wb.active)
    used = set()
    fill = PatternFill("solid", fgColor="D9E2F3")
    for name, rows in sheets:
        while rows and rows[-1] == []:
            rows.pop()
        title = re.sub(r"[\[\]:*?/\\]", "", name)[:31] or "Sheet"
        base, k = title, 2
        while title in used:
            title = base[:28] + " %d" % k
            k += 1
        used.add(title)
        ws = wb.create_sheet(title)
        header_next = True
        widths = {}
        for r, cells in enumerate(rows, 1):
            if not cells:
                header_next = True
                continue
            for c, v in enumerate(cells, 1):
                x = ws.cell(r, c, v)
                x.alignment = Alignment(wrap_text=True, vertical="top")
                if header_next:
                    x.font = Font(bold=True)
                    x.fill = fill
                widths[c] = max(widths.get(c, 8), min(len(v) + 2, 60))
            header_next = False
        for c, wd in widths.items():
            ws.column_dimensions[ws.cell(1, c).column_letter].width = wd
        ws.freeze_panes = "A2"
    wb.save(sys.argv[2])
    print("Wrote %s with %d sheets: %s" % (sys.argv[2], len(sheets), ", ".join(wb.sheetnames)))


if __name__ == "__main__":
    main()
