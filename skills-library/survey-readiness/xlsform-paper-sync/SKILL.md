---
name: xlsform-paper-sync
description: "Create, review and compare survey forms and paper questionnaires. Three workflows: (A) create an XLSForm (SurveyCTO, ODK, Kobo) from a paper questionnaire in Word, Excel or PDF, using the SurveyCTO skill; (B) create a paper questionnaire in Word or Excel from an XLSForm; (C) review an XLSForm for errors and best practices, and compare a paper questionnaire with its programmed form for differences in flow, wording, choices, skip logic and constraints. Use whenever the user mentions an XLSForm, SurveyCTO form, programmed form, paper questionnaire, 'does our form match the questionnaire', 'review my form', 'make a form from this Word file' or 'make a paper version of this form', even if they do not name a workflow."
---

# XLSForm and paper sync

Three workflows: **A** paper to XLSForm, **B** XLSForm to paper (Word or Excel), **C** review a form, and compare it with the paper. A first-pass drafting aid. It does not approve a form or replace a pilot. Describe the standard as "best practices" and open every verdict with "Per best practices". Never edit an input file: write new files. Write short sentences.

Pick the workflow from the request. If unclear, ask one short question. Load only the reference the workflow needs, once.

## Intake (all workflows)

Ask only about gaps. Use tappable questions if available, always with free text. One turn.
1. **Task:** A, B or C. For C: form only, or form against paper.
2. **Files:** the form (.xlsx) and/or the paper (Word, Excel, PDF), and whether they are final.
3. **Language:** if the form has several label languages, which one. One language per paper file and per comparison.

Then ask once: "Please confirm these files contain no real respondent data or personal identifiers." Accept only a clear yes. If a file holds respondent data, stop. If an app already shows the file on upload, say so, do not analyse it until confirmed, and never repeat personal data.

If something stays unknown, proceed and list it under Assumptions. Do not block.

**Preloads.** After the first `summary`, check "Preload or lookup files used". If the form uses any and the user has not attached them, say once, in plain words: "Please include the preload file(s): <names>. Without them, those lists and lookups are marked not checked." Then carry on. Never invent their contents.

## Tools

Scripts need Python 3 with `openpyxl` and `python-docx`. Run them from the skill folder.

| Command | Use |
|---|---|
| `python scripts/read_form.py summary FORM.xlsx` | Languages, modules, question counts, files not checked |
| `python scripts/read_form.py check FORM.xlsx [--style-guide] [-o out.md]` | Mechanical checks as a findings table. Add `--style-guide` only if the user asks for the Style Guide recommendations |
| `python scripts/read_form.py dump FORM.xlsx --lang L -o form-dump.md` | Module-by-module questions with effective skip logic |
| `python scripts/read_paper.py PAPER -o paper.md` | Word, Excel or PDF to Markdown text |
| `python scripts/build_paper.py FORM.xlsx --format word\|excel --lang L -o OUT` | Paper questionnaire (workflow B) |
| `python scripts/md_to_xlsx.py IN.md OUT.xlsx` | Markdown tables to Excel, one sheet per `##` heading |

**Header check:** every script stops with `FORM FORMAT PROBLEM` if the survey or choices sheet headers do not look like an XLSForm (no `type`, `name` or `label` column in row 1). Stop right there. Tell the user which columns were not found and ask them to check the uploaded file. Do not repair, guess or continue.

If a script fails for another reason, say so, and fall back to `markitdown` or `pandoc` for reading. Do not write other code to parse documents.

## A. Paper to XLSForm

1. **The SurveyCTO skill is required.** Look in the available skills for a SurveyCTO skill. If none is installed, say so in one line, give https://github.com/surveycto/surveycto-agent-skill, and stop. Do not draft a form without it.
2. Read the paper: `read_paper.py`. Work one section at a time.
3. Ask (tappable, free text allowed): module prefixes, languages, whether consent text comes from an approved consent form, whether any lists load from files or need attachments. Never ask whether the team follows the Style Guide, and do not include its recommendations unless the user asks.
4. Read `references/form-checklist.md` section 3 and the SurveyCTO skill. Load the SurveyCTO skill before writing any row.
5. Draft the three sheets (`survey`, `choices`, `settings`) as Markdown tables in `form-draft.md` and count: questions on paper in, questions in the draft out. They must agree. List any that do not.
6. Build the xlsx from the SurveyCTO skill's template, following that skill. Do not build it from scratch.
7. Check the result: `read_form.py check`, then compare it with the paper (workflow C). Fix mechanical problems. Report the rest.
8. Leave the template's `version` formula (current date and time, local). Never type a fixed version. A fixed version in a form you did not build is not an error: do not report it.
9. Say what the draft cannot know: the encryption key (set before the first upload), constraint ranges the paper omits, calculations, and preload file contents. Every `relevant` taken from a skip note is to confirm.

## B. XLSForm to paper

1. Read `references/paper-format.md`. The layout is fixed: Word or Excel, one table per module with columns Variable, Question, Answer options, Skip / constraint. Options print as `1 = Yes`. A select-multiple question says "(Select all that apply)" in the question. Excel adds a cover tab listing the modules.
2. Ask only for the format and the language.
3. Run `build_paper.py`. Read its count line. If the counts disagree, find out why before sharing.
4. Open the result and check it: render a Word file to an image if you can, and look for layout problems. List every `[CHECK]` item for the team.
5. Run the comparison (workflow C) on the result as a round-trip check.
6. Share the file with `present_files` and a short summary: counts, `[CHECK]` items, what the paper cannot show, and the preload and media files the form needs, with the note to include any preload file that was not attached (the script lists them; the paper marks lists loaded from them as `[CHECK]` and shows media as "Show or play" lines). Ask the team for those files if the paper's users need them.

## C. Review and compare

**Form only.** Read `references/form-checklist.md`. Run `read_form.py check`. Then read the dump module by module for the judgment items in section 2 of the checklist. Merge repeated issues into one row with example names.

**Form against paper.** Read `references/compare-method.md` and follow it: ledger per module, counts that reconcile, `discrepancies.md`, then `discrepancies.xlsx`. Give the team the Markdown too.

**Output in chat (both):**
1. **Verdict** in two sentences: is it ready, and the biggest issues. For a comparison, the result is Not aligned, Aligned with minor differences, or Aligned (in the questions read), with counts: paper questions read, form questions read, matched.
2. **Findings table:** Issue, Why it matters, Severity (critical / major / minor), Suggested change. Order by severity. Show critical and major rows, and say how many minor rows are in the file.
3. **What is already good**, briefly.
4. **Judgment flags:** mark findings that rest on the skill's judgment (severity grading, universe of a skip) rather than best practice.
   **Style Guide:** do not ask about it and do not include it unless the user asks. If asked, run `check --style-guide` and add its list as a separate section.
5. **Not checked** and **Open questions for the team.**

Do not rewrite or edit either file. End with one line offering to apply approved fixes to a new copy. Make a fix only after the user says yes. Constraint ranges, thresholds and wording are the team's decisions. Log each change (name, before, after). If the project is tracked in Git, remind the team to commit the copy on a branch.

## Rules

- Never say two versions match unless counts reconcile, every critical row is resolved, and each check was done.
- Do not estimate interview length from field counts. Ask for pilot timings.
- For platforms other than XLSForm (CSPro, Survey Solutions), review only the platform-neutral items: consent gating, skip logic, constraints, translations, special codes.
- Separate best practice from the skill's judgment, and say which is which.
