# xlsform-paper-sync

An AI-agent skill that creates, reviews and compares survey forms and paper questionnaires. It works with XLSForm files (SurveyCTO, ODK, KoboToolbox) and with paper questionnaires in Word, Excel or PDF.

You tell it which job you need and give it the files. It asks a few short questions and writes new files. It never edits your originals. It does not invent facts about your project: it states its assumptions or asks you instead.

**Status:** Draft for feedback. The scripts have been written but not yet run on real form files.

## The three jobs

| Job | You give it | You get |
|---|---|---|
| **A. Paper to form** | A paper questionnaire (Word, Excel, PDF) | A draft XLSForm built with the SurveyCTO skill, a findings table, and a list of decisions for your team |
| **B. Form to paper** | An XLSForm, and the format you want (Word or Excel) | A paper questionnaire: one table per module with Variable, Question, Answer options, Skip / constraint. Excel adds a cover tab that lists the modules |
| **C. Review and compare** | An XLSForm, and optionally its paper version | A findings table graded critical, major and minor. For a comparison, also a discrepancy table by module as Excel |

## What you give it

1. **The task:** A, B or C. For C, form only or form against paper.
2. **The files:** the form (.xlsx) and/or the paper (Word, Excel, PDF). Say whether they are final.
3. **The language:** only if the form has several label languages. Each paper file and each comparison uses one.

Before reading anything the skill asks you to confirm the files hold no real respondent data or personal identifiers.

## What you get

**Review (C, form only)**
- A verdict in two sentences, then a findings table: Issue, Why it matters, Severity (critical, major, minor), Suggested change.
- What is already good, and what was not checked.

**Comparison (C, form against paper)**
- The same verdict and findings in chat, plus `discrepancies.xlsx` (a summary tab and one tab per module) and `discrepancies.md`.
- The result is Not aligned, Aligned with minor differences, or Aligned (in the questions read), with the number of questions read on each side.

**Paper questionnaire (B)**
- `paper-[survey].docx` or `.xlsx`, in one fixed layout (see below), and a count check: questions in the form against questions on paper.

**Form draft (A)**
- A draft XLSForm, a count check against the paper, and a list of what the draft cannot know: the encryption key, constraint ranges the paper omits, calculations, and preload file contents.

No edits are made to your files. The skill offers to apply approved fixes to a new copy and does so only if you say yes.

## The paper layout

One layout for every paper version, so it serves printing, training, pretesting and programming handover alike.

- **Cover:** survey name, form ID, version, language, date, question count, interview details to fill in, a short key, and the module list.
- **One table per module,** in form order, with four columns:

| Variable | Question | Answer options | Skip / constraint |
|---|---|---|---|
| `hh_size` | 2.1 How many people live in this household? | Number (whole) | Ask if: Q1.3 = 1 (Yes). Valid range 1 to 30 |

- **Word:** landscape, heading styles, header row repeats, rows do not split across pages, footer with form version and page number.
- **Select questions:** options print as `1 = Yes`. A question that allows several answers says "(Select all that apply)" in the question.
- **Excel:** a `Cover` tab with links to each module tab, then one tab per module with the same four columns.
- One language per file. Calculate and metadata fields are not printed and are listed at the end.

Anything the script cannot put into plain words (a function in a skip, a list loaded from a file) is printed in full and marked `[CHECK]`.

## Attachments and preloads

A form can load lists from files (`select_one_from_file`, `search()`), look values up (`pulldata`), and show images, audio or video. What the skill does, in the Word and the Excel paper alike:

- **Lists loaded from a file:** the options are not printed. The row says `[CHECK] Options load from attached data: <file>`. It never invents options.
- **Lookups:** the calculate fields are not printed, and the paper says so.
- **Media:** the question gets a line such as `[Show or play: image: map.png]`. The file is not embedded.
- **Cover and closing section:** a list of every preload, lookup and media file the form needs.
- **Review and comparison:** each file is listed as not checked until you share it.
- **Form version:** a form the skill builds keeps the template's date-time formula. A fixed version in your form is not reported.

