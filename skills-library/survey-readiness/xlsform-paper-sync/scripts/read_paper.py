#!/usr/bin/env python3
"""Convert a paper questionnaire to Markdown text so it can be read. Changes no file.

Usage:
  read_paper.py FILE.docx|FILE.xlsx|FILE.pdf [-o out.md]

Word: paragraphs in order, headings marked with #, tables as Markdown tables.
Excel: one '## sheet' section per tab, rows as a Markdown table.
PDF: text layer through pdftotext (a scanned PDF has no text: read the pages as images or ask for the Word or Excel original).
If this script fails, try: markitdown FILE -o out.md   or   pandoc -t gfm --wrap=none FILE.docx -o out.md
"""
import argparse
import shutil
import subprocess
import sys


def md_table(rows):
    rows = [[(c or "").replace("\n", " / ").replace("|", "\\|").strip() for c in r] for r in rows]
    rows = [r for r in rows if any(r)]
    if not rows:
        return []
    n = max(len(r) for r in rows)
    rows = [r + [""] * (n - len(r)) for r in rows]
    out = ["| " + " | ".join(rows[0]) + " |", "|" + "---|" * n]
    out += ["| " + " | ".join(r) + " |" for r in rows[1:]]
    return out


def read_docx(path):
    from docx import Document
    from docx.oxml.ns import qn
    from docx.table import Table
    from docx.text.paragraph import Paragraph
    d = Document(path)
    out = []
    for ch in d.element.body.iterchildren():
        if ch.tag == qn("w:p"):
            p = Paragraph(ch, d)
            t = p.text.strip()
            if not t:
                continue
            st = (p.style.name or "") if p.style is not None else ""
            if st.startswith("Heading") or st == "Title":
                digits = "".join(c for c in st if c.isdigit())
                out.append("\n" + "#" * (int(digits) + 1 if digits else 1) + " " + t)
            else:
                out.append(t)
        elif ch.tag == qn("w:tbl"):
            tb = Table(ch, d)
            out.append("")
            out += md_table([[c.text for c in r.cells] for r in tb.rows])
            out.append("")
    return "\n".join(out)


def read_xlsx(path):
    from openpyxl import load_workbook
    wb = load_workbook(path, data_only=True)
    out = []
    for ws in wb.worksheets:
        out.append("\n## " + ws.title + "\n")
        rows = [["" if v is None else str(v) for v in r] for r in ws.iter_rows(values_only=True)]
        while rows and not any(rows[-1]):
            rows.pop()
        out += md_table(rows)
    return "\n".join(out)


def read_pdf(path):
    if not shutil.which("pdftotext"):
        sys.exit("pdftotext not found. Try: markitdown FILE.pdf -o out.md, or read the pages as images.")
    r = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True)
    if len(r.stdout.strip()) < 50:
        sys.exit("The PDF has almost no text layer (probably a scan). Read the pages as images or ask for the Word or Excel original.")
    return r.stdout


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("-o", "--out")
    a = ap.parse_args()
    ext = a.file.lower().rsplit(".", 1)[-1]
    if ext == "docx":
        text = read_docx(a.file)
    elif ext in ("xlsx", "xlsm"):
        text = read_xlsx(a.file)
    elif ext == "pdf":
        text = read_pdf(a.file)
    else:
        sys.exit("Unsupported file type: " + ext)
    if a.out:
        open(a.out, "w", encoding="utf-8").write(text + "\n")
        print("Wrote %s (%d lines)" % (a.out, text.count("\n") + 1))
    else:
        print(text)


if __name__ == "__main__":
    main()
