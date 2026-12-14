# Paper questionnaire format

One layout for every paper version. It is for printing, enumerator training, pretesting, and programming handover alike. Do not offer alternatives. `scripts/build_paper.py` applies it.

## Contents
1. Files
2. Cover
3. Module tables
4. Question, option and logic rules
5. Word layout
6. Excel layout
7. Attachments and preloads
8. Always finish with

## 1. Files
- **Word (.docx)** or **Excel (.xlsx)**, as the user asks.
- One language per file. If the form has several, ask which, and make one file per language on request.
- Calculate and metadata fields are not printed. They are listed at the end.

## 2. Cover
- Survey name, form ID, form version, language, date prepared, number of questions.
- Interview details to fill in: enumerator ID, date, start and end time, respondent or household ID.
- A short key: italics for enumerator instructions, what `Ask if`, `Valid` and `[CHECK]` mean.
- Attachments and preloads: the files the form needs.
- Module list: number, name, number of questions.
- Consent is the first module, as in the form.

## 3. Module tables
One table per module, same names and order as the form groups. Four columns:

| Column | Holds |
|---|---|
| Variable | The form variable name |
| Question | Number (module.question, for example 3.2), then the label. Hint text goes under it, in italics, as an enumerator instruction |
| Answer options | Answer type, or the options as `1 = Yes` with their codes, "Other, specify" lines, special codes as in the form. A select-multiple question says `(Select all that apply)` under the question |
| Skip / constraint | `Ask if: ...` for the effective condition (module, group and question together), `Valid ...` for the constraint |

Rows for sub-sections and repeat groups are shaded headers. A module condition is printed once, at the top.

## 4. Question, option and logic rules
- Text read aloud is plain. Enumerator instructions are in italics.
- Piped values print as `[Q2.1]`.
- Options print as `1 = Yes`, with no circles or boxes. A question that allows several answers says `(Select all that apply)` in the question. Codes always print, in the form's order.
- Skips are in plain words and refer to question numbers: `Ask if: Q3.1 = 1 (Yes)`.
- Constraints are plain: `Valid range 0 to 60`.
- A condition or option the script cannot put into words is printed in full and marked `[CHECK]`: functions, lists loaded from files, filtered choices.
- Repeat groups say how many times to repeat.

## 5. Word layout
Landscape. Real heading styles. One module per page start. Rows do not split across pages. The header row repeats on each page. Footer: survey name, form version, language, page number.

## 6. Excel layout
First tab `Cover`: the cover details and the module list, with links to each tab. Then one tab per module with the same four columns, a frozen header row, wrapped text, landscape print setup.

## 7. Attachments and preloads
The paper cannot carry files the form loads or shows. The script handles them like this, in both Word and Excel:
- **Lists loaded from a file or dataset** (`select_one_from_file`, `search()` appearance): the options are not printed. The row shows `[CHECK] Options load from attached data: <file>`. Never invent the options.
- **Lookups** (`pulldata`): the calculate fields are not printed. The cover and the closing section say so.
- **Media** (`media:image`, `media:audio`, `media:video` columns): the question cell gets a line `[Show or play: image: file.png]`. The files are not embedded.
- **Cover and closing section:** a list of every preload and lookup file and every media file the form needs, and a note that they are not part of the paper.
- If the preload files were not included with the form, ask the team to include them. The lists can then be added as an annex on request.

## 8. Always finish with
- A count: questions in the form, questions written, questions found in the saved file. They must agree.
- A note of what the paper cannot show: required settings, appearance, calculations, preload file contents, metadata fields.
- A list of `[CHECK]` items for the team.