## How it works

1. **Intake.** It asks the task, the files and the language, and skips what you have already said. It never blocks: unknowns become assumptions.
2. **Confirmation.** It asks you to confirm the files contain no respondent data.
3. **Read.** Small scripts read the form and the paper. They count, match and run the mechanical checks. Claude reads what the scripts cannot: skip-logic universes, recall periods, wording.
4. **Report.** Verdict, findings, what is good, judgment flags, what was not checked, open questions.
5. **Your decision.** Nothing changes until you approve it.

## Prompts

Every prompt asks for work **per best practices**. The skill applies its form checks, its paper layout and its comparison method, and it labels anything that is its own judgment instead.

**Before you send a prompt**
1. Attach the form (`.xlsx`) and/or the paper (Word, Excel or PDF). The form's column headers must be in row 1 of the `survey` and `choices` sheets. If they are not, the skill stops and asks you to check the file.
2. **Attach every preload file the form uses** (the CSV or dataset behind `select_one_from_file`, `search()` or `pulldata()`). If you leave them out, those lists and lookups are marked "not checked" and the skill asks you to include them.
3. Remove respondent data and personal identifiers. The skill asks you to confirm this once.

Copy a prompt, replace the brackets, and attach the files.

**A. Paper to form, per best practices**

```text
Use the xlsform-paper-sync skill to create an XLSForm per best practices.

Paper questionnaire: [attached file]
Language: [language]
Preload files the form needs: [attached files, or "none"]

Build it with the SurveyCTO skill and its template. Keep the question count
equal to the paper. Give me the draft form, a findings table, and a list of
decisions my team must make.
```

**B. Form to paper, per best practices**

```text
Use the xlsform-paper-sync skill to create a paper questionnaire per best
practices.

Form: [attached .xlsx]
Format: [Word | Excel]
Language: [language]
Preload files the form needs: [attached files, or "none"]

Use the standard layout: one table per module with Variable, Question, Answer
options and Skip / constraint. Mark anything you cannot put into words with
[CHECK], and list the preload and media files the form needs.
```

**C. Compare paper and form, per best practices**

```text
Use the xlsform-paper-sync skill to compare my paper questionnaire with my
programmed form per best practices.

Paper: [attached file]
Form: [attached .xlsx]
Language: [language]
Preload files the form needs: [attached files, or "none"]

Compare flow, wording, choices, skip logic and constraints, module by module.
Give me a findings table graded critical, major and minor, and the full list
of differences as Excel. Do not edit either file.
```

**C. Review the form only, per best practices**

```text
Use the xlsform-paper-sync skill to review my form per best practices.

Form: [attached .xlsx]
Preload files the form needs: [attached files, or "none"]

Give me a verdict, a findings table graded critical, major and minor, and
what is already good. Suggest changes only; do not edit the form.
[Add this line only if you want it: Include the Impact Analytics SurveyCTO
Style Guide recommendations.]
```

The skill never asks about the Impact Analytics SurveyCTO Style Guide and leaves its recommendations out. To include them (lowercase names, special codes -99, -88, -9), add: "Include the Style Guide recommendations."

In a project folder, start any prompt with: `Read .agents/skills/xlsform-paper-sync/SKILL.md and use it to ...`

## Install

Use the first option in Claude on the web or desktop. Use the second in an agent that works in your project folder, such as Claude Code or GitHub Copilot in VS Code.

### Option 1: Add the `.skill` file to Claude

In Claude (claude.ai or the desktop app), open Settings, go to the Skills section, and upload `xlsform-paper-sync.skill`. Start a new chat and ask for one of the three jobs. Menu names change, so check the current Claude documentation if you cannot find the option. Code execution and file creation must be switched on, or the scripts cannot run.

### Option 2: Copy the folder into your project

Copy the complete `xlsform-paper-sync/` folder into your project's skills directory. Do not copy only `SKILL.md`: the skill also needs `references/` and `scripts/`.

```text
your-project/
└── .agents/
    └── skills/
        └── xlsform-paper-sync/
            ├── SKILL.md
            ├── README.md
            ├── references/
            └── scripts/
```

