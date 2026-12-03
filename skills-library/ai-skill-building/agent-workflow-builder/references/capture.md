# Capture: writing down what was built in the chat

## 1. Collect

Read back through the whole conversation, from the first message. Do not work
from memory of the last few turns: early examples and corrections are the ones
most easily lost. Collect every entry of these kinds, with the user's own
wording where there is any:

| Kind | What to look for | Where it will go |
|---|---|---|
| **Examples** | Cases the user did themselves, and outputs they corrected or approved | A reference file of examples |
| **Rules** | Every correction the user made in words ("one sentence only", "do not round") | The skill, as a rule |
| **Decisions on borderline cases** | Answers to "is this A or B?" | A reference file the skill looks up (a codebook, a list), one line per decision |
| **Checks** | Anything verified by code, or that the user asked to be verified | A script, and a step in the skill that runs it |
| **Views** | A review sheet or report the user used to check results | A script, and a step in the skill that builds it |
| **Stops** | Points where the user wanted to look or approve before you went on, and things you did without asking that they objected to | The skill, as a stop |
| **Facts** | What the data is, where files are, what must not be edited, quirks of the source | The memory file |
| **The steps themselves** | The order in which the task was actually done once it worked | The skill, as numbered steps |
| **Helpers** | Any script you wrote more than once to get the task done | A script in the skill |

Also note what was **tried and dropped**: a rule the user gave and later took
back or narrowed. Write down the final version only, and tell the user you saw
the change.

## 2. Confirm

Show the user the list before writing any file. Keep it short enough to read
in a minute: one line per entry, grouped by kind, with the place it will go.

- Quote the user where you can. Where you are putting their correction into more general words, show both.
- Mark with "(my reading)" anything they did not say outright.
- If two things they said conflict, show both and ask which holds.

Then ask what is missing. These are the things a chat usually leaves unsaid,
so ask about each one that the list does not already cover:

1. What does a finished result look like, and where should it be saved?
2. Is there anything that must never be changed or deleted?
3. Where should the agent stop and wait for you?
4. What should happen with a case that does not fit the rules: skip it, flag it, or ask?
5. Is there existing material this should follow (a protocol, a template, a checklist, comments from earlier reviews)? If so, read it and add what it contains to the list.
6. Anything else you would tell a new colleague before handing them this task?

Wait for the answer. Add what they say to the list.

## 3. Write

Use the locations the project already uses. If it has none:

- the skill in `.agents/skills/<name>/SKILL.md`, with `scripts/` and `references/` beside it;
- the memory file `AGENTS.md` at the top of the project. If the project has a `CLAUDE.md` or `.github/copilot-instructions.md`, add the facts there and do not create a second file.

The skill:

- **Name**: lowercase words joined by hyphens, the same as its folder.
- **Description**: what the skill does and when to use it, with the words the user would type when asking for it.
- **Steps** in the order the task is done, each naming the script it runs, if any.
- **Rules** as the user gave them, each with its reason in a few words when the user gave one or it is plain from the chat. A rule with a reason is applied better to cases nobody foresaw.
- **Stops** stated as: stop, tell the user this, wait.
- **What not to do**: only what the user actually ruled out.
- Keep it short. Leave out anything a capable agent would do anyway. Move long material (codebook, examples) to reference files and say in the skill when to read them.

Move scripts and reference files that were created during the chat into the
skill folder, fix the paths inside them, and run each script once to confirm it
still works from its new place.

The memory file holds only facts that are true for any task in the project.
Steps and rules of this one task belong in the skill.

## 4. Show and hand over

Show the user the files. Say plainly:

- which entries of the confirmed list went where;
- anything on the list you left out, and why;
- that the skill has not been tested yet.

Then suggest the test: open a new chat, so that the agent knows only what is
written down, and run the skill on cases it has not seen.
