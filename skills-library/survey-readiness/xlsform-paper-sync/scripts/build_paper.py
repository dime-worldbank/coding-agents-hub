#!/usr/bin/env python3
"""Build a paper questionnaire (Word or Excel) from an XLSForm. Never edits the form.

Usage:
  build_paper.py FORM.xlsx --format word|excel --lang LANGUAGE [-o OUT] [--title TITLE]

Layout (see references/paper-format.md): one table per module with four columns:
Variable | Question | Answer options | Skip / constraint. Excel adds a Cover tab that lists the modules.
One language per file. Calculate and metadata fields are not printed and are listed at the end.
"""
import argparse
import datetime
import html
import re

from xlsform import Form, cvalue, FILE_RE

REF = r"(\$\{[^}]+\}|(?<![\w.$}])\.(?![\w.]))"
SYM = {"!=": "\u2260", ">=": "\u2265", "<=": "\u2264", "=": "=", ">": ">", "<": "<"}
ALLOWED_FUNCS = {"not", "selected", "count-selected", "and", "or", "div", "mod"}


# ---------- expression to plain words ----------
def qref(form, name):
    it = form.byname.get(name)
    return "Q" + it["num"] if it and it.get("num") else name


def val_text(form, var, val):
    it = form.byname.get(var)
    if it and it.get("list"):
        for c in form.choices_for(it["list"]):
            if cvalue(c) == val:
                lab = form.clabel(c)
                return "%s (%s)" % (val, lab) if lab else val
    return val


def to_words(form, expr, self_name=None):
    """Return (text, needs_check). Falls back to the raw expression marked [CHECK]."""
    raw = expr.strip()
    tmp = re.sub(r"'[^']*'|\"[^\"]*\"", "", raw)
    funcs = set(re.findall(r"([A-Za-z_][\w:\-]*)\s*\(", tmp))
    if funcs - ALLOWED_FUNCS:
        return "[CHECK] " + raw, True

    def rname(tok):
        return self_name if tok == "." else tok[2:-1]

    def rtxt(tok):
        return "answer" if tok == "." else qref(form, tok[2:-1])

    s = raw
    s = re.sub(r"not\(\s*selected\(\s*%s\s*,\s*'([^']*)'\s*\)\s*\)" % REF,
               lambda m: "%s does not include %s" % (rtxt(m.group(1)), val_text(form, rname(m.group(1)), m.group(2))), s)
    s = re.sub(r"selected\(\s*%s\s*,\s*'([^']*)'\s*\)" % REF,
               lambda m: "%s includes %s" % (rtxt(m.group(1)), val_text(form, rname(m.group(1)), m.group(2))), s)
    s = re.sub(r"count-selected\(\s*%s\s*\)" % REF,
               lambda m: "number selected in " + rtxt(m.group(1)) if m.group(1) != "." else "number selected", s)

    def cmp_sub(m):
        var, op = rname(m.group(1)), m.group(2)
        val = next(g for g in (m.group(3), m.group(4), m.group(5)) if g is not None)
        if op in ("=", "!="):
            val = val_text(form, var, val)
        return "%s %s %s" % (rtxt(m.group(1)), SYM[op], val)

    s = re.sub(r"%s\s*(!=|>=|<=|=|>|<)\s*(?:'([^']*)'|\"([^\"]*)\"|(-?\d[\d.]*|-?[A-Za-z_]\w*))" % REF, cmp_sub, s)
    s = re.sub(r"\$\{([^}]+)\}", lambda m: qref(form, m.group(1)), s)
    s = re.sub(r"(?<![\w.$}])\.(?![\w.])", "answer", s)
    for k, v in SYM.items():
        if len(k) == 2:
            s = s.replace(k, v)
    return re.sub(r"\s+", " ", s).strip(), False