| Tool | Where the `xlsform-paper-sync/` folder goes |
|---|---|
| Claude Code | Project: `.claude/skills/xlsform-paper-sync/`. Personal: `~/.claude/skills/xlsform-paper-sync/` |
| GitHub Copilot in VS Code | Project: `.github/skills/xlsform-paper-sync/`, `.claude/skills/xlsform-paper-sync/`, or `.agents/skills/xlsform-paper-sync/`. Personal: `~/.copilot/skills/xlsform-paper-sync/` |

Skill locations are set by each tool and may change. If a tool does not find the skill, check its current documentation.

### Requirements

- Python 3 with `openpyxl` and `python-docx` (`pip install openpyxl python-docx`).
- **Job A only:** the SurveyCTO agent skill, https://github.com/surveycto/surveycto-agent-skill. This skill will not draft a form without it. SurveyCTO says its skill suits desktop agents (Claude Cowork, Claude Code, Codex) and works best with its MCP server. Check your organisation's data security and AI policies before connecting any server.
- Optional, for hard-to-read files: `markitdown`, `pandoc`, or `pdftotext`.

## Privacy

The skill does not need respondent data. Before sharing a form or a paper, remove respondent data and personal identifiers. Follow-up forms often contain preloaded names and IDs, so check the choices sheet and any preload files. Some apps show the agent a file as soon as you upload it, so check files before uploading.

## About assumptions

The skill does not block when information is missing. It states its assumption, for example "assumed English is the language to compare".

- An assumption is a gap to confirm, not an error.
- The summary lists the assumptions to check.
- Confirm each one, or correct the output, before fieldwork.

## How it decides what to write

1. **Best practices:** the form checks (names, references, choice lists, consent gating, encryption, translations), the paper layout, and the comparison method. The skill applies these itself.
2. **Your files:** the questions, choices, logic and constraints. The skill never changes them.
3. **The skill's judgment:** the critical, major and minor grading, and the plain-word wording of skip logic. These are starting views, not standards. The skill labels them, and you can correct them.

## Limitations

- If the survey or choices sheet headers do not look like an XLSForm (no `type`, `name` or `label` in row 1), it stops at once and asks you to check the uploaded file. It never repairs or guesses.
- It checks only the files provided. It does not run your form on a server or test it on a device.
- It does not judge whether questions are well designed, only whether they are correctly programmed and match.
- It does not read files loaded by `select_one_from_file`, `search()` or `pulldata()`, or media files. It lists each one and asks you to share it.
- Skip logic that uses functions beyond `selected`, `count-selected`, `not`, `and` and `or` is printed as written and marked `[CHECK]`.
- The paper cannot show required settings, appearance, calculations, preload contents or metadata fields.
- A scanned PDF has no text. Provide the Word or Excel original.
- For platforms other than XLSForm (CSPro, Survey Solutions) only the platform-neutral checks apply.
- It is a first pass and a drafting aid. It does not approve a form and does not replace a pilot.

## Folder contents

- `SKILL.md`: the rules and workflow the agent follows for all three jobs.
- `references/paper-format.md`: the paper layout, in full.
- `references/form-checklist.md`: the form checks, the build standard, and the optional Style Guide.
- `references/compare-method.md`: how paper and form are matched and compared.
- `scripts/read_form.py`: summary, mechanical checks, and a module-by-module dump of a form.
- `scripts/build_paper.py`: writes the Word or Excel paper questionnaire.
- `scripts/read_paper.py`: converts a Word, Excel or PDF questionnaire to text.
- `scripts/md_to_xlsx.py`: turns Markdown tables into an Excel workbook.
- `scripts/xlsform.py`: the shared form reader used by the other scripts.

## Feedback or questions

Please send comments to Impact Analytics, or as an issue on the repository. Useful feedback:

- Discrepancies the comparison missed, or false alarms (send the question text, not respondent data).
- Paper layouts the reader could not parse.
- Checks that should change severity.
- Skip logic the paper shows as `[CHECK]` that could have been put into words.
