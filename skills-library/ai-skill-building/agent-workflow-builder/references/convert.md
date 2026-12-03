# Convert: turning office files into something an agent reads well

Agents read plain text best. A Word file, a PDF, a slide deck or a workbook
can be read, but slowly, partially, and differently each time. Converting
once, and keeping track of what was converted, gives every later run the same
clean input.

## What to convert to

| Source | Convert to | Notes |
|---|---|---|
| Word (`.docx`), text-based PDF | Markdown (`.md`), one file per document | Keeps headings, lists and simple tables |
| Workbook (`.xlsx`), data tables | CSV, one file per sheet or table | Keep the sheet name in the file name |
| Slides (`.pptx`) | Markdown, one section per slide | Speaker notes as a quoted block under the slide |
| Scanned PDF, image | Needs text recognition (OCR) first | Say so. Quality varies; this needs the user's decision |

Recommend Markdown for prose and CSV for tables. Do not convert what the agent
can already read as it is (`.csv`, `.txt`, `.md`, `.json`, code).

## Before converting: agree on the design

As for anything this skill builds, put the design to the user first:

1. **Which files**, and where the converted copies go. Recommend a folder named `converted/` inside the folder that holds the originals, with the same file names. The originals are never moved, renamed or changed.
2. **Which tool.** Use a converter that is already on the machine, and say which one you found (for example `pandoc` for Word files). If none is there, name one option and ask before installing anything. Do not upload files to an online converter.
3. **What will be lost**, for these files. Look before you answer: a `.docx`, `.pptx` or `.xlsx` file is a zip archive, and listing its parts shows whether it has comments, footnotes, images or tracked changes. Typical losses: comments and tracked changes, footnotes and their numbering, merged table cells, images and charts, text boxes, headers and footers, formulas behind spreadsheet values, colours that carry meaning. Ask whether any of these matter for the task.
4. **How it is tracked** (below).

If the files may contain private, confidential or restricted data, say that
converted copies are copies of that data, and ask where they may be kept.

## Tracking

Write a script that does the conversion, so it can be repeated, in the
project's scripts folder (`scripts/` if it has none), and have it
keep a log file, `converted/conversion_log.csv`, with one row per source file:

| Column | Content |
|---|---|
| `source` | Path of the original |
| `source_sha256` | Checksum of the original, so a changed source is noticed |
| `source_modified` | Its last-modified date |
| `output` | Path of the converted file |
| `tool` | Converter and version |
| `converted_on` | Date |
| `size_check` | Something comparable on both sides: words in source and output, or rows per sheet |
| `warnings` | What the converter reported, and what you know was dropped |
| `checked_by_user` | Empty until the user has looked at it |

On a later run the script converts only files that are new or whose checksum
changed, and says which.

Put a short header at the top of each converted Markdown file:

```text
<!-- Converted from: reports/annual_2025.docx (sha256 3f2a...) on 2026-12-01 with pandoc 3.4.
     Not converted: 2 images, 14 comments. Edit the original, not this file. -->
```

## Check before the user relies on it

1. Compare the size check for every file and list those where source and output differ by more than a few percent.
2. For three files (the longest, one with tables, one picked at random) put a passage of the source next to the converted text and show the user. A review sheet (Part 1) works well for this.
3. Report: how many files converted, how many with warnings, what was dropped, and which files you could not convert.

The user ticks `checked_by_user` for what they looked at. Do not fill it in for them.

## Afterwards

Tell the user that the task should now read from the converted folder, and
that the memory file should say so: where the originals are, where the
converted copies are, and that the originals are the source of truth.