def constraint_words(form, c, self_name):
    m = re.fullmatch(r"\s*if\(\s*selected\(\s*\.\s*,\s*'?(-?\d+)'?\s*\)\s*,\s*count-selected\(\s*\.\s*\)\s*=\s*1\s*,"
                     r"\s*count-selected\(\s*\.\s*\)\s*>=\s*1\s*\)\s*", c)
    if m:
        return "Select at least one. If %s is selected, select only that option" % val_text(form, self_name, m.group(1)), False
    m = re.fullmatch(r"\(?\s*\.\s*>=\s*(-?[\d.]+)\s+and\s+\.\s*<=\s*(-?[\d.]+)\s*\)?", c.strip())
    if m:
        return "Valid range %s to %s" % (m.group(1), m.group(2)), False
    txt, chk = to_words(form, c, self_name)
    return ("Valid if: " + txt) if not chk else ("Valid if " + txt), chk


def clean_label(form, s):
    s = re.sub(r"<\s*br\s*/?\s*>|</\s*(p|h\d|div|li)\s*>", "\n", s or "", flags=re.I)
    s = html.unescape(re.sub(r"<[^>]+>", "", s)).replace("\xa0", " ")
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r"\s*\n\s*", "\n", s)
    s = re.sub(r"\n{2,}", "\n", s).strip()
    return re.sub(r"\$\{([^}]+)\}", lambda m: "[%s]" % qref(form, m.group(1)), s)


def calc_refs(form, *exprs):
    """Names of calculate fields (lookups, scores) that these expressions or labels refer to."""
    out = []
    for e in exprs:
        for r in re.findall(r"\$\{([^}]+)\}", e or ""):
            it = form.byname.get(r)
            if it and it["kind"] == "field" and it["base"] in ("calculate", "calculate_here") and r not in out:
                out.append(r)
    return out


# ---------- rows ----------
def options_lines(form, it):
    b = it["base"]
    if b in ("select_one", "select_multiple", "rank") and "search(" in it["appearance"]:
        m = FILE_RE.search(it["appearance"])
        return ["[CHECK] Options load from attached data: %s" % (m.group(1) if m else "see form"),
                "(Options are not listed on this paper.)"]
    if b in ("select_one", "select_multiple", "rank") and it["list"]:
        mark = ""
        rows = form.choices_for(it["list"])
        lines = []
        if not rows:
            lines.append("[CHECK] list '%s' not found on the choices sheet" % it["list"])
        for r in rows:
            lines.append("%s%s = %s" % (mark, cvalue(r), clean_label(form, form.clabel(r))))
        if it["other"]:
            lines.append("Other, specify: ________")
        if it["choice_filter"]:
            lines.append("[CHECK] Options are filtered: %s" % it["choice_filter"])
        return lines
    if b in ("select_one_from_file", "select_multiple_from_file"):
        f = it["type"].split()[1] if len(it["type"].split()) > 1 else "a file"
        return ["[CHECK] Options load from file %s" % f]
    simple = {"integer": "Number (whole)", "decimal": "Number (decimals allowed)", "text": "Text: ____________",
              "date": "Date: __ / __ / ____", "time": "Time: __ : __", "datetime": "Date and time",
              "geopoint": "GPS reading", "geotrace": "GPS trace", "geoshape": "GPS area", "image": "Photo",
              "audio": "Audio recording", "video": "Video", "barcode": "Scan barcode", "signature": "Signature",
              "acknowledge": "Acknowledge (tick)", "file": "File"}
    if b in simple:
        return [simple[b]]
    if b == "note":
        return ["(Read aloud. No answer.)"]
    return ["[CHECK] Field type: " + it["type"]]


def row_notes(form, it):
    notes = []
    media = ", ".join("%s: %s" % (k.split(":")[1], v) for k, v in it["raw"].items() if k.startswith("media:") and v)
    if media:
        notes.append("[Show or play: %s]" % media)
    cr = calc_refs(form, it["label"], it["hint"])
    if cr:
        notes.append("[CHECK] Filled in by the form from a lookup or calculation: %s" % ", ".join(cr))
    return notes


