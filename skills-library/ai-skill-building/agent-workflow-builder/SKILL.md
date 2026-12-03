---
name: agent-workflow-builder
description: Helps a user turn a task they repeat into a workflow an AI agent can follow, while they work on it with the agent. Seven functions. Convert - turn Word, PDF, slide or workbook files into Markdown or CSV that an agent reads well, with a log of what was converted and what was lost. Look back - read the logs of earlier sessions on the same task and collect what the user asked for and corrected repeatedly, as a fast start. Check - write a script that checks the task's output for what code can decide (present, in range, found in the source, within limits). Review - build a review sheet showing each case's source next to what the agent produced, with evidence highlighted and a place for notes. Capture - go through the current chat, collect the examples, corrections, checks and decisions the user made, confirm them with the user, and write them down as a skill and a memory file. Test - keep the cases the user approved and compare later runs with them. Cheaper models - run the test set on cheaper models, have a strong model evaluate the differences and refine the skill, and report the cheapest model that is good enough. Use when the user has docx, pdf, pptx or xlsx inputs to prepare for an agent, wants a check or validation script for an agent's output, wants to check output on many cases, give feedback side by side, "write down what we did", "make this a skill", "I have done this a few times already", "look at my earlier chats", save approved cases, test whether a change made things better or worse, or find out whether a cheaper or smaller model can run the workflow.
---

# Building a repeatable workflow with an agent

Use this skill when a user and an agent are working out how to do a task that
repeats over many cases: reading documents and extracting something, cleaning
files by fixed rules, classifying records, drafting from a template.

The way such a workflow gets built is: the user shows how they do it, the
agent tries a few cases, the user corrects it, and whatever was learned is
written down and tested on new cases. This skill supports seven moments in
that loop. Use the one the user asks for. Do not run them all in a row.

| Function | The user says something like | What you do |
|---|---|---|
| **Convert** | "My inputs are Word files." "Can you read these PDFs?" | Convert them once to Markdown or CSV, with a log of what was converted and lost (Convert, below) |
| **Look back** | "I have done this a few times already." "Look at my earlier chats." | Read the logs of earlier sessions, collect what the user asked for and corrected, most repeated first, and confirm it (Part 0) |
| **Check** | "How do I know this is right?" "Write a script that checks..." | Write a script that checks the output for everything code can decide (Check, below) |
| **Review** | "I need a better way to check this." "Show me the results next to the sources." | Build a review sheet (Part 1) |
| **Capture** | "Write down what we did." "Turn this into a skill." | Collect what was decided in this chat, confirm it, write the skill and memory file (Part 2) |
| **Test** | "Did that change break anything?" "Keep these as approved." | Keep approved cases and compare a new run with them (Part 3) |
| **Cheaper models** | "Can a cheaper model do this?" "How small can I go?" | Run the test set on cheaper models, evaluate the differences, refine the skill, report the cheapest that is good enough (Cheaper models, below) |

The user is the judge of what a good result is. Nothing in this skill decides
that for them. It makes results easy to look at, writes down what the user
said, and keeps a record of what they approved.

## Do what was asked, and only that

The user builds their workflow one piece at a time, each piece when they feel
the need for it. That is how they come to understand and trust it. Do not get
ahead of them.

- **One request, one thing.** If they ask for a script that checks the output, write that script. Do not also build a review sheet, start a test set, or write a skill because this skill describes them.
- **Do not chain the modes.** Finishing one part is not a reason to begin the next.
- **You may point to a next step, once, in one line**, when you can see the problem it would solve ("Checking these by reading will get slow; I can build a review sheet if you want one"). Then leave it. Do not repeat the offer.
- **Extra work you notice goes into words, not files.** If something else looks wrong or missing, say so and let them decide.

## Agree on the design before you build

Anything you build here (a check, a review sheet, a comparison, a skill) is
built on choices that are the user's to make. Before writing a file, put the
design to them in a short message and wait for their answer:

1. **How it will work**: what it reads, what it does, what it writes and where.
2. **What counts**: what one case is, what one item is, what is treated as a pass, a problem, a match or a difference.
3. **What comes out**: the result the user will get, and what they are expected to do with it.
4. **How it is shown**: which fields they will see and in what form.

For each choice, give **one recommendation and the reason for it**, drawn from
the guidance in this skill and from what you know of their task. Recommend
plainly; do not hand them a menu. Name an alternative only where it is a real
one for their case.

