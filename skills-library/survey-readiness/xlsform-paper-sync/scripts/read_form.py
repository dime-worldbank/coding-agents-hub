#!/usr/bin/env python3
"""Read an XLSForm (.xlsx). Changes no file.

Usage:
  read_form.py summary FORM.xlsx
  read_form.py check   FORM.xlsx [--style-guide] [-o out.md]
  read_form.py dump    FORM.xlsx [--lang LANGUAGE] [-o out.md]

summary  languages, sheets, modules with question counts, lists loaded from files.
check    mechanical checks only (structure, names, references, lists, labels, settings),
         as a findings table graded critical / major / minor.
dump     module-by-module table of questions with effective skip logic, for comparison.
"""
import argparse
import re
import sys
from collections import Counter, defaultdict

from xlsform import Form, cvalue, is_yes, refs, SELECTS, META

SEV_ORDER = {"critical": 0, "major": 1, "minor": 2}
PII_NAME = re.compile(r"(phone|mobile|address|gps|geopoint|latitude|longitude|dob|birth|first_?name|"
                      r"last_?name|full_?name|resp_?name|^name$|_name$)", re.I)
NUM_WATCH = re.compile(r"(^|_)(age|area|qty|quantity|amount|price|cost|income|expend\w*|wage|salary)(_|$)", re.I)
NONE_LABEL = re.compile(r"^\s*(none|no one|nothing|don'?t know|do not know|refus\w*|dk)\b", re.I)
FILE_REF = re.compile(r"(?:search|pulldata)\(\s*['\"]([^'\"]+)['\"]")


