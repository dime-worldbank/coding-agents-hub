# Keeping a test set and comparing runs

## Why

Each change to how a task is done (a new rule, a reworded instruction, another
model) can fix one thing and break another. The only way to see that is to run
the task again on cases whose right answer is known. The cases the user has
reviewed and approved are exactly that.

## The approved file

Keep one file of approved cases next to the task's instructions, for example
`evals/approved.csv` or `evals/approved.json` in the task's skill folder. Use
the same layout as the task's own output, so that no conversion is needed.

- Add a case when the user lists it under "Approved cases" in their copied notes, after their notes on it have been applied.
- Never add a case on your own judgment.
- If the task's instructions use worked examples, do not take them from approved cases. If a case is needed as an example, remove it from the approved file and tell the user.
- Aim for cases that differ from each other: an easy one, a long one, one with a known trap. Ten varied cases are worth more than fifty alike.

## Running a test

1. **Do not read the approved file** while doing the task. Get only the list of case ids from it. If you have already seen its content in this chat, say so and suggest the user start a new chat for the test. If the user has already produced the new run and only asks you to compare it, there is nothing to keep blind: go to step 3.
2. Run the task on those cases, writing to a separate place (for example `output/eval/`), not over the user's real output.
3. Run the comparison (below).
4. Build the review sheet from the test run with the comparison marked on each item. The marks and the numbers at the top are written by the comparison script, not by you.
5. Report the numbers, then each difference with your view of which side is right. The user decides. A difference is not always an error: the change may have been meant to produce it.

## The comparison

Write the comparison as a script in the project's language and keep it with
the task's other scripts (`scripts/` if there is no such place). The same
script may write the review sheet's data file: the comparison and its sheet
are one piece of work, not two. Ask the user which fields are the decided ones
if the output does not make it plain. It should:

- **Match items within a case.** Prefer a stable key if the task has one. Otherwise match by evidence: two items match when one's evidence contains the other's, or they share a long run of it. Fall back to shared words in the main text, so that two items quoting neighbouring sentences of the same passage are not reported as one missing and one extra.
- **Compare only the fields the user decides on** (a category, a direction, a value). Do not compare free wording: two correct runs phrase things differently.
- **Report**: cases compared; cases with the same number of items; approved items found again; of those, how many agree on each decided field; items only in the new run; approved items missing from it. Then list each difference with the text of the item, so the user does not have to look it up.

## Showing the comparison on the review sheet

Give each item of the test run a `compare` entry:

```js
"compare": { "status": "changed",
             "changes": [ { "field": "Theme", "from": "5. Sustainability", "to": "1. Design" } ] }
```

`status` is one of:

| Status | Meaning |
|---|---|
| `same` | Matched an approved item and agrees on every decided field |
| `changed` | Matched, but one or more decided fields differ. List them in `changes` |
| `new` | In this run, with no match in the approved file |
| `missing` | In the approved file, with no match in this run. Add it to the case as an item of its own so the user sees it |

Put the headline numbers in the top-level `summary`. The page's filter "Only
flagged or changed" then shows the user just the cases that need a decision.