Then build what they decide. If they choose differently from your
recommendation, say once, in a sentence, what they give up, and do it their
way. It is their workflow.

Keep this short: a handful of lines they can answer with "yes" or with one
change. If they already stated a choice in their request, do not ask it again.
Small corrections to something that exists need no new agreement.

What we recommend, as a starting point:

| When building | Recommend |
|---|---|
| **A check** | A script, not a check by reading. It checks only what code can decide (present, in range, found in the source, within a limit). It lists each problem with the id of the row and stops short of fixing anything |
| **A review sheet** | The whole source next to the output, evidence highlighted, the few fields the user decides on shown as tags, one note field per item. Built by a script, so it can be rebuilt after every run |
| **A comparison** | Compare only the fields the user decides on, never free wording. Show each difference on the review sheet, next to its source, not only as numbers in the chat. Approved cases kept apart from any examples the task's instructions use |
| **A skill** | Only what the user said or confirmed. Steps in the order the task is done, rules with their reason, stops where the user wanted to look. Short |

## Words used here

- **Case**: one unit of the task, with one source. A document, a file, a survey round.
- **Item**: one thing the agent produced for a case. A coded lesson, a cleaned variable, an extracted field. A case has one or more items.
- **Evidence**: the part of the source an item rests on. A quote, or the rows of a table.

## Convert

The user's inputs are office files (Word, PDF, slides, workbooks). Read
`references/convert.md` before you start. In short:

1. **Agree on the design**: which files, where the copies go, which converter already on the machine, and what will be lost for these files.
2. **Convert with a script** to Markdown for prose and CSV for tables. Originals are never changed. Nothing is uploaded.
3. **Keep a log**: one row per file with a checksum of the source, the tool, the date, a size check and warnings. A later run converts only what is new or changed.
4. **Check and show**: compare sizes for all files, put source and result side by side for three, and report what was dropped.

Do not convert files the agent already reads well (`.csv`, `.txt`, `.md`).

## Part 0: Look back

The user has done this task with an agent before and wants to start from what
those sessions already settled, not from nothing. Read
`references/look-back.md` before you start. In short:

1. **Find the earlier sessions** of this project. Ask before reading anything outside the project folder.
2. **Read only what the user typed**, using `scripts/user_messages.py`. That is where the requests and corrections are.
3. **Collect what repeats**: how they asked, what they corrected in more than one session, what they decided, where they stopped the agent.
4. **Show the list, most repeated first, with the user's wording**, and ask what is wrong, what was a one-off, and what never made it into a chat.
5. **Hand the confirmed list to Capture** (Part 2).

A correction the user made in several sessions is the best evidence there is
of a rule the agent does not follow unless told.

## Check

The agent says the output is right, and the user cannot verify every row by
eye. A check script settles what code can settle, on every run, so that the
user's attention goes to what needs judgment.

1. **Agree on the design** as described above. Say which rules you will check and, for each, what counts as a problem. Propose only rules the user has stated or that follow from the output's format. Where a rule can be read strictly or loosely (exact match or ignoring spacing, a hard limit or a warning), recommend one and let the user choose.
2. **Write one script**, in the project's language, in the project's scripts folder. It reads the output and, where needed, the sources. It changes nothing.
3. **It reports, it does not fix**: one line per problem with the id of the row and what is wrong, a count, and a saved report next to the output. It exits with an error status when there is a problem, so that it can be used as a gate.
4. **Run it**, show the user what it found, and say what it does not cover: a check of form cannot tell whether the content is right.

Good candidates: required fields present; values from an allowed set; lengths and counts within limits; ids unique and well formed; evidence found in its source; totals that must add up; a file's row count before and after.

When the user later adds a rule that code can decide, add it to this script
instead of relying on being told again.

## Part 1: Review

`assets/review-template.html` is a finished page. It needs no installation and
no internet. It reads its content from a file named `review-data.js` in the
same folder. Your work is to produce that file from the task's output.

