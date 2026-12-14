# Comparing the paper and the form

Aim: confirm the two versions ask the same questions, in the same words and order, with the same options, routing and constraints. Always do the full comparison. A matching count is not a match.

## Steps
1. **Read both.** `python scripts/read_form.py dump FORM.xlsx --lang LANG -o form-dump.md` and `python scripts/read_paper.py PAPER -o paper.md`. Say which converter you used. If a section of the paper is shorter in the text than in the file, read it again with another converter (`markitdown`, `pandoc`).
2. **Language.** Compare one language. If the form has several and the paper's language is clear, use it and say so. If not, ask.
3. **Kind of paper.** A paper made by this skill, or any paper that prints variable names, is matched by variable name first, then wording. A paper with wording and skip notes only is matched by wording and order.
4. **Module by module.** Match each paper section to a form module (by name, label or first questions). Keep a ledger in `ledger.md`: every paper question and every form question gets one row, with status **same**, **differs**, **paper only** or **form only**. At the end of each module, reconcile: paper questions = same + differs + paper only. Form questions = same + differs + form only. If counts do not reconcile, find the missing row before moving on.
5. **For each matched pair, check in this order:**
   - **Flow:** same position relative to neighbours. Note moved, inserted, deleted questions. Question numbers are a weak signal.
   - **Wording:** meaning changes (numbers, recall period, negation, who is asked) matter most.
   - **Choices:** options on paper against the choice list: labels, values, order, options on one side only. Lists loaded from files or `search()`: name the file and ask the team to include it if it was not attached. Say "not checked" until then. A paper that prints such a list in full can be compared once the file is shared.
   - **Skip logic:** the effective condition (group plus question) against the paper's rule. Decide whether two forms of one rule route the same people (`${a}!=1` and `${a}=0`).
   - **Constraints:** the expression against the paper's rule or range.
   - **Variable name, type and required,** when the paper prints them.
6. **Consent and introduction text:** compare line by line, separately.
7. **Reconcile** counts across modules. Look at both texts again for every critical row.
8. **Write `discrepancies.md`** with `## Summary` first (module, paper count, form count, same, differs, paper only, form only), then one `## <module>` heading and table per module with columns: Paper no., Variable, Check, Severity, Paper, Form, Suggested response. Quote short exact text. Convert: `python scripts/md_to_xlsx.py discrepancies.md discrepancies.xlsx`.

## Severity (skill's judgment)
| Severity | Kind of difference |
|---|---|
| critical | Changes who is asked, what is asked or what is recorded: a question on one side only, a meaning change, an option on one side only, different skip logic |
| major | Changes data capture but not meaning: different constraint, codes, variable name, type, required, preload file |
| minor | Presentation: minor wording, option order, constraint message, question number |

## Not compared (say so in the report)
Calculate and metadata fields, notes other than consent and introduction text, preload file contents, other languages, required settings and appearance when the paper does not print them.

## Rules
- Do not edit either file. Do not decide which version is right: list the difference and ask.
- Do not treat a different question number as an error if the team renumbers on purpose. Ask.
- Say "no differences found in the questions read" and give the counts. Do not say the versions match unless the counts reconcile, every critical row is resolved, and each check was done.
- A scanned PDF has no text. Read the pages as images or ask for the Word or Excel original.
