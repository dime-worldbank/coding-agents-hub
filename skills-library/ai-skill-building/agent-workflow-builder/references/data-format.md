# The data file for the review sheet

The page reads one JavaScript file, `review-data.js`, placed in the same
folder as `review.html`. The file assigns one object to `window.REVIEW_DATA`:

```js
window.REVIEW_DATA = {
  "title": "Lessons coded from project evaluations",
  "id": "icr-lessons",
  "item_label": "lesson",
  "summary": [ { "label": "texts in this batch", "value": 10 } ],
  "cases": [
    {
      "id": "T03108",
      "title": "Environmental Infrastructure Project, Moldova",
      "source": { "type": "text", "text": "The ICR identifies three key lessons...\nRisks related to..." },
      "items": [
        {
          "id": "T03108-L01",
          "text": "Risks related to the political economy of projects should be identified during preparation.",
          "evidence": "Risks related to political economy of projects should be identified",
          "tags": [ { "label": "Direction", "value": "Emulate", "tone": "good" },
                    { "label": "Theme", "value": "1. Project preparation and design" } ],
          "fields": [ { "label": "Topic", "value": "political economy risks" } ],
          "flags": []
        }
      ]
    }
  ]
};
```

The file is always written by the script that reads the task's output. It is
never written or edited by hand. Write it as valid JSON after the `=`: double quotes, and `\n`, `\"` and `\\`
escaped inside strings. Save the file as UTF-8.

## Top level

| Key | Required | Meaning |
|---|---|---|
| `title` | yes | Shown at the top of the page and in the copied notes |
| `id` | no | A short name for this task. The page remembers notes and approvals in the browser under it, so keep it the same between rebuilds |
| `item_label` | no | What one item is called, singular ("lesson", "variable", "record"). Default "item" |
| `summary` | no | A few numbers to show at the top, each `{label, value}`. Computed by the script from the files, never typed in |
| `cases` | yes | The cases, in the order to show them |

## A case

| Key | Required | Meaning |
|---|---|---|
| `id` | yes | Unique. Used in the copied notes |
| `title` | no | A line that helps the user recognize the case |
| `source` | no | What the agent worked from. See below. Without it the items are shown alone |
| `items` | yes | What the agent produced for this case. May be empty |

## A source

- **Text**: `{ "type": "text", "text": "..." }`. Line breaks (`\n`) become paragraphs. The evidence of each item is highlighted in the text and numbered.
- **Table**: `{ "type": "table", "columns": ["id", "age", "income"], "rows": [["1", "34", "1200"], ...], "row_ids": ["1", ...] }`. Rows named in an item's `rows` are highlighted. Without `row_ids`, rows are numbered from 1. Keep tables to what a person can scan, a few hundred rows at most; for larger data show the rows that changed and a sample of the rest, and say so in the case title.

## An item

| Key | Required | Meaning |
|---|---|---|
| `id` | yes | Unique across the whole file. Used in the copied notes |
| `text` | yes | The main thing the agent produced, as the user should read it |
| `evidence` | for text sources | The passage of the source the item rests on. Compared with the source by letters and digits only, so spacing, case and punctuation do not have to match |
| `rows` | for table sources | The `row_ids` the item rests on |
| `tags` | no | Short decided values, each `{label, value, tone}`. Show the readable name, not only a code ("2. Institutional capacity", not "2"). `tone` is optional and only colours the tag: `good` (green), `bad` (red), `dark`. Use it for a value with two sides, such as do and do not |
| `fields` | no | Other values worth seeing, each `{label, value}`, shown smaller |
| `flags` | no | Problems found by code, as short sentences, for example "Longer than the 30-word limit" or "Theme 9 is not in the codebook". Shown in red |
| `compare` | no | Used when a run is compared with approved cases. See `test-set.md` |

An item whose evidence cannot be found in the source is flagged by the page
itself.

## What the user copies back

**Copy my notes** puts this on the clipboard:

```text
My review of “Lessons coded from project evaluations”
Notes:
T03108-L02: same lesson as L01, remove
T03455: the sentence on extension services is missed
Approved cases: T01947, T03181
```

A note is listed under the item id or the case id it was written on.