def module_rows(form, mi):
    mod = form.modules[mi]
    rows = []
    top = mod["cond"]
    if mod["repeat"]:
        cnt = mod["count"]
        w, _ = to_words(form, cnt) if cnt else ("as many times as needed", False)
        rows.append({"kind": "header", "var": mod["name"], "label": "Repeat this module: " + w, "options": [], "logic": []})
    if top:
        w, _ = to_words(form, top)
        cr = calc_refs(form, top)
        if cr:
            w += " [CHECK] depends on a lookup or calculation: %s" % ", ".join(cr)
        rows.append({"kind": "header", "var": "", "label": "Whole module", "options": [], "logic": ["Ask if: " + w]})
    for it in mod["items"]:
        conds = list(it["conds"])
        if top and it["stack"] and conds and conds[0] == top:
            conds = conds[1:]
        logic = []
        chk = False
        if conds and it["kind"] == "field":
            parts = []
            for c in conds:
                t, k = to_words(form, c, it["name"])
                parts.append(t)
            line = "Ask if: " + " and ".join(parts)
            cr = calc_refs(form, *conds)
            if cr:
                line += " [CHECK] depends on a lookup or calculation: %s" % ", ".join(cr)
            logic.append(line)
        if it["kind"] in ("begin_group", "begin_repeat"):
            cnt = it["repeat_count"]
            opt = []
            if it["kind"] == "begin_repeat":
                w, _ = to_words(form, cnt) if cnt else ("as many times as needed", False)
                opt = ["Repeat: " + w]
            sub = []
            if conds:
                parts = [to_words(form, c)[0] for c in conds]
                sub = ["Ask this section if: " + " and ".join(parts)]
                cr = calc_refs(form, *conds)
                if cr:
                    sub[0] += " [CHECK] depends on a lookup or calculation: %s" % ", ".join(cr)
            rows.append({"kind": "header", "var": it["name"], "label": it["label"] and clean_label(form, it["label"]) or it["name"],
                         "options": opt, "logic": sub})
            continue
        if it["data"] and it["constraint"]:
            t, _ = constraint_words(form, it["constraint"], it["name"])
            logic.append(t)
        rows.append({"kind": "q" if it["data"] else "note", "var": it["name"], "num": it["num"],
                     "label": clean_label(form, it["label"]) or "[no label]",
                     "instr": "" if "select all that apply" in (it["hint"] or "").lower() else
                              {"select_multiple": "(Select all that apply)", "rank": "(Rank the options)"}.get(it["base"], ""),
                     "hint": clean_label(form, it["hint"]), "options": options_lines(form, it), "logic": logic,
                     "notes": row_notes(form, it)})
    return rows


def attach_lines(form):
    pre, media = form.attachments()
    lines = ["Files the form needs when it runs. They are not part of this paper."]
    lines.append("Preload and lookup files: " + (", ".join(pre) if pre else "none") + ".")
    lines.append("Media files (images, audio, video): " + (", ".join(media) if media else "none") + ".")
    if pre:
        lines.append("Lists loaded from these files are marked [CHECK] in the tables. If these files were not included with the form, "
                     "please include them. Supply them to the paper's users, or print the list as an annex.")
    return lines


