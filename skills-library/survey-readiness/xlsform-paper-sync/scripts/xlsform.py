#!/usr/bin/env python3
"""Shared XLSForm reader for xlsform-paper-sync. Reads with openpyxl. Changes no file."""
import re
import sys

from openpyxl import load_workbook

META = {"start", "end", "today", "deviceid", "subscriberid", "simserial",
        "phonenumber", "username", "audit", "email", "caseid", "start-geopoint"}
CALC = {"calculate", "calculate_here"}
SELECTS = ("select_one", "select_multiple", "select_one_from_file",
           "select_multiple_from_file", "rank")
YES = {"yes", "true", "1", "true()"}
FILE_RE = re.compile(r"(?:search|pulldata)\(\s*['\"]([^'\"]+)['\"]")


def norm(s):
    return re.sub(r"\s+", "_", str(s).strip().lower()) if s is not None else ""


def cell(v):
    if v is None:
        return ""
    if isinstance(v, bool):
        return "yes" if v else ""
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    return str(v).strip()


def refs(expr):
    return re.findall(r"\$\{([^}]+)\}", expr or "")


def is_yes(v):
    return str(v).strip().lower() in YES


def read_sheet(ws):
    """Return (raw header list, list of row dicts keyed by normalised header)."""
    rows = list(ws.iter_rows(values_only=True))
    if not rows:
        return [], []
    raw = [cell(h) for h in rows[0]]
    keys = [norm(h) for h in raw]
    out = []
    for i, r in enumerate(rows[1:], start=2):
        d = {}
        for k, v in zip(keys, r):
            if not k:
                continue
            if k not in d:
                d[k] = cell(v)
            if k in ("name", "type", "list_name") and "_raw_" + k not in d:
                d["_raw_" + k] = "" if v is None else str(v)
        if any(v for k, v in d.items() if not k.startswith("_raw_")):
            d["_row"] = i
            out.append(d)
    return raw, out


def label_langs(raw_headers):
    """Label languages as [(display name, normalised column key)]. Skips label:stata."""
    langs = []
    for h in raw_headers:
        m = re.match(r"^label(?:\s*::?\s*(.*))?$", h.strip(), re.I)
        if not m:
            continue
        lang = (m.group(1) or "").strip()
        if lang.lower().startswith("stata"):
            continue
        langs.append((lang or "default", norm(h)))
    return langs


def cvalue(c):
    return c.get("name") or c.get("value", "")


