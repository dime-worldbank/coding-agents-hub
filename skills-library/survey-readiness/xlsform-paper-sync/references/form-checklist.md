# Form checklist

Used for the form review (workflow C) and as the build standard for a new form (workflow A). `scripts/read_form.py check` runs the mechanical part. Claude does the judgment part by reading `read_form.py dump`.

Severity: **critical** (the form fails or data are lost or exposed), **major** (likely to hurt data quality or cause rework), **minor** (good practice). The severity grading is the skill's judgment, not a standard.

## Contents
1. Mechanical (script)
2. Judgment (Claude reads)
3. Building a new form
4. Style Guide (only when asked)

## 1. Mechanical (script)
Run `python scripts/read_form.py check FORM.xlsx`. It covers:
- Sheets: survey, choices, settings present. Encryption key, form ID, version.
- Groups and repeats: every begin has a matching end of the same type, named alike.
- Names: unique, valid characters, 32 characters or fewer (32 minus 2 per repeat level), no stray spaces.
- References: every `${name}` exists and is defined earlier. No self-reference. No `position()` or `jr:choice-name()`.
- Skip logic: values tested exist in the choice list. `select_multiple` uses `selected()`.
- Choice lists: every list exists, values unique and integer, no half-filled choices, no unused lists.
- Labels: every question has one, in every label language. Duplicate question numbers. Enumerator text in labels. Piped select answers.
- Stata labels: column exists, 80 characters or fewer (minor).
- Validation: `required` used, numeric questions have a constraint, constraints have messages, "None" or "Don't know" in a `select_multiple` is exclusive, required notes have a condition.
- Personal data: personal fields not `publishable`.
- Consent: a consent question exists, comes early, and every later module is gated on it.
- Metadata: `start`, `end`, `deviceid`. Other starter rows from the template (phone number, username) are not questioned.

It does not read files loaded by `select_one_from_file`, `search()` or `pulldata()`. The output lists each file. Ask the team to share them.

## 2. Judgment (Claude reads)
Read the dump module by module and check what the script cannot:
- **Universe:** each question is asked of the right people. A skip that hides a question from people who should answer is major.
- **Recall periods:** the label, the constraint and the paper agree ("last 7 days" and a constraint of 7 or less).
- **Constraint ranges:** plausible, and consistent with the label. Ask the team for ranges. Never invent one.
- **Consent text:** comes first and says what the respondent agrees to. Compare with the approved consent form if the team has one.
- **Contradictions:** no two conditions that cannot both be true, no required question that no one can reach.
- **Special answers:** the constraint does not block "Don't know" or "Refused" where the team allows them.
- **Calculations:** read each calculate field for unguarded divisions and wrong references.
- Do not estimate interview length from field counts. Ask for pilot timings.

## 3. Building a new form
- Start from the SurveyCTO skill's template and follow its syntax.
- Choice values are integers. Special codes are the same in every list.
- Consent comes first. Every later module is gated on it, or the form ends on refusal.
- Add `start`, `end` and `deviceid`. Add `label:stata` (English, 80 characters or fewer) if the team uses Stata. Its absence is minor.
- Constraints come from ranges printed on the paper. Never invent a range. Where the paper has none, list the question for the team.
- `relevant` comes from the paper's skip notes. Mark each one as to confirm.
- Set the encryption key before the first upload. It cannot be added to a deployed form.
- One top-level group per module, named like the module. Name each end like its begin.

## 4. Style Guide (only when asked)
Never ask whether the team follows the Impact Analytics SurveyCTO Style Guide, and do not add its recommendations to a report unless the user asks for them. When asked, run `read_form.py check --style-guide`. It adds: lowercase names, special codes (-99 Don't know, -88 Refused, -9 Other), and the version format `yymmddhhmm`. The script cannot check blank rows between modules, colour coding or module prefixes (these need the template and naming document).

For a **new form this skill builds**, keep the template's `version` formula (current date and time, local). A fixed version number in an existing form is not an error and is not reported. Formula: `=TEXT(YEAR(NOW())-2000,"00") & TEXT(MONTH(NOW()),"00") & TEXT(DAY(NOW()),"00") & TEXT(HOUR(NOW()),"00") & TEXT(MINUTE(NOW()),"00")`.