# ---------- Word ----------
def write_word(form, out, title, lang):
    from docx import Document
    from docx.enum.section import WD_ORIENT
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, Pt

    doc = Document()
    doc.styles["Normal"].font.name = "Calibri"
    doc.styles["Normal"].font.size = Pt(10)
    sec = doc.sections[0]
    sec.orientation = WD_ORIENT.LANDSCAPE
    sec.page_width, sec.page_height = max(sec.page_width, sec.page_height), min(sec.page_width, sec.page_height)
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, side, Cm(1.8))
    width = sec.page_width - sec.left_margin - sec.right_margin
    fr = [0.14, 0.38, 0.26, 0.22]
    s = form.settings

    def shade(c, color):
        tcPr = c._tc.get_or_add_tcPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:color"), "auto")
        shd.set(qn("w:fill"), color)
        tcPr.append(shd)

    def row_flags(row, header=False):
        trPr = row._tr.get_or_add_trPr()
        cs = OxmlElement("w:cantSplit")
        trPr.append(cs)
        if header:
            th = OxmlElement("w:tblHeader")
            trPr.append(th)

    def field(run, instr):
        a = OxmlElement("w:fldChar")
        a.set(qn("w:fldCharType"), "begin")
        i = OxmlElement("w:instrText")
        i.set(qn("xml:space"), "preserve")
        i.text = instr
        b = OxmlElement("w:fldChar")
        b.set(qn("w:fldCharType"), "end")
        for x in (a, i, b):
            run._r.append(x)

    def fill(c, lines, italic=False, bold_prefix=None):
        first = True
        for ln in lines:
            p = c.paragraphs[0] if first else c.add_paragraph()
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.space_before = Pt(0)
            if first and bold_prefix:
                r = p.add_run(bold_prefix + "  ")
                r.bold = True
            r = p.add_run(ln)
            r.italic = italic
            first = False

    # footer
    fp = sec.footer.paragraphs[0]
    fp.add_run("%s | Form version %s | Language: %s | Page " % (title, form.version_text or "n/a", lang))
    field(fp.add_run(), "PAGE")
    fp.add_run(" of ")
    field(fp.add_run(), "NUMPAGES")

    # cover
    doc.add_heading(title, 0)
    t = doc.add_table(rows=0, cols=2)
    t.style = "Table Grid"
    for k, v in (("Form title", s.get("form_title", "")), ("Form ID", s.get("form_id", "")),
                 ("Form version", form.version_text), ("Language", lang),
                 ("Date prepared", datetime.date.today().isoformat()),
                 ("Questions on this paper", str(len(form.questions)))):
        r = t.add_row().cells
        r[0].text, r[1].text = k, str(v)
        r[0].paragraphs[0].runs[0].bold = True
    doc.add_paragraph()
    doc.add_paragraph("Interview details").runs[0].bold = True
    for ln in ("Enumerator ID: ____________    Date: __ / __ / ____    Start time: __ : __    End time: __ : __",
               "Respondent or household ID: ______________________"):
        doc.add_paragraph(ln)
    doc.add_paragraph()
    doc.add_paragraph("How to read this paper").runs[0].bold = True
    for ln in ("Questions that allow several answers say \"(Select all that apply)\". Other questions take one answer.",
               "Italic text is an instruction for the enumerator. Plain text is read aloud.",
               "[Q3.1] in a question means: insert the answer to that question.",
               "'Ask if' means ask the question only when the condition is true. Otherwise skip it.",
               "'Valid' is the range or rule the answer must meet.",
               "[CHECK] marks something the program does that this paper could not put into words."):
        doc.add_paragraph(ln, style="List Bullet")
    doc.add_paragraph()
    doc.add_paragraph("Attachments and preloads").runs[0].bold = True
    for ln in attach_lines(form):
        doc.add_paragraph(ln)
    doc.add_paragraph()
    doc.add_paragraph("Modules").runs[0].bold = True
    mt = doc.add_table(rows=1, cols=3)
    mt.style = "Table Grid"
    for c, h in zip(mt.rows[0].cells, ("No.", "Module", "Questions")):
        c.text = h
        c.paragraphs[0].runs[0].bold = True
    for n, m in enumerate(form.modules, 1):
        if not m["items"]:
            continue
        r = mt.add_row().cells
        r[0].text, r[1].text, r[2].text = str(n), m["title"], str(m["n"])

    count = 0
    for mi, mod in enumerate(form.modules):
        if not mod["items"]:
            continue
        h = doc.add_heading("%d. %s" % (mi + 1, mod["title"]), 1)
        h.paragraph_format.page_break_before = True
        tb = doc.add_table(rows=1, cols=4)
        tb.style = "Table Grid"
        tb.autofit = False
        for c, hd in zip(tb.rows[0].cells, ("Variable", "Question", "Answer options", "Skip / constraint")):
            c.text = hd
            c.paragraphs[0].runs[0].bold = True
            shade(c, "D9E2F3")
        row_flags(tb.rows[0], True)
        for r in module_rows(form, mi):
            cells = tb.add_row().cells
            row_flags(tb.rows[-1])
            if r["kind"] == "header":
                shade_color = "F2F2F2"
                for c in cells:
                    shade(c, shade_color)
                fill(cells[0], [r["var"]])
                fill(cells[1], [r["label"]])
                fill(cells[2], r["options"] or [""])
                fill(cells[3], r["logic"] or [""])
                cells[1].paragraphs[0].runs[0].bold = True
                continue
            fill(cells[0], [r["var"]])
            fill(cells[1], [r["label"]] + ([r["instr"]] if r.get("instr") else []), bold_prefix=r["num"] or None)
            if r.get("hint"):
                fill_p = cells[1].add_paragraph()
                run = fill_p.add_run("Enumerator: " + r["hint"])
                run.italic = True
            for nt in r.get("notes", []):
                mp = cells[1].add_paragraph()
                mp.add_run(nt).italic = True
            fill(cells[2], r["options"] or [""])
            fill(cells[3], r["logic"] or [""])
            if r["kind"] == "note":
                for p in cells[1].paragraphs:
                    for run in p.runs:
                        run.italic = True
            else:
                count += 1
        for col, f in zip(tb.columns, fr):
            col.width = int(width * f)
        for row in tb.rows:
            for c, f in zip(row.cells, fr):
                c.width = int(width * f)

    om = form.omitted
    doc.add_heading("Fields not printed", 1).paragraph_format.page_break_before = True
    doc.add_paragraph("%d calculate and metadata fields are in the form but not on this paper. "
                      "Required settings, appearance, preload file contents, lookups (pulldata) and hidden calculations are also not shown." % len(om))
    if om:
        doc.add_paragraph(", ".join(i["name"] for i in om if i["name"]))
    doc.save(out)
    return count