def esc(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


class Findings:
    def __init__(self):
        self.d, self.order, self.ran = {}, [], []

    def add(self, key, sev, issue, why, fix, where=None, opt=False):
        if key not in self.d:
            self.d[key] = {"sev": sev, "issue": issue, "why": why, "fix": fix, "where": [], "opt": opt}
            self.order.append(key)
        if where:
            self.d[key]["where"].append(where)

    def optional_table(self):
        rows = [k for k in self.order if self.d[k]["opt"]]
        if not rows:
            return "None found."
        out = ["| # | Recommendation | Where | Why | Suggested change |", "|---|---|---|---|---|"]
        for n, k in enumerate(rows, 1):
            f = self.d[k]
            w = f["where"]
            where = ", ".join(w[:5]) + (" (+%d more)" % (len(w) - 5) if len(w) > 5 else "")
            out.append("| %d | %s | %s | %s | %s |" % (n, esc(f["issue"]), esc(where), esc(f["why"]), esc(f["fix"])))
        return "\n".join(out)

    def table(self):
        rows = sorted([k for k in self.order if not self.d[k]["opt"]], key=lambda k: SEV_ORDER[self.d[k]["sev"]])
        out = ["| # | Severity | Issue | Where | Why it matters | Suggested change |", "|---|---|---|---|---|---|"]
        for n, k in enumerate(rows, 1):
            f = self.d[k]
            w = f["where"]
            where = ", ".join(w[:5]) + (" (+%d more)" % (len(w) - 5) if len(w) > 5 else "")
            out.append("| %d | %s | %s | %s | %s | %s |" % (n, f["sev"], esc(f["issue"]), esc(where),
                                                           esc(f["why"]), esc(f["fix"])))
        return "\n".join(out), Counter(self.d[k]["sev"] for k in self.order if not self.d[k]["opt"])


def w(it):
    return "%s (row %d)" % (it["name"] or it["type"], it["row"])


def run_checks(f, style=False):
    F = Findings()
    items = f.items
    fields = [i for i in items if i["kind"] == "field" and i["base"]]
    data = [i for i in fields if i["data"]]
    not_checked = []

    # ---- sheets and settings ----
    F.ran.append("Sheets and settings")
    uses_select = any(i["list"] for i in fields)
    if uses_select and not f.has_choices:
        F.add("nochoices", "critical", "Select questions but no choices sheet", "The form will not upload.",
              "Restore the choices sheet.")
    if not f.has_settings:
        F.add("nosettings", "major", "No settings sheet", "No form ID, version or encryption key.",
              "Add a settings sheet.")
    st = f.settings
    pii = any(PII_NAME.search(i["name"] or "") or i["base"] == "geopoint" for i in data)
    if f.has_settings and not st.get("public_key"):
        F.add("nokey", "critical" if pii else "major",
              "No encryption key (public_key) in settings" + (" and the form seems to collect personal data" if pii else ""),
              "Data are not encrypted at rest. A key cannot be added to a form that is already deployed.",
              "Set the key before the first upload. Critical if personal data are collected.")
    if f.has_settings and not st.get("form_id"):
        F.add("noformid", "major", "No form_id in settings", "Deployed versions cannot be traced.", "Set form_id.")
    vf = f.version_formula
    bases = {i["base"] for i in fields}
    miss = [m for m in ("start", "end", "deviceid") if m not in bases]
    if miss:
        F.add("meta", "minor", "Missing metadata field(s): " + ", ".join(miss),
              "Duration and device checks are not possible.", "Add start, end and deviceid fields.")

    # ---- structure ----
    F.ran.append("Group and repeat structure")
    stack = []
    for i in items:
        if i["kind"].startswith("begin"):
            stack.append(i)
        elif i["kind"].startswith("end"):
            if not stack:
                F.add("stray", "critical", "End row with no matching begin", "The form will not upload.",
                      "Remove or fix the row.", w(i))
                continue
            b = stack.pop()
            if b["kind"].split("_")[1] != i["kind"].split("_")[1]:
                F.add("endtype", "major", "End row closes the wrong type (group vs repeat)",
                      "Nesting is wrong.", "Match each end to its begin.", w(i))
            elif not i["name"]:
                F.add("endname", "minor", "End row has no name", "Large forms are harder to navigate.",
                      "Name each end like its begin.", w(i))
            elif i["name"] != b["name"]:
                F.add("endname2", "minor", "End row name differs from its begin", "Large forms are harder to navigate.",
                      "Name each end like its begin.", w(i))
    for b in stack:
        F.add("unclosed", "critical", "Begin row never closed", "The form will not upload.", "Add the end row.", w(b))

    # ---- names ----
    F.ran.append("Names: unique, valid characters, length")
    seen = defaultdict(list)
    for i in items:
        if i["kind"].startswith("end"):
            continue
        nm = i["name"]
        if not nm:
            if i["type"]:
                F.add("noname", "major", "Row has no name", "It cannot be referenced or exported.", "Add a name.", w(i))
            continue
        if i["rawname"] != i["rawname"].strip():
            F.add("space", "minor", "Name has a leading or trailing space", "Breaks references.", "Trim it.", w(i))
        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", nm):
            F.add("badchar", "major", "Name has spaces or special characters, or starts with a digit",
                  "Can break exports and expressions.", "Use letters, digits and underscores.", w(i))
        lim = 32 - 2 * i["rdepth"]
        if len(nm) > lim:
            F.add("long", "major", "Name longer than %d characters (32 minus 2 per repeat level)" % lim,
                  "Stata truncates long names after export.", "Shorten it.", "%s [%d]" % (w(i), len(nm)))
        if i["kind"] == "field":
            seen[nm.lower()].append(i)
        if style and nm != nm.lower():
            F.add("lower", "minor", "Name is not lowercase", "The Style Guide asks for lowercase names.",
                  "Use lowercase.", w(i), opt=True)
    for nm, lst in seen.items():
        if len(lst) > 1:
            F.add("dup", "critical", "Duplicate field name", "Data overwrite or the form will not upload.",
                  "Rename so each name is unique, and update references.", "%s: rows %s" % (nm, ", ".join(str(x["row"]) for x in lst)))

    # ---- references and expressions ----
    F.ran.append("References: undefined, forward, self, outdated functions")
    names = f.byname
    cols = [("relevant", "relevant"), ("constraint", "constraint"), ("calculation", "calculation"),
            ("choice_filter", "choice_filter"), ("repeat_count", "repeat_count"), ("label", "label"), ("hint", "hint")]
    for i in items:
        if i["kind"].startswith("end"):
            continue
        for col, label in cols:
            for r in refs(i[col]):
                if r.startswith("last-saved") or "#" in r or r == ".":
                    continue
                if r not in names:
                    F.add("undef_" + label, "critical", "%s refers to a field that does not exist" % label,
                          "The form will not upload or shows blanks.", "Fix the reference.", "%s -> ${%s}" % (w(i), r))
                elif names[r]["pos"] > i["pos"] and col in ("relevant", "calculation", "constraint", "label"):
                    F.add("fwd_" + label, "major", "%s refers to a field defined later in the form" % label,
                          "The value does not exist yet when the expression runs.",
                          "Move the question or the dependency.", "%s -> ${%s}" % (w(i), r))
        if i["name"] and i["name"] in refs(i["relevant"]):
            F.add("selfref", "major", "relevant refers to its own question", "The question can never appear correctly.",
                  "Remove the self-reference.", w(i))
        for col in ("calculation", "relevant", "constraint"):
            if re.search(r"\bposition\(|jr:choice-name\(", i[col]):
                F.add("outdated", "major", "Outdated function (position or jr:choice-name)", "May fail in current versions.",
                      "Use index() and choice-label().", w(i))
        if re.search(r"\$\{[^}]+\}\s*(?:div|/)\s*\$\{", i["calculation"]) and "if(" not in i["calculation"]:
            F.add("div", "minor", "Possible division by zero or blank", "The calculation may return an error.",
                  "Guard with if(${x} != 0, ..., '').", w(i))
        for col in ("appearance", "calculation", "type"):
            for fn in FILE_REF.findall(i[col]):
                not_checked.append(fn)
        if i["base"] in ("select_one_from_file", "select_multiple_from_file") and len(i["type"].split()) > 1:
            not_checked.append(i["type"].split()[1])

    # ---- skip logic vs choice values ----
    F.ran.append("Skip logic: values in choice lists, select_multiple operators")
    cmp_re = re.compile(r"\$\{([^}]+)\}\s*(!?=)\s*(?:'([^']*)'|\"([^\"]*)\"|(-?[\w.]+))")
    sel_re = re.compile(r"selected\(\s*\$\{([^}]+)\}\s*,\s*'([^']*)'")
    for i in items:
        if i["kind"].startswith("end") or not i["relevant"]:
            continue
        for var, op, a, b, c in cmp_re.findall(i["relevant"]):
            q = names.get(var)
            if not q or not q["list"]:
                continue
            if q["base"] == "select_multiple":
                F.add("selmulti", "major", "select_multiple compared with = or !=", "Wrong when several options are chosen.",
                      "Use selected(${x}, 'value').", w(i))
            elif q["base"] == "select_one" and f.choices_for(q["list"]):
                val = a or b or c
                if val not in {cvalue(x) for x in f.choices_for(q["list"])}:
                    F.add("badval", "critical", "Skip tests a value that is not in the choice list",
                          "The question may never appear.", "Use a valid choice value.", "%s: %s" % (w(i), val))
        for var, val in sel_re.findall(i["relevant"]):
            q = names.get(var)
            if q and q["list"] and f.choices_for(q["list"]) and val not in {cvalue(x) for x in f.choices_for(q["list"])}:
                F.add("badval", "critical", "Skip tests a value that is not in the choice list",
                      "The question may never appear.", "Use a valid choice value.", "%s: %s" % (w(i), val))

    # ---- choice lists ----
    F.ran.append("Choice lists: exist, unique values, numeric values, labels, unused")
    used = set()
    for i in fields:
        if i["list"] and i["base"] in ("select_one", "select_multiple", "rank"):
            used.add(i["list"])
            if f.has_choices and i["list"] not in f.lists:
                F.add("nolist", "critical", "Select question names a list that is not on the choices sheet",
                      "The form will not upload.", "Add the list or fix the name.", w(i))
    for ln, rows in f.lists.items():
        if ln and ln not in used and not any(ln in (i["type"] + " " + i["appearance"] + " " + i["choice_filter"]) for i in items):
            F.add("unused", "minor", "Choice list defined but never used", "Often a typo in a list name.",
                  "Remove it or fix the name.", ln)
        vals = [cvalue(r) for r in rows]
        for v, n in Counter(vals).items():
            if v and n > 1:
                F.add("dupval", "major", "Duplicate choice value within a list", "Answers cannot be told apart.",
                      "Make values unique.", "%s: %s" % (ln, v))
        for r in rows:
            v, lab = cvalue(r), f.clabel(r)
            if lab and not v or v and not lab and not any(k.startswith("label") and r.get(k) for k in r):
                F.add("halfchoice", "major", "Choice has a label without a value, or a value without a label",
                      "Incomplete option.", "Complete it.", "%s row %d" % (ln, r["_row"]))
            if v and not re.fullmatch(r"-?\d+", v):
                F.add("nonnum", "minor", "Choice value is not an integer", "Text values break on case and spelling.",
                      "Use integer codes.", "%s: %s" % (ln, v))
    for i in fields:
        if i["base"] == "select_multiple" and i["list"] in f.lists:
            if any(NONE_LABEL.search(f.clabel(r)) for r in f.lists[i["list"]]) and "count-selected" not in i["constraint"]:
                F.add("noneexcl", "major", "select_multiple has a 'None' or \"Don't know\" option but no exclusivity rule",
                      "'None' can be chosen with other options.",
                      "Add: not(selected(., 'x') and count-selected(.) > 1).", w(i))

    # ---- labels and translations ----
    F.ran.append("Labels: present, translated, numbering, piped values, enumerator text")
    default = f.lang or (f.langs[0][0] if f.langs else None)
    for i in fields:
        if i["data"] or i["base"] == "note":
            if not f.text(i["raw"], "label", default) and not any(f.text(i["raw"], "label", d, strict=True) for d, _ in f.langs):
                F.add("nolabel", "major", "Question has no label", "The enumerator sees nothing.", "Add the label.", w(i))
            elif len(f.langs) > 1:
                for d, _ in f.langs:
                    if not f.text(i["raw"], "label", d, strict=True):
                        F.add("notrans_" + d, "major", "Label missing in %s" % d, "Respondents or enumerators see a blank.",
                              "Supply the translation.", w(i))
            lab = f.text(i["raw"], "label", default)
            if re.match(r"^\s*[\(\[]?\s*(enumerator|interviewer|enum|surveyor)\b", lab, re.I):
                F.add("enumtext", "minor", "Enumerator instruction sits in the label", "Mixed with text read aloud.",
                      "Move it to the hint column.", w(i))
            for r in refs(lab):
                q = names.get(r)
                if q and q["list"]:
                    F.add("pipecode", "minor",
                          "Label pipes a select answer", "The enumerator sees the code, not the label.",
                          "Load the choice label with a calculate field.", w(i))
    if len(f.langs) > 1 and f.has_choices:
        for ln, rows in f.lists.items():
            for d, _ in f.langs:
                bad = [r for r in rows if cvalue(r) and not f.clabel(r, d, strict=True)]
                if bad:
                    F.add("choicetrans_" + d, "major", "Choice labels missing in %s" % d, "Blank options.",
                          "Supply the translation.", "%s (%d)" % (ln, len(bad)))
    numtok = Counter()
    where_num = defaultdict(list)
    for i in data:
        lab = f.text(i["raw"], "label", default)
        m = re.match(r"^\s*(?:Q\.?\s*)?([A-Za-z]{0,3}\d+(?:\.\d+)+)(?:[.):\s])", lab) or \
            re.match(r"^\s*(?:Q\.?\s*)?([A-Za-z]{0,3}\d+)[.):]\s", lab)
        if m:
            numtok[m.group(1)] += 1
            where_num[m.group(1)].append(w(i))
    for tok, n in numtok.items():
        if n > 1:
            F.add("dupnum", "major", "Same question number on more than one label", "Confuses staff and the paper version.",
                  "Renumber.", "%s: %s" % (tok, ", ".join(where_num[tok][:3])))

    # ---- stata labels ----
    F.ran.append("Stata labels")
    has_stata = any(re.match(r"^label\s*::?\s*stata", h.strip(), re.I) for h in f.survey_hdr)
    if not has_stata:
        F.add("nostata", "minor", "No label:stata column in survey", "Variable labels in Stata are long or missing.",
              "Add the column if the team uses Stata (English, 80 characters or fewer).")
    else:
        for i in data:
            lab = i["raw"].get("label:stata") or i["raw"].get("label::stata") or ""
            if len(lab) > 80:
                F.add("stata80", "minor", "Stata label over 80 characters", "Stata truncates it.", "Shorten.", w(i))

    # ---- validation ----
    F.ran.append("Validation: required, numeric constraints, constraint messages")
    has_req = any(h.strip().lower() == "required" for h in f.survey_hdr)
    inputs = [i for i in data if i["base"] not in ("geopoint",)]
    if not has_req:
        F.add("noreq", "major", "No required column", "Enumerators can skip any question.", "Add it and set required.")
    elif inputs:
        n_not = sum(1 for i in inputs if not is_yes(i["required"]))
        if n_not > 0.5 * len(inputs):
            F.add("manynotreq", "major", "Most input questions are not required (%d of %d)" % (n_not, len(inputs)),
                  "Missing data. Allow non-answers as choices and use relevance instead.",
                  "Confirm which questions may be skipped, then set the rest to required.")
    for i in fields:
        if i["base"] == "note" and is_yes(i["required"]) and not i["conds"]:
            F.add("reqnote", "critical", "Required note with no relevance", "The enumerator cannot move on.",
                  "Make it not required, or add a relevance condition.", w(i))
        if i["base"] in ("integer", "decimal") and not i["constraint"]:
            F.add("numnocon", "major" if NUM_WATCH.search(i["name"] or "") else "minor",
                  "Numeric question with no constraint", "Implausible values pass.",
                  "Ask the team for a plausible range. Do not invent one.", w(i))
        if i["constraint"] and not i["cmsg"]:
            F.add("nocmsg", "minor", "Constraint without a message", "The enumerator does not know why it fails.",
                  "Add a message.", w(i))
        if ("publishable" in {h.strip().lower() for h in f.survey_hdr} and is_yes(i["publishable"])
                and (PII_NAME.search(i["name"] or "") or i["base"] == "geopoint")):
            F.add("pubpii", "major", "Personal-data field marked publishable", "Could be shared by mistake.",
                  "Remove the publishable flag.", w(i))

    # ---- consent ----
    F.ran.append("Consent: exists, comes early, later modules gated")
    cons = next((i for i in data if "consent" in (i["name"] or "").lower()), None)
    if not cons:
        F.add("noconsent", "major", "No consent question found", "Consent may be collected outside the form.",
              "Add one, or confirm where consent is recorded.")
    else:
        before = [i for i in data if i["pos"] < cons["pos"]]
        if len(before) > 5:
            F.add("lateconsent", "minor", "%d questions come before consent" % len(before),
                  "Consent should come first.", "Move consent up.")
        for mi, mod in enumerate(f.modules):
            cm = cons["module"]
            if cm is not None and mi <= cm:
                continue
            qs = [i for i in mod["items"] if i["data"]]
            if qs and not any(cons["name"] in refs(" ".join(i["conds"])) for i in qs):
                F.add("ungated", "critical", "Module is not gated on consent",
                      "Interviews continue after a refusal. (Check if the form ends another way.)",
                      "Gate the module on consent, or end the form on refusal.", mod["title"])

    # ---- repeated conditions ----
    F.ran.append("Repeated skip conditions that belong on a group")
    for mod in f.modules:
        c = Counter(i["relevant"] for i in mod["items"] if i["data"] and i["relevant"])
        for cond, n in c.items():
            if n >= 4:
                F.add("repcond", "minor", "Same skip condition repeated on 4 or more questions",
                      "Easy to get out of step.", "Move it to a group.", "%s: %s" % (mod["title"], cond))

    # ---- Style Guide (only when the user asks for it) ----
    if style:
        F.ran.append("Style Guide recommendations: special codes, version format, lowercase names")
    for ln, rows in (f.lists.items() if style else []):
        for r in rows:
            lab = f.clabel(r)
            if re.match(r"^\s*don'?t know", lab, re.I) and cvalue(r) != "-99":
                F.add("c99", "minor", "Don't know is not -99", "Special codes should match across lists.",
                      "Use -99.", "%s: %s" % (ln, cvalue(r)), opt=True)
            if re.match(r"^\s*refus", lab, re.I) and cvalue(r) != "-88":
                F.add("c88", "minor", "Refused is not -88", "Special codes should match across lists.",
                      "Use -88.", "%s: %s" % (ln, cvalue(r)), opt=True)
            if re.match(r"^\s*other\b", lab, re.I) and cvalue(r) != "-9":
                F.add("c9", "minor", "Other is not -9", "Special codes should match across lists.",
                      "Use -9.", "%s: %s" % (ln, cvalue(r)), opt=True)
    if style and vf and not all(k in vf.upper() for k in ("YEAR", "MONTH", "DAY", "HOUR", "MINUTE")):
        F.add("verfmt", "minor", "Version formula is not yymmddhhmm", "Each upload should be greater than the last.",
              "Use the template's formula.", opt=True)

    nc = [
        "Whether each skip reaches the right people (universe) and whether constraint ranges are plausible: needs the team.",
        "Question wording and design.",
    ]
    if style:
        nc.append("Style Guide items that need the template and naming document: colour coding, module prefixes, blank rows between modules.")
    pre, media = f.attachments()
    for fn in sorted(set(not_checked) | set(pre)):
        nc.append("Contents of file %s. If it was not attached, please include it so the list or lookup can be checked." % fn)
    for fn in media:
        nc.append("Media file %s is referenced but not read." % fn)
    return F, nc


def cmd_summary(f):
    print("# Form summary\n")
    s = f.settings
    print("- File: %s" % f.path)
    print("- Form title / ID / version: %s / %s / %s" % (s.get("form_title", ""), s.get("form_id", ""), f.version_text))
    _pre, _media = f.attachments()
    print("- Preload or lookup files used: %s. Media files used: %s." % (", ".join(_pre) or "none", ", ".join(_media) or "none"))
    print("- Label languages: %s" % (", ".join(d for d, _ in f.langs) or "none found"))
    print("- Survey rows: %d. Choice lists: %d. Questions: %d. Calculate and metadata fields: %d."
          % (len(f.survey), len(f.lists), len(f.questions), len(f.omitted)))
    print("\n| # | Module | Questions | Repeat |\n|---|---|---|---|")
    for n, m in enumerate(f.modules, 1):
        print("| %d | %s | %d | %s |" % (n, esc(m["title"]), m["n"], "yes" if m["repeat"] else ""))
    files = sorted({x for i in f.items for col in ("appearance", "calculation", "type")
                    for x in FILE_REF.findall(i[col])})
    if files:
        print("\nLists or lookups loaded from files (not checked): " + ", ".join(files))


def cmd_dump(f, out):
    f.require_lang()
    lines = ["# Form dump", "", "Language: %s. Effective condition = group conditions plus the question's own." % (f.lang or "n/a"), ""]
    for n, m in enumerate(f.modules, 1):
        lines.append("## Module %d: %s%s" % (n, m["title"], " (repeat)" if m["repeat"] else ""))
        if m["cond"]:
            lines.append("Module condition: `%s`" % m["cond"])
        lines += ["", "| No. | Name | Type | Label | Choices | Effective condition | Constraint |", "|---|---|---|---|---|---|---|"]
        for it in m["items"]:
            if it["kind"] == "begin_group" or it["kind"] == "begin_repeat":
                lines.append("| | %s | %s | %s | | %s | |" % (esc(it["name"]), it["kind"].replace("_", " "), esc(it["label"]), esc(" and ".join(it["conds"]))))
                continue
            ch = ""
            if it["list"]:
                rows = f.choices_for(it["list"])
                ch = "; ".join("%s=%s" % (cvalue(r), f.clabel(r)) for r in rows) if rows else "list '%s' not found / from file" % it["list"]
                if it["other"]:
                    ch += "; or_other"
            lines.append("| %s | %s | %s | %s | %s | %s | %s |" % (
                it["num"], esc(it["name"]), esc(it["type"]), esc(it["label"]), esc(ch),
                esc(" and ".join("(%s)" % c if len(it["conds"]) > 1 else c for c in it["conds"])), esc(it["constraint"])))
        lines.append("")
        lines.append("Module %d: %d questions." % (n, m["n"]))
        lines.append("")
    lines.append("Total: %d questions in %d modules. Calculate and metadata fields not listed: %d." % (len(f.questions), len(f.modules), len(f.omitted)))
    text = "\n".join(lines)
    if out:
        open(out, "w", encoding="utf-8").write(text + "\n")
        print("Wrote %s (%d questions, %d modules)" % (out, len(f.questions), len(f.modules)))
    else:
        print(text)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["summary", "check", "dump"])
    ap.add_argument("form")
    ap.add_argument("--lang")
    ap.add_argument("--style-guide", action="store_true", help="add the optional Impact Analytics Style Guide recommendations (only when the user asks)")
    ap.add_argument("-o", "--out")
    a = ap.parse_args()
    f = Form(a.form, a.lang)
    if a.command == "summary":
        cmd_summary(f)
    elif a.command == "dump":
        cmd_dump(f, a.out)
    else:
        F, nc = run_checks(f, a.style_guide)
        table, counts = F.table()
        s = f.settings
        lines = ["# Mechanical checks", "",
                 "Form: %s (ID %s, version %s). Questions: %d. Label languages: %s."
                 % (s.get("form_title", ""), s.get("form_id", ""), f.version_text, len(f.questions),
                    ", ".join(d for d, _ in f.langs) or "none"), "",
                 "Findings: %d critical, %d major, %d minor." % (counts["critical"], counts["major"], counts["minor"]), ""]
        lines.append(table if F.order else "No findings from the mechanical checks.")
        if a.style_guide:
            lines += ["", "## Style Guide recommendations (requested)", "", F.optional_table()]
        lines += ["", "## Not checked by the script"] + ["- " + x for x in nc]
        lines += ["", "## Checks run"] + ["- " + x for x in F.ran]
        text = "\n".join(lines)
        if a.out:
            open(a.out, "w", encoding="utf-8").write(text + "\n")
            print("Wrote %s: %d critical, %d major, %d minor" % (a.out, counts["critical"], counts["major"], counts["minor"]))
        else:
            print(text)


if __name__ == "__main__":
    main()