class Form:
    def __init__(self, path, lang=None):
        wb = load_workbook(path, data_only=True)
        by = {norm(n): n for n in wb.sheetnames}
        if "survey" not in by:
            raise SystemExit("No 'survey' sheet found. Sheets: " + ", ".join(wb.sheetnames))
        self.path = path
        self.survey_hdr, self.survey = read_sheet(wb[by["survey"]])
        self.has_choices = "choices" in by
        self.has_settings = "settings" in by
        self.choices_hdr, self.choices_rows = read_sheet(wb[by["choices"]]) if self.has_choices else ([], [])
        _, srows = read_sheet(wb[by["settings"]]) if self.has_settings else ([], [])
        self.settings = srows[0] if srows else {}
        self.langs = label_langs(self.survey_hdr)
        self._validate_headers()
        self.version_formula = self._read_version_formula(path, by)
        self.lang = self._pick(lang)
        self._parse()

    def _validate_headers(self):
        """Stop at once if the sheets do not look like an XLSForm. Never guess or repair."""
        probs = []
        sk = {norm(h) for h in self.survey_hdr if h}
        for need in ("type", "name"):
            if need not in sk:
                probs.append("the survey sheet has no '%s' column in its first row" % need)
        if not self.langs:
            probs.append("the survey sheet has no 'label' column (or 'label:Language' columns) in its first row")
        if self.has_choices:
            ck = {norm(h) for h in self.choices_hdr if h}
            if "list_name" not in ck:
                probs.append("the choices sheet has no 'list_name' column in its first row")
            if "name" not in ck and "value" not in ck:
                probs.append("the choices sheet has no 'value' (or 'name') column in its first row")
            if not label_langs(self.choices_hdr):
                probs.append("the choices sheet has no 'label' column in its first row")
        if probs:
            raise SystemExit(
                "FORM FORMAT PROBLEM: " + "; ".join(probs) + ".\n"
                "Found survey headers: " + (", ".join(h for h in self.survey_hdr if h) or "none") + ".\n"
                "STOP. Do not fix, guess or continue. Ask the user to check the uploaded file: the column headers "
                "must be in row 1 of the survey and choices sheets, as in a SurveyCTO or ODK XLSForm.")

    @staticmethod
    def _read_version_formula(path, by):
        """The settings version cell as a formula string, or '' (data_only hides formulas)."""
        try:
            if "settings" not in by:
                return ""
            ws = load_workbook(path)[by["settings"]]
            hdr = [norm(c.value) for c in ws[1]]
            if "version" not in hdr:
                return ""
            v = ws.cell(2, hdr.index("version") + 1).value
            return str(v).strip() if isinstance(v, str) and v.strip().startswith("=") else ""
        except Exception:
            return ""

    @property
    def version_text(self):
        v = self.settings.get("version", "")
        if v:
            return v
        return "(set by date-time formula at upload)" if self.version_formula else ""

    def attachments(self):
        """Files the form needs at run time: (preload/lookup files, media files)."""
        pre, media = set(), set()
        for it in self.items:
            for col in ("appearance", "calculation", "type", "choice_filter", "relevant", "constraint"):
                pre.update(FILE_RE.findall(it[col]))
            if it["base"] in ("select_one_from_file", "select_multiple_from_file") and len(it["type"].split()) > 1:
                pre.add(it["type"].split()[1])
            for k, v in it["raw"].items():
                if k.startswith("media:") and v:
                    media.add(v)
        for r in self.choices_rows:
            for k, v in r.items():
                if v and (k == "image" or k.startswith("image:") or k.startswith("media:")):
                    media.add(v)
        return sorted(pre), sorted(media)

    # ---- language ----
    def _pick(self, lang):
        names = [d for d, _ in self.langs]
        if lang:
            for d in names:
                if d.lower() == lang.lower():
                    return d
            for d in names:
                if lang.lower() in d.lower():
                    return d
            raise SystemExit("Language '%s' not found. Label languages: %s" % (lang, ", ".join(names) or "none"))
        if len(names) == 1:
            return names[0]
        return None

    def require_lang(self):
        if self.lang is None and len(self.langs) > 1:
            raise SystemExit("Several label languages: %s. Ask the user which one, then rerun with --lang."
                             % ", ".join(d for d, _ in self.langs))
        if self.lang is None and self.langs:
            self.lang = self.langs[0][0]

    def text(self, d, prefix, lang=None, strict=False):
        lang = lang or self.lang or (self.langs[0][0] if self.langs else None)
        cands = []
        if lang and lang != "default":
            cands += [norm("%s::%s" % (prefix, lang)), norm("%s:%s" % (prefix, lang))]
            if not strict:
                cands.append(prefix)
        else:
            cands.append(prefix)
        for c in cands:
            if d.get(c):
                return d[c]
        return ""

    def clabel(self, c, lang=None, strict=False):
        return self.text(c, "label", lang, strict)

    # ---- parsing ----
    def _parse(self):
        self.lists = {}
        for r in self.choices_rows:
            if r.get("list_name") or r.get("name") or r.get("value"):
                self.lists.setdefault(r.get("list_name", ""), []).append(r)
        self.items, self.modules = [], []
        stack, ci = [], None
        for r in self.survey:
            t = r.get("type", "")
            tl = t.lower()
            toks = tl.split()
            m = re.match(r"^(begin|end)[\s_]+(group|repeat)\b", tl)
            it = {
                "row": r["_row"], "type": t, "raw": r, "name": r.get("name", ""),
                "rawname": r.get("_raw_name", r.get("name", "")),
                "relevant": r.get("relevant") or r.get("relevance", ""), "constraint": r.get("constraint", ""),
                "calculation": r.get("calculation", ""), "required": r.get("required", ""),
                "choice_filter": r.get("choice_filter", ""), "appearance": r.get("appearance", ""),
                "publishable": r.get("publishable", ""), "repeat_count": r.get("repeat_count", ""),
                "label": self.text(r, "label"), "hint": self.text(r, "hint"),
                "cmsg": self.text(r, "constraint_message"),
                "stack": [n["name"] for n in stack],
                "rdepth": sum(1 for n in stack if n["repeat"]),
                "list": None, "other": False, "data": False, "kind": "field",
                "base": toks[0] if toks else "", "module": None, "num": "", "conds": [],
            }
            if m:
                it["kind"] = "%s_%s" % (m.group(1), m.group(2))
                it["base"] = ""
                if m.group(1) == "begin":
                    own = it["relevant"]
                    it["conds"] = [n["cond"] for n in stack if n["cond"]] + ([own] if own else [])
                    node = {"name": it["name"], "cond": own, "repeat": m.group(2) == "repeat"}
                    if not stack:
                        self.modules.append({"name": it["name"], "title": it["label"] or it["name"],
                                             "items": [], "repeat": node["repeat"], "cond": own,
                                             "count": it["repeat_count"], "row": it["row"], "loose": False})
                        ci = len(self.modules) - 1
                    it["module"] = ci
                    stack.append(node)
                    if len(stack) > 1 and ci is not None:
                        self.modules[ci]["items"].append(it)
                else:
                    it["module"] = ci
                    if stack:
                        node = stack.pop()
                        it["begin_name"] = node["name"]
                    if not stack:
                        ci = None
            else:
                if len(toks) > 1 and toks[0] in SELECTS:
                    it["list"] = toks[1]
                it["other"] = "or_other" in toks
                own = it["relevant"]
                it["conds"] = [n["cond"] for n in stack if n["cond"]] + ([own] if own else [])
                base = it["base"]
                it["data"] = bool(base) and base not in META and base not in CALC and base != "note"
                if base and (it["data"] or base == "note"):
                    mi = ci
                    if mi is None:
                        if not (self.modules and self.modules[-1]["loose"]):
                            self.modules.append({"name": "general", "title": "General", "items": [],
                                                 "repeat": False, "cond": "", "count": "",
                                                 "row": it["row"], "loose": True})
                        mi = len(self.modules) - 1
                    it["module"] = mi
                    self.modules[mi]["items"].append(it)
                else:
                    it["module"] = ci
            self.items.append(it)
        last = len(self.modules) - 1
        for idx, mod in enumerate(self.modules):
            if mod["loose"]:
                if any(i["data"] for i in mod["items"]):
                    mod["title"] = "General"
                elif len(self.modules) == 1:
                    mod["title"] = "General"
                elif idx == 0:
                    mod["title"] = "Introduction"
                elif idx == last:
                    mod["title"] = "Closing"
                else:
                    mod["title"] = "Notes"
        for mi, mod in enumerate(self.modules, 1):
            k = 0
            for it in mod["items"]:
                if it["data"]:
                    k += 1
                    it["num"] = "%d.%d" % (mi, k)
            mod["n"] = k
        self.byname = {}
        for pos, it in enumerate(self.items):
            it["pos"] = pos
            if it["name"] and it["kind"] in ("field", "begin_group", "begin_repeat") and it["name"] not in self.byname:
                self.byname[it["name"]] = it

    @property
    def questions(self):
        return [i for i in self.items if i["data"]]

    @property
    def omitted(self):
        return [i for i in self.items if i["kind"] == "field" and i["base"] and (i["base"] in META or i["base"] in CALC)]

    def choices_for(self, list_name):
        return self.lists.get(list_name, [])


if __name__ == "__main__":
    sys.exit("Library module. Use read_form.py, build_paper.py or read_paper.py.")