# ---------- Excel ----------
def write_excel(form, out, title, lang):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.worksheet.properties import PageSetupProperties

    wb = Workbook()
    cv = wb.active
    cv.title = "Cover"
    s = form.settings
    bold = Font(bold=True)
    head_fill = PatternFill("solid", fgColor="D9E2F3")
    grey = PatternFill("solid", fgColor="F2F2F2")
    wrap = Alignment(wrap_text=True, vertical="top")

    cv["A1"] = title
    cv["A1"].font = Font(bold=True, size=16)
    info = (("Form title", s.get("form_title", "")), ("Form ID", s.get("form_id", "")),
            ("Form version", form.version_text), ("Language", lang),
            ("Date prepared", datetime.date.today().isoformat()),
            ("Questions on this paper", len(form.questions)))
    r = 3
    for k, v in info:
        cv.cell(r, 1, k).font = bold
        cv.cell(r, 2, v)
        r += 1
    r += 1
    cv.cell(r, 1, "How to read this workbook").font = bold
    for ln in ("One tab per module. Columns: Variable, Question, Answer options, Skip / constraint.",
               "Questions that allow several answers say \"(Select all that apply)\". Other questions take one answer. [Q3.1] means insert the answer to that question.",
               "'Ask if' = ask only when the condition is true. 'Valid' = the rule the answer must meet.",
               "[CHECK] marks something the program does that could not be put into words."):
        r += 1
        cv.cell(r, 1, ln)
    r += 2
    cv.cell(r, 1, "Attachments and preloads").font = bold
    for ln in attach_lines(form):
        r += 1
        cv.cell(r, 1, ln)
    r += 2
    cv.cell(r, 1, "Modules").font = bold
    r += 1
    for c, hd in enumerate(("No.", "Module", "Tab", "Questions"), 1):
        x = cv.cell(r, c, hd)
        x.font = bold
        x.fill = head_fill
    used = {"Cover"}
    count = 0
    mod_rows = []
    for mi, mod in enumerate(form.modules):
        if not mod["items"]:
            continue
        base = re.sub(r"[\[\]:*?/\\]", "", "%02d %s" % (mi + 1, mod["title"]))[:31].strip()
        tab, k = base, 2
        while tab in used:
            tab = base[:28] + " %d" % k
            k += 1
        used.add(tab)
        ws = wb.create_sheet(tab)
        ws["A1"] = "%d. %s" % (mi + 1, mod["title"])
        ws["A1"].font = Font(bold=True, size=13)
        for c, hd in enumerate(("Variable", "Question", "Answer options", "Skip / constraint"), 1):
            x = ws.cell(3, c, hd)
            x.font = bold
            x.fill = head_fill
        rr = 4
        for row in module_rows(form, mi):
            q = row["label"]
            if row["kind"] == "q":
                q = "%s  %s" % (row["num"], q)
                count += 1
            if row.get("instr"):
                q += "\n" + row["instr"]
            if row.get("hint"):
                q += "\n[Enumerator: %s]" % row["hint"]
            for nt in row.get("notes", []):
                q += "\n" + nt
            vals = [row["var"], q, "\n".join(row["options"]), "\n".join(row["logic"])]
            for c, v in enumerate(vals, 1):
                x = ws.cell(rr, c, v)
                x.alignment = wrap
                if row["kind"] == "header":
                    x.fill = grey
                    x.font = bold
            rr += 1
        for c, wd in zip("ABCD", (18, 60, 42, 42)):
            ws.column_dimensions[c].width = wd
        ws.freeze_panes = "A4"
        ws.page_setup.orientation = "landscape"
        ws.page_setup.fitToWidth = 1
        ws.page_setup.fitToHeight = 0
        ws.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True)
        ws.print_title_rows = "3:3"
        mod_rows.append((mi + 1, mod["title"], tab, mod["n"]))
    r0 = r
    for n, (num, t, tab, nq) in enumerate(mod_rows, 1):
        rr = r0 + n
        cv.cell(rr, 1, num)
        link = cv.cell(rr, 2, t)
        link.hyperlink = "#'%s'!A1" % tab
        link.font = Font(color="0563C1", underline="single")
        cv.cell(rr, 3, tab)
        cv.cell(rr, 4, nq)
    rr = r0 + len(mod_rows) + 2
    cv.cell(rr, 1, "Fields not printed").font = bold
    om = form.omitted
    cv.cell(rr + 1, 1, "%d calculate and metadata fields are in the form but not on this paper. "
            "Required settings, appearance, preload file contents, lookups (pulldata) and hidden calculations are also not shown." % len(om))
    if om:
        cv.cell(rr + 2, 1, ", ".join(i["name"] for i in om if i["name"]))
    cv.column_dimensions["A"].width = 24
    cv.column_dimensions["B"].width = 40
    cv.column_dimensions["C"].width = 30
    cv.column_dimensions["D"].width = 12
    wb.save(out)
    return count