1. **Agree on the design** as described above: what you take as the case, the item and the evidence for their task, which fields will be shown, and where the files will go. Wait for the user's answer.
2. **Write a small script that builds the data file**, in the language the project already uses. It reads the task's output and the sources and writes `review-data.js` in the format described in `references/data-format.md`. Put it where the project keeps its scripts (`scripts/` if it has no such place), and use R or Python if the project has no code yet. It is a script and not a one-off because the sheet is rebuilt after every run.
3. **Copy the template** next to the data file, named `review.html`, in the folder that holds the task's output. Do not edit the template.
4. **Run the script and check the result yourself** before telling the user: the number of cases and items matches the output, and the data file is valid.
5. **Tell the user** where `review.html` is and how to use it: read each case, write a note under anything that should change, tick **Approved** on the cases that are right, select **Copy my notes**, and paste the result into the chat.

What to put on the sheet:

- The source in full, not only the parts that were used. What the agent skipped is as important to check as what it used, and it is visible because it is not highlighted.
- For each item, the evidence it rests on. If the task's output has no evidence, tell the user the sheet will be much weaker without it and propose adding it to the task (a quote, a row number, a page).
- The few fields the user decides on, as tags. Leave out fields that never need a human look.
- Problems you can detect by code, as flags on the item: evidence not found, a value outside its allowed set, a limit exceeded.

**Everything on the sheet comes from the files, through the script.** Items, tags, flags, the numbers at the top and any comparison marks are computed by the script from the task's output (and the approved file). Never type a value into `review-data.js`, and never edit it by hand to correct one: if the sheet is wrong, the output or the script is wrong, and that is what gets fixed. The same holds for numbers you report in the chat: quote what a script printed.

When the user pastes their notes back, apply the notes that correct one item
and rebuild the sheet. If a note states something that would apply to other
cases too, say so and propose the wording of a rule; add it to the task's
instructions only after the user agrees.

## Part 2: Capture

The user has worked on the task with you in this chat and wants it written
down so that a new chat, or a colleague, gets it right the first time. Read
`references/capture.md` before you start. In short:

1. **Go back through the whole chat** and collect what the user gave or decided: their examples, every correction, every check or script that was added, every decision about a borderline case, facts about the project and its data, and every point where they wanted to look before you went on.
2. **Show the user the list, grouped, before writing anything.** For each entry, say where it will go (skill, memory file, reference file, script). Mark anything you inferred that they did not actually say.
3. **Ask what is missing.** Ask about the things chats usually leave out: what a finished result looks like, what must never be changed, where they want you to stop, and what should happen with a case that does not fit.
4. **Write the files only after they confirm**, then show them what you wrote.

Write down what the user said. Do not add rules of your own because they seem
sensible: every line in a skill is read on every run, and a rule the user
never asked for can be wrong in ways nobody tested.

## Part 3: Test

Set this up when the user has approved some cases and is about to change how
the task is done. Read `references/test-set.md` for the procedure. In short:

1. The cases the user ticked as approved are saved, with their items, in a file of approved cases.
2. After a change, the task is run again on those cases by an agent that has not seen the approved file.
3. A comparison script reports, per case and per item, what is the same and what differs, and the review sheet shows the differences marked.
4. The user decides, for each difference, whether the new run or the approved version is right.

Two rules keep the test honest:

- **Approved cases are not examples.** If the task's instructions include worked examples, they must come from other cases. A case the agent was shown the answer to tells you nothing.
- **Only the user approves.** Do not add a case to the approved file because it looks right to you.

## Cheaper models

The workflow works and will run many times. Read
`references/cheaper-models.md` before you start. In short:

1. **Needs a working skill and a test set.** Without approved cases there is nothing to measure against.
2. **Agree on the design**: which models, what counts as good enough, who starts the runs, what it will cost.
3. **One test run per model**, in a new chat each, saved apart. The user notes the usage of each run from their tool.
4. **Evaluate the differences with the strongest model available**: was the skill not explicit (fix the skill), can the model not do it (note it), or is the approved case debatable (ask)?
5. **Report** a table by model, the proposed changes to the skill, and the cheapest model that meets the user's bar.

## What not to do

- Do not change the task's output while building the sheet. The sheet shows what the agent produced, including its mistakes.
- Do not summarize the sources on the sheet. Show them as they are.
- Do not report "all correct". Report what you checked by code and what is left for the user to judge.
- Do not write counts, totals or comparison results yourself, on the sheet or in the chat. They come from a script that read the files.
- Do not write or change a skill, a memory file or the approved cases without the user's confirmation.
- Do not build more than was asked for, and do not build before the design is agreed.
- Do not put the user's scripts or outputs inside this skill's folder. They belong to the project, or to the skill of their own task.