def verify(path, fmt):
    """Count numbered questions in the written file."""
    pat = re.compile(r"^\d+\.\d+\s")
    n = 0
    if fmt == "word":
        from docx import Document
        d = Document(path)
        for t in d.tables:
            if len(t.columns) == 4:
                for row in t.rows[1:]:
                    if pat.match(row.cells[1].text.strip()):
                        n += 1
    else:
        from openpyxl import load_workbook
        wb = load_workbook(path)
        for ws in wb.worksheets:
            if ws.title == "Cover":
                continue
            for row in ws.iter_rows(min_row=4, min_col=2, max_col=2, values_only=True):
                if row[0] and pat.match(str(row[0])):
                    n += 1
    return n


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("form")
    ap.add_argument("--format", choices=["word", "excel"], required=True)
    ap.add_argument("--lang")
    ap.add_argument("-o", "--out")
    ap.add_argument("--title")
    a = ap.parse_args()
    form = Form(a.form, a.lang)
    form.require_lang()
    title = a.title or form.settings.get("form_title") or "Questionnaire"
    ext = "docx" if a.format == "word" else "xlsx"
    out = a.out or "paper-%s.%s" % (re.sub(r"\W+", "-", title.lower()).strip("-"), ext)
    lang = form.lang or "default"
    n = write_word(form, out, title, lang) if a.format == "word" else write_excel(form, out, title, lang)
    v = verify(out, a.format)
    q = len(form.questions)
    print("Wrote %s" % out)
    print("Form questions: %d. Questions written: %d. Questions found in the file: %d. %s"
          % (q, n, v, "Counts agree." if q == n == v else "COUNTS DO NOT AGREE: investigate before sharing."))
    print("Not printed: %d calculate and metadata fields." % len(form.omitted))
    pre, media = form.attachments()
    print("Preload or lookup files the form uses: %s. Media files: %s." % (", ".join(pre) or "none", ", ".join(media) or "none"))
    if pre:
        print("If the preload file(s) were not attached, please include them: %s. Lists loaded from them are marked [CHECK]." % ", ".join(pre))
    print("Look for [CHECK] in the file: skip logic or options the script could not put into words.")


if __name__ == "__main__":
    main()
